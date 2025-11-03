"""
ctypes接口适配器
提供对C++动态库的高级ctypes接口
"""

import ctypes
import ctypes.util
import os
import sys
import logging
from typing import Any, Dict, List, Optional, Tuple, Union
from functools import wraps
import threading

from cpp_integration_config import get_config, CppIntegrationConfig
from error_handler import error_handler, ErrorType, ErrorSeverity
from data_converter import DataConverter, Vector3D, Ray, GeodesicResult, GeodesicPoint


# C类型定义
try:
    c_void_p = ctypes.c_void_p
    c_char_p = ctypes.c_char_p
    c_double = ctypes.c_double
    c_int = c_int
    c_size_t = ctypes.c_size_t
    c_bool = ctypes.c_bool
except NameError:
    c_int = ctypes.c_int


class CtypesInterfaceError(Exception):
    """ctypes接口异常"""
    pass


class LibraryNotFoundError(CtypesInterfaceError):
    """库未找到异常"""
    pass


class FunctionNotFoundError(CtypesInterfaceError):
    """函数未找到异常"""
    pass


class CTypesFunctionWrapper:
    """
    ctypes函数包装器
    提供自动类型转换和错误处理
    """
    
    def __init__(self, func: ctypes._FuncPtr, name: str):
        """
        初始化函数包装器
        
        Args:
            func: ctypes函数对象
            name: 函数名称
        """
        self.func = func
        self.name = name
        self.logger = logging.getLogger(__name__)
    
    def __call__(self, *args, **kwargs):
        """调用包装的函数"""
        try:
            return self.func(*args, **kwargs)
        except Exception as e:
            self.logger.error(f"函数调用失败 {self.name}: {e}")
            raise


