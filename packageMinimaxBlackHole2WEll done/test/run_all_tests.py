#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞模拟系统全面测试套件主运行脚本
协调运行所有类型的测试并生成综合报告
"""

import os
import sys
import subprocess
import json
import time
import argparse
from datetime import datetime
from typing import Dict, List, Tuple

# 添加测试目录路径
sys.path.insert(0, os.path.dirname(__file__))

class TestSuiteRunner:
    """测试套件运行器"""
    
    def __init__(self, test_dir: str = None):
        """初始化测试运行器"""
        self.test_dir = test_dir or os.path.dirname(__file__)
        self.workspace_dir = os.path.dirname(self.test_dir)
        self.results = {}
        self.start_time = datetime.now()
        
    def run_python_tests(self) -> Tuple[bool, Dict]:
        """运行Python测试"""
        print("=" * 60)
        print("运行Python测试套件")
        print("=" * 60)
        
        python_results = {}
        success = True
        
        try:
            # 1. 物理准确性验证测试
            print("\n1. 运行物理准确性验证测试...")
            result = subprocess.run([
                sys.executable, 
                'validation_tests/test_physics_accuracy.py'
            ], cwd=self.test_dir, capture_output=True, text=True)
            
            python_results['physics_accuracy'] = {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'returncode': result.returncode
            }
            
            if result.returncode != 0:
                success = False
                print("❌ 物理准确性测试失败")
            else:
                print("✅ 物理准确性测试通过")
            
            # 2. Python可视化和集成测试
            print("\n2. 运行Python可视化和集成测试...")
            result = subprocess.run([
                sys.executable,
                'python_tests/test_visualization_integration.py'
            ], cwd=self.test_dir, capture_output=True, text=True)
            
            python_results['visualization_integration'] = {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'returncode': result.returncode
            }
            
            if result.returncode != 0:
                success = False
                print("❌ Python可视化和集成测试失败")
            else:
                print("✅ Python可视化和集成测试通过")
            
            # 3. 系统集成测试
            print("\n3. 运行系统集成测试...")
            result = subprocess.run([
                sys.executable,
                'integration_tests/test_system_integration.py'
            ], cwd=self.test_dir, capture_output=True, text=True)
            
            python_results['system_integration'] = {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'returncode': result.returncode
            }
            
            if result.returncode != 0:
                success = False
                print("❌ 系统集成测试失败")
            else:
                print("✅ 系统集成测试通过")
            
            # 4. 性能基准测试
            print("\n4. 运行性能基准测试...")
            result = subprocess.run([
                sys.executable,
                'performance_tests/test_performance_benchmarks.py'
            ], cwd=self.test_dir, capture_output=True, text=True)
            
            python_results['performance_benchmarks'] = {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'returncode': result.returncode
            }
            
            if result.returncode != 0:
                print("⚠️  性能基准测试有部分失败")
            else:
                print("✅ 性能基准测试通过")
            
        except Exception as e:
            print(f"❌ Python测试运行出错: {e}")
            python_results['error'] = str(e)
            success = False
        
        return success, python_results
    
    def run_cpp_tests(self) -> Tuple[bool, Dict]:
        """运行C++测试"""
        print("\n" + "=" * 60)
        print("运行C++测试套件")
        print("=" * 60)
        
        cpp_results = {}
        success = True
        
        try:
            # 检查是否已编译
            cpp_test_dir = os.path.join(self.test_dir, 'cpp_tests')
            cmake_build_dir = os.path.join(cpp_test_dir, 'build')
            
            if not os.path.exists(cmake_build_dir):
                print("🔨 C++代码未编译，开始编译...")
                self._compile_cpp_tests(cpp_test_dir)
            
            # 运行C++单元测试
            print("\n1. 运行C++单元测试...")
            if os.path.exists(os.path.join(cmake_build_dir, 'blackhole_tests')):
                result = subprocess.run([
                    os.path.join(cmake_build_dir, 'blackhole_tests')
                ], cwd=cpp_test_dir, capture_output=True, text=True)
                
                cpp_results['unit_tests'] = {
                    'success': result.returncode == 0,
                    'output': result.stdout,
                    'error': result.stderr,
                    'returncode': result.returncode
                }
                
                if result.returncode == 0:
                    print("✅ C++单元测试通过")
                else:
                    print("❌ C++单元测试失败")
                    success = False
            else:
                print("⚠️  C++测试可执行文件不存在")
                success = False
            
            # 运行性能基准测试
            print("\n2. 运行C++性能基准测试...")
            if os.path.exists(os.path.join(cmake_build_dir, 'performance_benchmark')):
                result = subprocess.run([
                    os.path.join(cmake_build_dir, 'performance_benchmark')
                ], cwd=cpp_test_dir, capture_output=True, text=True)
                
                cpp_results['performance_benchmark'] = {
                    'success': result.returncode == 0,
                    'output': result.stdout,
                    'error': result.stderr,
                    'returncode': result.returncode
                }
                
                if result.returncode == 0:
                    print("✅ C++性能基准测试通过")
                else:
                    print("⚠️  C++性能基准测试有部分问题")
            else:
                print("⚠️  C++性能基准可执行文件不存在")
            
        except Exception as e:
            print(f"❌ C++测试运行出错: {e}")
            cpp_results['error'] = str(e)
            success = False
        
        return success, cpp_results
    
    def _compile_cpp_tests(self, cpp_test_dir: str):
        """编译C++测试"""
        try:
            build_dir = os.path.join(cpp_test_dir, 'build')
            os.makedirs(build_dir, exist_ok=True)
            
            # CMake配置
            result = subprocess.run([
                'cmake', '..'
            ], cwd=build_dir, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"CMake配置失败: {result.stderr}")
                return False
            
            # 编译
            result = subprocess.run([
                'cmake', '--build', '.'
            ], cwd=build_dir, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"编译失败: {result.stderr}")
                return False
            
            print("✅ C++代码编译成功")
            return True
            
        except Exception as e:
            print(f"❌ C++编译出错: {e}")
            return False
    
    def generate_comprehensive_report(self, python_results: Dict, cpp_results: Dict) -> str:
        """生成综合测试报告"""
        end_time = datetime.now()
        total_duration = (end_time - self.start_time).total_seconds()
        
        # 计算统计信息
        total_tests = 0
        passed_tests = 0
        failed_tests = 0
        
        for test_group in [python_results, cpp_results]:
            for test_name, test_result in test_group.items():
                if isinstance(test_result, dict) and 'success' in test_result:
                    total_tests += 1
                    if test_result['success']:
                        passed_tests += 1
                    else:
                        failed_tests += 1
        
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        # 生成报告
        report = f"""
