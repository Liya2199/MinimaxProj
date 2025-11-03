"""
核心C++引擎接口模块
使用ctypes加载和管理C++动态库
"""

import ctypes
import os
import sys
import logging
from typing import Any, Dict, Optional, List, Tuple, Union
from threading import Lock

# 错误定义
class EngineError(Exception):
    """引擎异常基类"""
    pass

class LibraryLoadError(EngineError):
    """库加载异常"""
    pass

class FunctionCallError(EngineError):
    """函数调用异常"""
    pass

# 指针类型定义
try:
    # C++指针处理
    from ctypes import c_void_p, c_char_p, c_double, c_int, c_size_t
except ImportError:
    c_void_p = ctypes.c_void_p
    c_char_p = ctypes.c_char_p
    c_double = ctypes.c_double
    c_int = ctypes.c_int
    c_size_t = ctypes.c_size_t


class CppEngineInterface:
    """
    C++引擎接口类
    负责加载和管理C++动态库，提供安全的函数调用接口
    """
    
    def __init__(self, library_path: Optional[str] = None):
        """
        初始化C++引擎接口
        
        Args:
            library_path: C++动态库路径，如果为None则尝试自动检测
        """
        self.library_path = self._find_library_path(library_path)
        self.library = None
        self._lock = Lock()
        self._functions = {}
        self._logger = logging.getLogger(__name__)
        
        self.load_library()
    
    def _find_library_path(self, library_path: Optional[str]) -> str:
        """查找C++动态库路径"""
        if library_path:
            if os.path.exists(library_path):
                return library_path
            else:
                raise LibraryLoadError(f"指定库路径不存在: {library_path}")
        
        # 尝试自动检测
        possible_paths = [
            os.path.join(os.path.dirname(__file__), '..', 'cpp', 'blackhole', 'libblackhole.so'),
            os.path.join(os.path.dirname(__file__), '..', 'cpp', 'blackhole', 'libblackhole.dylib'),
            os.path.join(os.path.dirname(__file__), '..', 'cpp', 'blackhole', 'blackhole.dll'),
            '/workspace/code/cpp/blackhole/libblackhole.so',
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        raise LibraryLoadError("无法找到C++动态库，请检查路径")
    
    def load_library(self) -> None:
        """加载C++动态库"""
        try:
            with self._lock:
                if self.library is not None:
                    return  # 已经加载过了
                
                # 加载共享库
                if sys.platform == "darwin":  # macOS
                    self.library = ctypes.CDLL(self.library_path, mode=ctypes.RTLD_GLOBAL)
                elif sys.platform.startswith("win"):  # Windows
                    self.library = ctypes.windll.LoadLibrary(self.library_path)
                else:  # Linux
                    self.library = ctypes.CDLL(self.library_path, mode=ctypes.RTLD_GLOBAL)
                
                self._logger.info(f"成功加载C++库: {self.library_path}")
                
                # 初始化库函数
                self._initialize_functions()
                
        except OSError as e:
            raise LibraryLoadError(f"加载库失败: {e}") from e
    
    def _initialize_functions(self) -> None:
        """初始化C++库函数指针"""
        try:
            # 基本初始化函数
            self._functions['init_engine'] = self.library.init_engine
            self._functions['init_engine'].argtypes = [c_int]  # 参数个数
            self._functions['init_engine'].restype = ctypes.c_bool
            
            # 销毁引擎函数
            self._functions['destroy_engine'] = self.library.destroy_engine
            self._functions['destroy_engine'].restype = ctypes.c_bool
            
            # 单个光线计算函数
            self._functions['calculate_ray'] = self.library.calculate_ray
            self._functions['calculate_ray'].argtypes = [
                ctypes.c_double, ctypes.c_double, ctypes.c_double,  # 初始位置
                ctypes.c_double, ctypes.c_double, ctypes.c_double,  # 初始方向
                ctypes.POINTER(ctypes.c_double),  # 结果指针
                ctypes.c_int  # 结果大小
            ]
            self._functions['calculate_ray'].restype = ctypes.c_bool
            
            # 批量光线计算函数
            self._functions['calculate_batch_rays'] = self.library.calculate_batch_rays
            self._functions['calculate_batch_rays'].argtypes = [
                ctypes.POINTER(ctypes.c_double),  # 初始位置数组
                ctypes.POINTER(ctypes.c_double),  # 初始方向数组
                ctypes.POINTER(ctypes.c_double),  # 结果数组
                ctypes.c_int,  # 光线数量
                ctypes.c_int  # 批量大小
            ]
            self._functions['calculate_batch_rays'].restype = ctypes.c_bool
            
            self._logger.info("C++库函数初始化完成")
            
        except AttributeError as e:
            self._logger.warning(f"某些C++函数可能不存在: {e}")
    
    def call_function(self, func_name: str, *args, **kwargs) -> Any:
        """
        安全调用C++函数
        
        Args:
            func_name: 函数名
            *args: 函数参数
            **kwargs: 关键字参数
            
        Returns:
            函数返回值
            
        Raises:
            FunctionCallError: 函数调用失败
        """
        try:
            with self._lock:
                if func_name not in self._functions:
                    raise FunctionCallError(f"函数不存在: {func_name}")
                
                func = self._functions[func_name]
                result = func(*args)
                return result
                
        except Exception as e:
            raise FunctionCallError(f"调用函数 {func_name} 失败: {e}") from e
    
    def init_engine(self, argc: int = 0) -> bool:
        """初始化引擎"""
        return self.call_function('init_engine', argc)
    
    def destroy_engine(self) -> bool:
        """销毁引擎"""
        return self.call_function('destroy_engine')
    
    def calculate_ray(self, position: List[float], direction: List[float]) -> List[float]:
        """
        计算单条光线轨迹
        
        Args:
            position: 初始位置 [x, y, z]
            direction: 初始方向 [dx, dy, dz]
            
        Returns:
            计算结果数组
        """
        if len(position) != 3 or len(direction) != 3:
            raise ValueError("位置和方向必须是3D向量")
        
        # 准备参数
        pos_array = (ctypes.c_double * 3)(*position)
        dir_array = (ctypes.c_double * 3)(*direction)
        
        # 分配结果缓冲区（这里假设最大100个点）
        max_points = 100
        result_size = ctypes.c_int(max_points)
        result_array = (ctypes.c_double * max_points)()
        
        # 调用C++函数
        success = self.call_function(
            'calculate_ray',
            pos_array,
            dir_array,
            result_array,
            result_size
        )
        
        if not success:
            raise FunctionCallError("光线计算失败")
        
        # 提取有效结果
        actual_size = result_size.value
        return [result_array[i] for i in range(min(actual_size, max_points))]
    
    def calculate_batch_rays(self, 
                           positions: List[List[float]], 
                           directions: List[List[float]], 
                           batch_size: int = 1000) -> List[List[float]]:
        """
        批量计算光线轨迹
        
        Args:
            positions: 初始位置列表
            directions: 初始方向列表
            batch_size: 批处理大小
            
        Returns:
            计算结果列表
        """
        if len(positions) != len(directions):
            raise ValueError("位置和方向数组长度必须相同")
        
        ray_count = len(positions)
        
        # 准备批量数据
        pos_array = (ctypes.c_double * (ray_count * 3))()
        dir_array = (ctypes.c_double * (ray_count * 3))()
        result_array = (ctypes.c_double * (ray_count * 100))()  # 假设每个光线最多100个点
        
        # 填充数据
        for i, (pos, dir_vec) in enumerate(zip(positions, directions)):
            if len(pos) != 3 or len(dir_vec) != 3:
                raise ValueError(f"第{i}条光线的位置和方向必须是3D向量")
            
            for j in range(3):
                pos_array[i * 3 + j] = pos[j]
                dir_array[i * 3 + j] = dir_vec[j]
        
        # 调用批量计算函数
        success = self.call_function(
            'calculate_batch_rays',
            pos_array,
            dir_array,
            result_array,
            ray_count,
            batch_size
        )
        
        if not success:
            raise FunctionCallError("批量光线计算失败")
        
        # 解析结果
        results = []
        points_per_ray = 100  # 假设每个光线最多100个点
        
        for i in range(ray_count):
            ray_result = []
            for j in range(points_per_ray):
                idx = i * points_per_ray + j
                if idx < len(result_array):
                    ray_result.append(result_array[idx])
            results.append(ray_result)
        
        return results
    
    def get_error_info(self) -> Dict[str, Any]:
        """获取错误信息"""
        return {
            'library_path': self.library_path,
            'loaded': self.library is not None,
            'available_functions': list(self._functions.keys())
        }
    
    def __enter__(self):
        """上下文管理器入口"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.destroy_engine()
        return False
    
    def __del__(self):
        """析构函数"""
        try:
            if self.library is not None:
                self.destroy_engine()
        except:
            pass  # 忽略析构时的异常