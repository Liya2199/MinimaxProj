#!/usr/bin/env python3
"""
系统测试脚本
System Test Script

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import sys
import os
import json
import tempfile
import traceback
from pathlib import Path


def test_module_imports():
    """测试模块导入"""
    print("测试模块导入...")
    
    modules = [
        'config_manager',
        'logger',
        'ui_components',
        'license'
    ]
    
    failed_imports = []
    
    for module in modules:
        try:
            __import__(module)
            print(f"✓ {module} 导入成功")
        except ImportError as e:
            print(f"✗ {module} 导入失败: {e}")
            failed_imports.append(module)
    
    return len(failed_imports) == 0


def test_config_manager():
    """测试配置管理器"""
    print("\n测试配置管理器...")
    
    try:
        from config_manager import ConfigManager
        
        # 创建配置管理器
        config = ConfigManager()
        
        # 测试基本功能
        config.set('test.param', 42)
        assert config.get('test.param') == 42
        
        # 测试嵌套配置
        config.set('physics.mass', 2.5)
        assert config.get('physics.mass') == 2.5
        
        # 测试配置验证
        assert config.validate() == True
        
        print("✓ 配置管理器测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 配置管理器测试失败: {e}")
        return False


def test_logger():
    """测试日志系统"""
    print("\n测试日志系统...")
    
    try:
        from logger import setup_logger, setup_error_reporting
        
        # 创建临时日志文件
        with tempfile.NamedTemporaryFile(mode='w', suffix='.log', delete=False) as f:
            log_file = f.name
        
        # 设置日志记录器
        logger = setup_logger(
            name="TestLogger",
            log_level="DEBUG",
            log_file=log_file,
            console_output=False
        )
        
        # 测试日志记录
        logger.debug("调试信息")
        logger.info("信息")
        logger.warning("警告")
        logger.error("错误")
        
        # 测试错误报告
        error_reporter = setup_error_reporting()
        try:
            raise ValueError("测试错误")
        except Exception as e:
            error_id = error_reporter.report_error(e, {"test": True})
            assert error_id.startswith("ERROR_")
        
        # 清理临时文件
        os.unlink(log_file)
        
        print("✓ 日志系统测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 日志系统测试失败: {e}")
        print(traceback.format_exc())
        return False


def test_license_system():
    """测试许可证系统"""
    print("\n测试许可证系统...")
    
    try:
        from license import (
            get_copyright_info, 
            get_license_info,
            print_copyright,
            check_license_compliance
        )
        
        # 测试版权信息
        copyright_info = get_copyright_info()
        assert 'author' in copyright_info
        assert 'version' in copyright_info
        
        # 测试许可证信息
        license_info = get_license_info()
        assert 'main_license' in license_info
        assert license_info['main_license'] == 'MIT License'
        
        # 测试合规性检查
        compliance = check_license_compliance()
        assert 'compliant' in compliance
        
        print("✓ 许可证系统测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 许可证系统测试失败: {e}")
        return False


def test_ui_components():
    """测试UI组件（仅检查类是否存在）"""
    print("\n测试UI组件...")
    
    try:
        from ui_components import MainWindow, launch_gui
        
        # 检查类是否存在
        assert hasattr(MainWindow, '__init__')
        assert hasattr(launch_gui, '__call__')
        
        print("✓ UI组件检查通过")
        return True
        
    except Exception as e:
        print(f"✗ UI组件检查失败: {e}")
        return False


def test_argument_parsing():
    """测试命令行参数解析"""
    print("\n测试命令行参数解析...")
    
    try:
        from main_launcher import BlackHoleLauncher
        
        # 创建启动器实例（但不运行）
        launcher = BlackHoleLauncher()
        
        # 测试参数解析（模拟命令行参数）
        import sys
        original_argv = sys.argv[:]
        sys.argv = ['main_launcher.py', '--mode', 'cli', '--mass', '2.0']
        
        try:
            args = launcher.parse_arguments()
            assert args.mode == 'cli'
            assert args.mass == 2.0
        finally:
            sys.argv = original_argv
        
        print("✓ 命令行参数解析测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 命令行参数解析测试失败: {e}")
        return False


def test_file_operations():
    """测试文件操作"""
    print("\n测试文件操作...")
    
    try:
        # 测试创建必要的目录
        directories = ['logs', 'output', 'cache', 'config']
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
        
        # 测试配置文件创建
        config_content = {
            'test': 'value',
            'number': 42
        }
        
        with open('config/test_config.json', 'w', encoding='utf-8') as f:
            json.dump(config_content, f, indent=2)
        
        # 验证文件创建
        assert Path('config/test_config.json').exists()
        
        # 读取配置文件
        with open('config/test_config.json', 'r', encoding='utf-8') as f:
            loaded_config = json.load(f)
        
        assert loaded_config['test'] == 'value'
        assert loaded_config['number'] == 42
        
        # 清理测试文件
        os.unlink('config/test_config.json')
        
        print("✓ 文件操作测试通过")
        return True
        
    except Exception as e:
        print(f"✗ 文件操作测试失败: {e}")
        return False


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("黑洞光线追踪系统测试")
    print("=" * 60)
    
    tests = [
        test_module_imports,
        test_config_manager,
        test_logger,
        test_license_system,
        test_ui_components,
        test_argument_parsing,
        test_file_operations
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ 测试 {test.__name__} 执行失败: {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print("测试结果摘要")
    print("=" * 60)
    print(f"通过: {passed}")
    print(f"失败: {failed}")
    print(f"总计: {len(tests)}")
    
    if failed == 0:
        print("\n✓ 所有测试通过！系统准备就绪。")
        return True
    else:
        print(f"\n✗ 有 {failed} 个测试失败，请检查错误信息。")
        return False


def test_performance():
    """性能测试"""
    print("\n运行性能测试...")
    
    try:
        import time
        import numpy as np
        
        # 测试数值计算性能
        start_time = time.time()
        
        # 模拟一些科学计算
        x = np.linspace(0, 10, 10000)
        y = np.sin(x) * np.exp(-x/10)
        result = np.trapz(y, x)
        
        end_time = time.time()
        
        print(f"数值计算性能测试: {(end_time - start_time)*1000:.2f} ms")
        
        # 简单性能要求
        if end_time - start_time < 1.0:  # 1秒内完成
            print("✓ 性能测试通过")
            return True
        else:
            print("✗ 性能测试失败：计算时间过长")
            return False
            
    except Exception as e:
        print(f"✗ 性能测试失败: {e}")
        return False


if __name__ == "__main__":
    print("黑洞光线追踪系统 - 系统测试")
    print("正在验证系统组件...")
    
    # 运行所有测试
    success = run_all_tests()
    
    # 运行性能测试
    print("\n" + "=" * 60)
    performance_ok = test_performance()
    
    # 总结
    print("\n" + "=" * 60)
    if success and performance_ok:
        print("🎉 系统测试完成！所有组件正常工作。")
        print("\n使用方法:")
        print("  图形界面: python start.py")
        print("  命令行: python main_launcher.py --mode cli")
        print("  查看帮助: python main_launcher.py --help")
        sys.exit(0)
    else:
        print("❌ 系统测试发现问题，请检查上述错误信息。")
        sys.exit(1)