# 黑洞模拟系统全面测试报告

## 测试摘要

- **测试开始时间**: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}
- **测试结束时间**: {end_time.strftime('%Y-%m-%d %H:%M:%S')}
- **总耗时**: {total_duration:.2f} 秒
- **总测试数**: {total_tests}
- **通过测试数**: {passed_tests}
- **失败测试数**: {failed_tests}
- **成功率**: {success_rate:.1f}%

## Python测试结果

"""
        
        for test_name, result in python_results.items():
            if isinstance(result, dict) and 'success' in result:
                status = "✅ 通过" if result['success'] else "❌ 失败"
                report += f"### {test_name.replace('_', ' ').title()}\n"
                report += f"**状态**: {status}\n"
                if result.get('output'):
                    report += f"**输出**: {result['output'][:200]}...\n"
                if result.get('error'):
                    report += f"**错误**: {result['error'][:200]}...\n"
                report += "\n"
        
        report += "\n## C++测试结果\n\n"
        
        for test_name, result in cpp_results.items():
            if isinstance(result, dict) and 'success' in result:
                status = "✅ 通过" if result['success'] else "❌ 失败"
                report += f"### {test_name.replace('_', ' ').title()}\n"
                report += f"**状态**: {status}\n"
                if result.get('output'):
                    report += f"**输出**: {result['output'][:200]}...\n"
                if result.get('error'):
                    report += f"**错误**: {result['error'][:200]}...\n"
                report += "\n"
        
        # 保存详细结果
        detailed_results = {
            'test_run_info': {
                'start_time': self.start_time.isoformat(),
                'end_time': end_time.isoformat(),
                'total_duration_seconds': total_duration,
                'workspace_dir': self.workspace_dir,
            },
            'summary': {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'failed_tests': failed_tests,
                'success_rate': success_rate,
            },
            'python_results': python_results,
            'cpp_results': cpp_results,
        }
        
        # 保存JSON格式的详细结果
        results_file = os.path.join(self.test_dir, 'test_results_detailed.json')
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(detailed_results, f, indent=2, ensure_ascii=False)
        
        # 保存Markdown报告
        report_file = os.path.join(self.test_dir, 'test_report.md')
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        return report, results_file, report_file
    
    def run_all_tests(self, skip_cpp: bool = False, skip_performance: bool = False) -> bool:
        """运行所有测试"""
        print("🚀 开始黑洞模拟系统全面测试套件")
        print(f"测试目录: {self.test_dir}")
        print(f"工作目录: {self.workspace_dir}")
        
        python_success, python_results = self.run_python_tests()
        
        cpp_success = True
        cpp_results = {}
        if not skip_cpp:
            cpp_success, cpp_results = self.run_cpp_tests()
        
        # 生成综合报告
        report, results_file, report_file = self.generate_comprehensive_report(python_results, cpp_results)
        
        # 输出最终结果
        print("\n" + "=" * 60)
        print("测试套件执行完成!")
        print("=" * 60)
        print(f"Python测试: {'✅ 通过' if python_success else '❌ 失败'}")
        if not skip_cpp:
            print(f"C++测试: {'✅ 通过' if cpp_success else '❌ 失败'}")
        
        print(f"\n详细报告已生成:")
        print(f"  📊 JSON结果: {results_file}")
        print(f"  📝 Markdown报告: {report_file}")
        
        return python_success and cpp_success

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='黑洞模拟系统测试套件')
    parser.add_argument('--skip-cpp', action='store_true', 
                       help='跳过C++测试')
    parser.add_argument('--skip-performance', action='store_true',
                       help='跳过性能测试')
    parser.add_argument('--test-dir', type=str,
                       help='测试目录路径')
    
    args = parser.parse_args()
    
    # 创建测试运行器
    runner = TestSuiteRunner(args.test_dir)
    
    try:
        # 运行测试
        success = runner.run_all_tests(
            skip_cpp=args.skip_cpp,
            skip_performance=args.skip_performance
        )
        
        # 返回适当的退出码
        exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\n⚠️  测试被用户中断")
        exit(130)
    except Exception as e:
        print(f"\n❌ 测试执行出错: {e}")
        exit(1)

if __name__ == '__main__':
    main()