"""
Python-C++集成模块配置
提供对C++引擎的集成配置和路径管理
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

# 平台检测
PLATFORM = sys.platform
IS_WINDOWS = PLATFORM.startswith("win")
IS_MACOS = PLATFORM == "darwin"
IS_LINUX = PLATFORM.startswith("linux")

# 库文件扩展名
LIBRARY_EXTENSIONS = {
    "windows": ".dll",
    "darwin": ".dylib", 
    "linux": ".so"
}

# 默认库名
DEFAULT_LIBRARY_NAMES = ["libblackhole", "blackhole", "blackhole_physics"]


@dataclass
class LibraryPath:
    """库路径信息"""
    path: str
    exists: bool
    is_absolute: bool
    platform: str


class CppIntegrationConfig:
    """
    C++集成配置管理类
    管理库路径、编译选项和运行时配置
    """
    
    def __init__(self):
        """初始化配置"""
        self._logger = logging.getLogger(__name__)
        self._library_paths = self._discover_library_paths()
        self._default_library = self._find_default_library()
        self._compile_time_config = self._get_compile_time_config()
    
    def _discover_library_paths(self) -> List[LibraryPath]:
        """自动发现库路径"""
        paths = []
        
        # 可能的库路径
        possible_paths = [
            # 项目内相对路径
            os.path.join(os.path.dirname(__file__), "..", "cpp", "blackhole"),
            os.path.join(os.path.dirname(__file__), "..", "cpp"),
            
            # 当前目录
            os.path.dirname(__file__),
            
            # 系统路径
            "/usr/local/lib",
            "/usr/lib",
            "/usr/lib/x86_64-linux-gnu",
            
            # 用户路径
            os.path.expanduser("~/.local/lib"),
            os.path.expanduser("~/lib"),
        ]
        
        # 添加当前Python路径
        python_lib_paths = sys.path
        for p in python_lib_paths:
            if p:
                possible_paths.append(p)
        
        # 检测每个路径
        for path in possible_paths:
            if not os.path.exists(path):
                continue
                
            # 查找库文件
            for lib_name in DEFAULT_LIBRARY_NAMES:
                for ext in LIBRARY_EXTENSIONS.values():
                    lib_path = os.path.join(path, lib_name + ext)
                    if os.path.exists(lib_path):
                        paths.append(LibraryPath(
                            path=lib_path,
                            exists=True,
                            is_absolute=os.path.isabs(lib_path),
                            platform=PLATFORM
                        ))
        
        self._logger.info(f"发现 {len(paths)} 个库文件")
        return paths
    
    def _find_default_library(self) -> Optional[str]:
        """查找默认库路径"""
        # 首先尝试项目内的库
        for lib_path in self._library_paths:
            if "cpp/blackhole" in lib_path.path:
                return lib_path.path
        
        # 然后尝试任何可用的库
        if self._library_paths:
            return self._library_paths[0].path
        
        return None
    
    def _get_compile_time_config(self) -> Dict[str, Any]:
        """获取编译时配置"""
        config = {
            "cxx_standard": "C++17",
            "high_precision": True,
            "openmp_enabled": True,
            "numpy_required": True,
            "python_bindings": True,
        }
        
        # 检查编译器支持
        try:
            import subprocess
            
            # 检查OpenMP
            result = subprocess.run(
                ["g++", "--version"], 
                capture_output=True, 
                text=True
            )
            if result.returncode == 0:
                config["compiler"] = "g++"
                config["compiler_version"] = result.stdout.split("\n")[0]
            else:
                config["compiler"] = "unknown"
            
            # 检查cmake
            result = subprocess.run(
                ["cmake", "--version"], 
                capture_output=True, 
                text=True
            )
            if result.returncode == 0:
                cmake_version = result.stdout.split("\n")[0].split()[-1]
                config["cmake_version"] = cmake_version
                
        except Exception as e:
            self._logger.warning(f"无法检测编译信息: {e}")
        
        return config
    
    def get_library_paths(self) -> List[str]:
        """获取所有库路径"""
        return [lib.path for lib in self._library_paths if lib.exists]
    
    def get_default_library_path(self) -> Optional[str]:
        """获取默认库路径"""
        return self._default_library
    
    def validate_library(self, library_path: str) -> Dict[str, Any]:
        """验证库文件"""
        validation_result = {
            "valid": False,
            "path": library_path,
            "exists": False,
            "readable": False,
            "architecture": None,
            "python_compatible": False,
            "errors": []
        }
        
        if not os.path.exists(library_path):
            validation_result["errors"].append("库文件不存在")
            return validation_result
        
        validation_result["exists"] = True
        
        if not os.access(library_path, os.R_OK):
            validation_result["errors"].append("库文件不可读")
            return validation_result
        
        validation_result["readable"] = True
        
        try:
            import ctypes
            
            # 尝试加载库
            lib = ctypes.CDLL(library_path)
            validation_result["valid"] = True
            validation_result["python_compatible"] = True
            
        except Exception as e:
            validation_result["errors"].append(f"加载失败: {e}")
        
        # 检查文件架构（如果可能）
        try:
            if IS_LINUX:
                result = os.popen(f"file {library_path}").read()
                if "ELF" in result:
                    validation_result["architecture"] = "ELF"
            elif IS_MACOS:
                result = os.popen(f"file {library_path}").read()
                if "Mach-O" in result:
                    validation_result["architecture"] = "Mach-O"
        except Exception:
            pass
        
        return validation_result
    
    def get_build_instructions(self) -> Dict[str, str]:
        """获取构建说明"""
        instructions = {
            "overview": "如果未找到预编译的动态库，您需要从源码构建",
            "requirements": [
                "CMake (>= 3.16)",
                "C++17 编译器 (g++ 或 clang++)",
                "Python3 和 numpy",
                "OpenMP (可选，用于并行计算)"
            ],
            "build_steps": [
                "cd code/cpp/blackhole",
                "chmod +x build_shared_library.sh",
                "./build_shared_library.sh"
            ],
            "expected_output": "libblackhole.so (Linux), libblackhole.dylib (macOS), blackhole.dll (Windows)",
            "troubleshooting": [
                "确保安装了所有依赖项",
                "检查Python numpy是否正确安装",
                "如果OpenMP不可用，构建脚本会自动禁用",
                "查看构建日志获取详细错误信息"
            ]
        }
        return instructions
    
    def get_runtime_config(self) -> Dict[str, Any]:
        """获取运行时配置"""
        return {
            "platform": PLATFORM,
            "library_paths": self.get_library_paths(),
            "default_library": self.get_default_library_path(),
            "compile_config": self._compile_time_config,
            "python_version": sys.version,
            "ctypes_version": getattr(ctypes, '__version__', 'unknown'),
        }
    
    def __str__(self) -> str:
        """字符串表示"""
        return f"CppIntegrationConfig(平台={PLATFORM}, 库路径数={len(self._library_paths)})"
    
    def __repr__(self) -> str:
        """详细字符串表示"""
        return (f"CppIntegrationConfig("
                f"platform='{PLATFORM}', "
                f"libraries={len(self._library_paths)}, "
                f"default='{self._default_library}')")


class EnvironmentChecker:
    """
    环境检查器
    检查Python环境和依赖项
    """
    
    @staticmethod
    def check_python_environment() -> Dict[str, Any]:
        """检查Python环境"""
        info = {
            "python_version": f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
            "python_executable": sys.executable,
            "python_path": sys.path,
            "platform": PLATFORM,
            "architecture": os.name,
        }
        
        # 检查重要的Python模块
        required_modules = [
            "ctypes", "numpy", "logging", "threading", 
            "concurrent.futures", "multiprocessing"
        ]
        
        optional_modules = [
            "psutil", "scipy", "matplotlib", "plotly"
        ]
        
        info["required_modules"] = {}
        for module in required_modules:
            try:
                __import__(module)
                info["required_modules"][module] = True
            except ImportError:
                info["required_modules"][module] = False
        
        info["optional_modules"] = {}
        for module in optional_modules:
            try:
                __import__(module)
                info["optional_modules"][module] = True
            except ImportError:
                info["optional_modules"][module] = False
        
        return info
    
    @staticmethod
    def check_system_dependencies() -> Dict[str, Any]:
        """检查系统依赖项"""
        dependencies = {}
        
        # 检查C++编译器
        for compiler in ["g++", "clang++"]:
            try:
                import subprocess
                result = subprocess.run(
                    [compiler, "--version"], 
                    capture_output=True, 
                    text=True,
                    timeout=10
                )
                if result.returncode == 0:
                    dependencies[compiler] = {
                        "available": True,
                        "version": result.stdout.split("\n")[0]
                    }
                else:
                    dependencies[compiler] = {"available": False}
            except Exception:
                dependencies[compiler] = {"available": False}
        
        # 检查CMake
        try:
            import subprocess
            result = subprocess.run(
                ["cmake", "--version"], 
                capture_output=True, 
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                dependencies["cmake"] = {
                    "available": True,
                    "version": result.stdout.split("\n")[0]
                }
            else:
                dependencies["cmake"] = {"available": False}
        except Exception:
            dependencies["cmake"] = {"available": False}
        
        return dependencies
    
    def get_full_report(self) -> Dict[str, Any]:
        """获取完整的环境报告"""
        config = CppIntegrationConfig()
        
        report = {
            "timestamp": str(Path(__file__).stat().st_mtime),
            "config": config.get_runtime_config(),
            "python_environment": self.check_python_environment(),
            "system_dependencies": self.check_system_dependencies(),
        }
        
        # 检查库文件状态
        if config.get_default_library_path():
            validation = config.validate_library(config.get_default_library_path())
            report["library_status"] = validation
        else:
            report["library_status"] = {
                "valid": False,
                "message": "未找到库文件",
                "build_instructions": config.get_build_instructions()
            }
        
        return report


# 全局配置实例
global_config = CppIntegrationConfig()
environment_checker = EnvironmentChecker()


def get_config() -> CppIntegrationConfig:
    """获取全局配置"""
    return global_config


def check_environment() -> Dict[str, Any]:
    """检查环境"""
    return environment_checker.get_full_report()


def print_environment_status():
    """打印环境状态"""
    report = environment_checker.get_full_report()
    
    print("=" * 60)
    print("Python-C++集成环境状态")
    print("=" * 60)
    
    print(f"Python版本: {report['python_environment']['python_version']}")
    print(f"平台: {report['python_environment']['platform']}")
    print(f"Python路径: {report['python_environment']['python_executable']}")
    
    print("\n依赖模块状态:")
    for module, available in report['python_environment']['required_modules'].items():
        status = "✓" if available else "✗"
        print(f"  {status} {module}")
    
    print("\n可选模块状态:")
    for module, available in report['python_environment']['optional_modules'].items():
        status = "✓" if available else "✗"
        print(f"  {status} {module}")
    
    print("\n系统依赖项:")
    for dep, info in report['system_dependencies'].items():
        status = "✓" if info.get('available') else "✗"
        version = info.get('version', 'N/A')
        print(f"  {status} {dep}: {version}")
    
    print("\n库文件状态:")
    lib_status = report.get('library_status', {})
    if lib_status.get('valid'):
        print(f"  ✓ 库文件可用: {lib_status['path']}")
    else:
        print("  ✗ 库文件不可用")
        if 'message' in lib_status:
            print(f"    原因: {lib_status['message']}")
    
    print("=" * 60)


if __name__ == "__main__":
    print_environment_status()