class CppLibraryAdapter:
    """
    C++库适配器
    管理动态库的加载和函数调用
    """
    
    def __init__(self, library_path: Optional[str] = None, config: Optional[CppIntegrationConfig] = None):
        """
        初始化库适配器
        
        Args:
            library_path: 库文件路径，如果为None则自动检测
            config: 配置对象，如果为None则使用全局配置
        """
        self.config = config or get_config()
        self.library_path = library_path or self.config.get_default_library_path()
        self.library = None
        self._functions = {}
        self._data_converter = DataConverter()
        self._lock = threading.RLock()
        self.logger = logging.getLogger(__name__)
        
        self.load_library()
    
    def load_library(self):
        """加载C++库"""
        if not self.library_path:
            raise LibraryNotFoundError("未找到库文件路径")
        
        if not os.path.exists(self.library_path):
            raise LibraryNotFoundError(f"库文件不存在: {self.library_path}")
        
        try:
            with self._lock:
                # 根据平台加载库
                if sys.platform.startswith("win"):  # Windows
                    self.library = ctypes.windll.LoadLibrary(self.library_path)
                elif sys.platform == "darwin":      # macOS
                    self.library = ctypes.CDLL(self.library_path, mode=ctypes.RTLD_GLOBAL)
                else:                               # Linux
                    self.library = ctypes.CDLL(self.library_path, mode=ctypes.RTLD_GLOBAL)
                
                self.logger.info(f"成功加载库: {self.library_path}")
                self._initialize_basic_functions()
                
        except Exception as e:
            self.logger.error(f"库加载失败: {e}")
            raise CtypesInterfaceError(f"无法加载库 {self.library_path}: {e}") from e
    
    def _initialize_basic_functions(self):
        """初始化基本函数"""
        # 这里定义我们期望找到的基本函数
        expected_functions = [
            # 引擎管理
            ("create_engine", [c_double], c_void_p),
            ("destroy_engine", [c_void_p], c_void_p),
            ("set_config", [c_void_p, c_void_p], c_int),
            ("get_config", [c_void_p], c_void_p),
            ("set_verbose", [c_void_p, c_int], c_int),
            
            # 物理计算
            ("compute_geodesic", [c_void_p, c_void_p, c_double], c_void_p),
            ("compute_light_ray", [c_void_p, c_double, c_double, c_double], c_void_p),
            ("compute_conserved_energy", [c_void_p, c_void_p], c_double),
            ("compute_conserved_angular_momentum", [c_void_p, c_void_p], c_double),
            
            # 度规函数
            ("compute_metric", [c_void_p, c_double, c_double], c_void_p),
            ("compute_inverse_metric", [c_void_p, c_double, c_double], c_void_p),
            ("get_schwarzschild_radius", [c_void_p], c_double),
            ("get_photon_sphere_radius", [c_void_p], c_double),
        ]
        
        for func_name, arg_types, return_type in expected_functions:
            try:
                if hasattr(self.library, func_name):
                    func = getattr(self.library, func_name)
                    func.argtypes = arg_types
                    func.restype = return_type
                    self._functions[func_name] = CTypesFunctionWrapper(func, func_name)
                    self.logger.debug(f"函数 {func_name} 初始化成功")
                else:
                    self.logger.warning(f"未找到函数: {func_name}")
            except Exception as e:
                self.logger.warning(f"函数 {func_name} 初始化失败: {e}")
    
    def get_function(self, name: str) -> Optional[CTypesFunctionWrapper]:
        """获取函数包装器"""
        return self._functions.get(name)
    
    def has_function(self, name: str) -> bool:
        """检查是否存在指定函数"""
        return name in self._functions
    
    def list_functions(self) -> List[str]:
        """列出所有可用的函数"""
        return list(self._functions.keys())
    
    def __getattr__(self, name: str):
        """属性访问器 - 直接调用函数"""
        if name in self._functions:
            return self._functions[name]
        raise AttributeError(f"库中没有函数: {name}")
    
    def __enter__(self):
        """上下文管理器入口"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close()
        return False
    
    def close(self):
        """关闭库连接"""
        if self.library:
            try:
                # 在Windows上需要特殊处理
                if hasattr(ctypes, 'windll'):
                    ctypes.windll.kernel32.FreeLibrary.argtypes = [ctypes.c_void_p]
                    ctypes.windll.kernel32.FreeLibrary(self.library._handle)
                else:
                    ctypes.CDLL(None).dlclose(self.library._handle)
                self.logger.info("库连接已关闭")
            except Exception as e:
                self.logger.warning(f"关闭库连接时出错: {e}")
            finally:
                self.library = None
                self._functions.clear()


class EnhancedCppInterface:
    """
    增强的C++接口
    高级封装，提供更友好的Python接口
    """
    
    def __init__(self, library_path: Optional[str] = None):
        """
        初始化增强接口
        
        Args:
            library_path: 库文件路径
        """
        self.adapter = CppLibraryAdapter(library_path)
        self.data_converter = DataConverter()
        self.logger = logging.getLogger(__name__)
        
        # 缓存一些引擎实例
        self._engine_cache = {}
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.HIGH)
    def create_engine(self, mass: float = 1.0) -> int:
        """
        创建黑洞引擎
        
        Args:
            mass: 黑洞质量
            
        Returns:
            引擎句柄
        """
        func = self.adapter.get_function("create_engine")
        if not func:
            raise FunctionNotFoundError("create_engine函数未找到")
        
        engine_handle = func(c_double(mass))
        if not engine_handle:
            raise RuntimeError("引擎创建失败")
        
        self._engine_cache[engine_handle] = {"mass": mass, "created": True}
        self.logger.info(f"创建引擎成功，句柄: {engine_handle}")
        return engine_handle
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM)
    def destroy_engine(self, engine_handle: int) -> bool:
        """
        销毁引擎
        
        Args:
            engine_handle: 引擎句柄
            
        Returns:
            是否成功
        """
        func = self.adapter.get_function("destroy_engine")
        if not func:
            raise FunctionNotFoundError("destroy_engine函数未找到")
        
        result = func(c_void_p(engine_handle))
        
        if engine_handle in self._engine_cache:
            del self._engine_cache[engine_handle]
        
        self.logger.info(f"销毁引擎: {engine_handle}")
        return bool(result)
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM)
    def set_config(self, engine_handle: int, config: Dict[str, Any]) -> bool:
        """
        设置引擎配置
        
        Args:
            engine_handle: 引擎句柄
            config: 配置字典
            
        Returns:
            是否成功
        """
        func = self.adapter.get_function("set_config")
        if not func:
            raise FunctionNotFoundError("set_config函数未找到")
        
        # 将Python字典转换为C++可理解的格式
        # 这里简化处理，实际中可能需要更复杂的转换
        config_dict = self.data_converter.python_to_cpp_ray if isinstance(config, Ray) else config
        
        # 模拟C++函数调用
        result = func(c_void_p(engine_handle), c_void_p(config_dict))
        return bool(result)
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM)
    def get_schwarzschild_radius(self, engine_handle: int) -> float:
        """
        获取施瓦西半径
        
        Args:
            engine_handle: 引擎句柄
            
        Returns:
            施瓦西半径
        """
        func = self.adapter.get_function("get_schwarzschild_radius")
        if not func:
            raise FunctionNotFoundError("get_schwarzschild_radius函数未找到")
        
        return func(c_void_p(engine_handle))
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM)
    def get_photon_sphere_radius(self, engine_handle: int) -> float:
        """
        获取光子球半径
        
        Args:
            engine_handle: 引擎句柄
            
        Returns:
            光子球半径
        """
        func = self.adapter.get_function("get_photon_sphere_radius")
        if not func:
            raise FunctionNotFoundError("get_photon_sphere_radius函数未找到")
        
        return func(c_void_p(engine_handle))
    
    @error_handler(ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM)
    def compute_light_ray(self, 
                         engine_handle: int,
                         impact_parameter: float,
                         initial_radius: float,
                         final_radius: float) -> List[Vector3D]:
        """
        计算光线轨迹
        
        Args:
            engine_handle: 引擎句柄
            impact_parameter: 冲击参数
            initial_radius: 初始半径
            final_radius: 最终半径
            
        Returns:
            轨迹点列表
        """
        func = self.adapter.get_function("compute_light_ray")
        if not func:
            raise FunctionNotFoundError("compute_light_ray函数未找到")
        
        # 调用C++函数
        result_ptr = func(c_void_p(engine_handle), 
                         c_double(impact_parameter),
                         c_double(initial_radius),
                         c_double(final_radius))
        
        if not result_ptr:
            return []
        
        # 转换结果 - 这里需要根据实际的C++返回格式实现
        # 暂时返回空列表，实际使用时需要根据具体的C++实现来转换
        return []
    
    def list_available_functions(self) -> List[str]:
        """列出所有可用的函数"""
        return self.adapter.list_functions()
    
    def get_engine_info(self, engine_handle: int) -> Dict[str, Any]:
        """获取引擎信息"""
        if engine_handle not in self._engine_cache:
            return {"error": "引擎句柄无效"}
        
        info = self._engine_cache[engine_handle].copy()
        
        # 添加运行时信息
        try:
            info["schwarzschild_radius"] = self.get_schwarzschild_radius(engine_handle)
            info["photon_sphere_radius"] = self.get_photon_sphere_radius(engine_handle)
        except Exception as e:
            info["runtime_error"] = str(e)
        
        return info
    
    def close(self):
        """关闭接口"""
        # 清理所有缓存的引擎
        for handle in list(self._engine_cache.keys()):
            try:
                self.destroy_engine(handle)
            except Exception as e:
                self.logger.warning(f"清理引擎 {handle} 时出错: {e}")
        
        self.adapter.close()


# 便捷函数
def create_enhanced_interface(library_path: Optional[str] = None) -> EnhancedCppInterface:
    """
    创建增强的C++接口
    
    Args:
        library_path: 库文件路径
        
    Returns:
        增强接口实例
    """
    return EnhancedCppInterface(library_path)


def get_interface_info() -> Dict[str, Any]:
    """获取接口信息"""
    config = get_config()
    return {
        "library_paths": config.get_library_paths(),
        "default_library": config.get_default_library_path(),
        "platform": sys.platform,
        "ctypes_version": getattr(ctypes, '__version__', 'unknown'),
    }


# 全局默认接口实例
_default_interface: Optional[EnhancedCppInterface] = None
_interface_lock = threading.RLock()


def get_default_interface() -> EnhancedCppInterface:
    """获取默认接口实例"""
    global _default_interface
    
    with _interface_lock:
        if _default_interface is None:
            _default_interface = create_enhanced_interface()
        
        return _default_interface


def reset_default_interface():
    """重置默认接口"""
    global _default_interface
    
    with _interface_lock:
        if _default_interface:
            _default_interface.close()
            _default_interface = None


if __name__ == "__main__":
    # 测试接口
    try:
        interface = get_default_interface()
        print("接口信息:", get_interface_info())
        
        # 列出可用函数
        functions = interface.list_available_functions()
        print("可用函数:", functions)
        
    except Exception as e:
        print(f"接口测试失败: {e}")
        import traceback
        traceback.print_exc()