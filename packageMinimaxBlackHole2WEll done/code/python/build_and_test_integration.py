#!/usr/bin/env python3
"""
构建和测试Python-C++集成模块
自动构建C++动态库并测试Python接口
"""

import os
import sys
import subprocess
import logging
import tempfile
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

from cpp_integration_config import get_config, check_environment, print_environment_status
from ctypes_interface import create_enhanced_interface, get_interface_info
from error_handler import error_handler, ErrorType, ErrorSeverity
from performance import performance_optimizer, memory_manager


class BuildTester:
    """构建和测试管理器"""
    
    def __init__(self):
        """初始化"""
        self.logger = logging.getLogger(__name__)
        self.config = get_config()
        self.workspace_root = Path(__file__).parent.parent.parent
        self.cpp_source_dir = self.workspace_root / "code" / "cpp" / "blackhole"
        self.build_script = self.cpp_source_dir / "build_shared_library.sh"
    
    def setup_logging(self):
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('build_test.log')
            ]
        )
    
    def check_environment(self) -> Dict[str, Any]:
        """检查构建环境"""
        self.logger.info("检查构建环境...")
        
        # 基本环境检查
        env_report = check_environment()
        
        # 检查构建脚本
        if not self.build_script.exists():
            raise FileNotFoundError(f"构建脚本不存在: {self.build_script}")
        
        # 检查C++源码
        cpp_files = list(self.cpp_source_dir.glob("*.cpp"))
        h_files = list(self.cpp_source_dir.glob("*.h"))
        
        if not cpp_files:
            raise FileNotFoundError("未找到C++源码文件")
        
        self.logger.info(f"找到 {len(cpp_files)} 个C++文件和 {len(h_files)} 个头文件")
        
        env_report["build_script"] = str(self.build_script)
        env_report["cpp_files"] = [str(f) for f in cpp_files]
        env_report["cpp_source_dir"] = str(self.cpp_source_dir)
        
        return env_report
    
    def build_library(self) -> bool:
        """构建动态库"""
        self.logger.info("开始构建C++动态库...")
        
        try:
            # 确保构建脚本可执行
            if os.name != 'nt':  # 非Windows
                os.chmod(self.build_script, 0o755)
            
            # 运行构建脚本
            cmd = [str(self.build_script)]
            
            self.logger.info(f"执行命令: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=str(self.cpp_source_dir),
                capture_output=True,
                text=True,
                timeout=600  # 10分钟超时
            )
            
            if result.returncode == 0:
                self.logger.info("构建成功!")
                self.logger.info("构建输出:")
                self.logger.info(result.stdout)
                return True
            else:
                self.logger.error("构建失败!")
                self.logger.error("错误输出:")
                self.logger.error(result.stderr)
                self.logger.error("标准输出:")
                self.logger.error(result.stdout)
                return False
                
        except subprocess.TimeoutExpired:
            self.logger.error("构建超时")
            return False
        except Exception as e:
            self.logger.error(f"构建过程出错: {e}")
            return False
    
    def find_built_library(self) -> Optional[str]:
        """查找构建的库文件"""
        self.logger.info("查找构建的库文件...")
        
        # 搜索可能的库文件位置
        search_paths = [
            self.cpp_source_dir,
            self.cpp_source_dir / "build",
            self.workspace_root / "code" / "cpp" / "blackhole",
        ]
        
        library_names = ["libblackhole", "blackhole", "blackhole_physics"]
        extensions = [".so", ".dylib", ".dll"]
        
        for search_path in search_paths:
            if not search_path.exists():
                continue
                
            for lib_name in library_names:
                for ext in extensions:
                    lib_path = search_path / f"{lib_name}{ext}"
                    if lib_path.exists():
                        self.logger.info(f"找到库文件: {lib_path}")
                        return str(lib_path)
        
        self.logger.warning("未找到构建的库文件")
        return None
    
    def test_python_interface(self, library_path: str) -> Dict[str, Any]:
        """测试Python接口"""
        self.logger.info("测试Python接口...")
        
        test_results = {
            "library_path": library_path,
            "tests_passed": 0,
            "tests_failed": 0,
            "test_details": []
        }
        
        try:
            # 测试1: 创建增强接口
            try:
                interface = create_enhanced_interface(library_path)
                test_results["tests_passed"] += 1
                test_results["test_details"].append({
                    "test": "创建增强接口",
                    "status": "PASS",
                    "message": "接口创建成功"
                })
            except Exception as e:
                test_results["tests_failed"] += 1
                test_results["test_details"].append({
                    "test": "创建增强接口",
                    "status": "FAIL",
                    "message": str(e)
                })
                return test_results
            
            # 测试2: 列出可用函数
            try:
                functions = interface.list_available_functions()
                test_results["tests_passed"] += 1
                test_results["test_details"].append({
                    "test": "列出可用函数",
                    "status": "PASS",
                    "message": f"找到 {len(functions)} 个函数"
                })
                test_results["functions"] = functions
            except Exception as e:
                test_results["tests_failed"] += 1
                test_results["test_details"].append({
                    "test": "列出可用函数",
                    "status": "FAIL",
                    "message": str(e)
                })
            
            # 测试3: 创建引擎
            try:
                engine_handle = interface.create_engine(1.0)
                test_results["tests_passed"] += 1
                test_results["test_details"].append({
                    "test": "创建引擎",
                    "status": "PASS",
                    "message": f"引擎句柄: {engine_handle}"
                })
                test_results["engine_handle"] = engine_handle
            except Exception as e:
                test_results["tests_failed"] += 1
                test_results["test_details"].append({
                    "test": "创建引擎",
                    "status": "FAIL",
                    "message": str(e)
                })
            
            # 测试4: 获取引擎信息
            try:
                if 'engine_handle' in test_results:
                    info = interface.get_engine_info(test_results['engine_handle'])
                    test_results["tests_passed"] += 1
                    test_results["test_details"].append({
                        "test": "获取引擎信息",
                        "status": "PASS",
                        "message": "信息获取成功"
                    })
                    test_results["engine_info"] = info
            except Exception as e:
                test_results["tests_failed"] += 1
                test_results["test_details"].append({
                    "test": "获取引擎信息",
                    "status": "FAIL",
                    "message": str(e)
                })
            
            # 测试5: 清理引擎
            try:
                if 'engine_handle' in test_results:
                    interface.destroy_engine(test_results['engine_handle'])
                    test_results["tests_passed"] += 1
                    test_results["test_details"].append({
                        "test": "清理引擎",
                        "status": "PASS",
                        "message": "引擎清理成功"
                    })
            except Exception as e:
                test_results["tests_failed"] += 1
                test_results["test_details"].append({
                    "test": "清理引擎",
                    "status": "FAIL",
                    "message": str(e)
                })
            
            # 清理接口
            try:
                interface.close()
            except Exception:
                pass
            
        except Exception as e:
            test_results["tests_failed"] += 1
            test_results["test_details"].append({
                "test": "接口测试",
                "status": "FAIL",
                "message": f"测试过程出错: {e}"
            })
        
        return test_results
    
    def run_performance_test(self, library_path: str) -> Dict[str, Any]:
        """运行性能测试"""
        self.logger.info("运行性能测试...")
        
        perf_results = {
            "library_path": library_path,
            "tests": {}
        }
        
        try:
            # 创建测试用的增强接口
            interface = create_enhanced_interface(library_path)
            
            # 测试1: 引擎创建性能
            @performance_optimizer.memoize(maxsize=16)
            def create_test_engine(mass):
                return interface.create_engine(mass)
            
            # 测量创建引擎的时间
            import time
            start_time = time.time()
            handle = create_test_engine(1.0)
            creation_time = time.time() - start_time
            
            perf_results["tests"]["engine_creation"] = {
                "time_seconds": creation_time,
                "success": True
            }
            
            # 测试2: 获取信息性能
            start_time = time.time()
            for _ in range(10):
                info = interface.get_engine_info(handle)
            info_time = (time.time() - start_time) / 10
            
            perf_results["tests"]["get_info"] = {
                "average_time_seconds": info_time,
                "success": True
            }
            
            # 清理
            interface.destroy_engine(handle)
            interface.close()
            
        except Exception as e:
            perf_results["tests"]["error"] = {
                "message": str(e),
                "success": False
            }
        
        return perf_results
    
    def generate_report(self, env_report: Dict, build_success: bool, 
                       library_path: Optional[str], test_results: Dict, 
                       perf_results: Dict) -> str:
        """生成测试报告"""
        report = []
        report.append("=" * 80)
        report.append("Python-C++集成模块构建和测试报告")
        report.append("=" * 80)
        report.append("")
        
        # 环境信息
        report.append("1. 环境信息")
        report.append("-" * 40)
        report.append(f"Python版本: {env_report['python_environment']['python_version']}")
        report.append(f"平台: {env_report['python_environment']['platform']}")
        report.append(f"构建脚本: {env_report.get('build_script', 'N/A')}")
        report.append("")
        
        # 构建结果
        report.append("2. 构建结果")
        report.append("-" * 40)
        report.append(f"构建状态: {'成功' if build_success else '失败'}")
        report.append(f"库文件路径: {library_path or '未找到'}")
        if library_path:
            report.append(f"库文件大小: {os.path.getsize(library_path) / 1024:.1f} KB")
        report.append("")
        
        # 接口测试结果
        if test_results:
            report.append("3. 接口测试结果")
            report.append("-" * 40)
            total_tests = test_results["tests_passed"] + test_results["tests_failed"]
            report.append(f"总测试数: {total_tests}")
            report.append(f"通过: {test_results['tests_passed']}")
            report.append(f"失败: {test_results['tests_failed']}")
            report.append(f"成功率: {test_results['tests_passed'] / total_tests * 100:.1f}%")
            report.append("")
            
            report.append("详细结果:")
            for detail in test_results["test_details"]:
                status_symbol = "✓" if detail["status"] == "PASS" else "✗"
                report.append(f"  {status_symbol} {detail['test']}: {detail['message']}")
            report.append("")
        
        # 性能测试结果
        if perf_results and "tests" in perf_results:
            report.append("4. 性能测试结果")
            report.append("-" * 40)
            for test_name, result in perf_results["tests"].items():
                if test_name == "error":
                    report.append(f"性能测试失败: {result['message']}")
                else:
                    report.append(f"{test_name}: {result}")
            report.append("")
        
        # 使用建议
        report.append("5. 使用建议")
        report.append("-" * 40)
        if build_success and library_path:
            report.append("✓ C++库构建成功，Python接口可用")
            report.append("✓ 可以开始使用黑洞物理引擎")
            report.append("")
            report.append("使用示例:")
            report.append("```python")
            report.append("from ctypes_interface import create_enhanced_interface")
            report.append("")
            report.append("interface = create_enhanced_interface()")
            report.append("engine = interface.create_engine(1.0)")
            report.append("# 进行物理计算...")
            report.append("interface.destroy_engine(engine)")
            report.append("```")
        else:
            report.append("✗ 构建或测试失败，请检查错误信息")
            report.append("")
            report.append("故障排除:")
            report.append("- 确保安装了所有依赖项")
            report.append("- 检查CMake和C++编译器")
            report.append("- 查看构建日志获取详细信息")
        
        report.append("")
        report.append("=" * 80)
        
        return "\n".join(report)
    
    def run_full_test(self) -> bool:
        """运行完整测试"""
        self.setup_logging()
        
        try:
            # 1. 检查环境
            env_report = self.check_environment()
            
            # 2. 尝试构建
            build_success = self.build_library()
            library_path = None
            
            if build_success:
                # 3. 查找构建的库
                library_path = self.find_built_library()
            else:
                # 4. 尝试使用现有的库
                library_path = self.config.get_default_library_path()
            
            # 5. 测试Python接口
            test_results = {}
            if library_path:
                test_results = self.test_python_interface(library_path)
            
            # 6. 性能测试
            perf_results = {}
            if library_path:
                perf_results = self.run_performance_test(library_path)
            
            # 7. 生成报告
            report = self.generate_report(env_report, build_success, library_path, 
                                        test_results, perf_results)
            
            print(report)
            
            # 保存报告到文件
            with open('integration_test_report.txt', 'w', encoding='utf-8') as f:
                f.write(report)
            
            # 返回测试是否成功
            return build_success and test_results.get("tests_failed", 0) == 0
            
        except Exception as e:
            self.logger.error(f"测试过程出错: {e}")
            import traceback
            traceback.print_exc()
            return False


def main():
    """主函数"""
    print("Python-C++黑洞物理引擎集成测试")
    print("=" * 50)
    
    # 显示环境状态
    print_environment_status()
    print()
    
    # 创建测试器并运行测试
    tester = BuildTester()
    success = tester.run_full_test()
    
    if success:
        print("\n✓ 集成测试通过！")
        sys.exit(0)
    else:
        print("\n✗ 集成测试失败！")
        sys.exit(1)


if __name__ == "__main__":
    main()