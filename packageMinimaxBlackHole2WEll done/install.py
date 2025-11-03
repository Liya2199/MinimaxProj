#!/usr/bin/env python3
"""
系统安装脚本
System Installation Script

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import os
import sys
import subprocess
import platform
from pathlib import Path


def check_python_version():
    """检查Python版本"""
    print("检查Python版本...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"错误: 需要Python 3.7或更高版本，当前版本: {version.major}.{version.minor}")
        return False
    
    print(f"✓ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True


def install_dependencies():
    """安装依赖包"""
    print("安装依赖包...")
    
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if not requirements_file.exists():
        print(f"错误: 找不到 {requirements_file}")
        return False
    
    try:
        # 升级pip
        print("升级pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # 安装依赖
        print("安装项目依赖...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(requirements_file)])
        
        print("✓ 依赖包安装完成")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"错误: 依赖包安装失败: {e}")
        return False


def create_directories():
    """创建必要的目录"""
    print("创建目录结构...")
    
    directories = [
        "logs",
        "output", 
        "cache",
        "config",
        "data",
        "tests",
        "examples",
        "docs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ 创建目录: {directory}")
    
    return True


def setup_configuration():
    """设置配置文件"""
    print("设置配置文件...")
    
    try:
        from config_manager import create_config_template
        
        # 创建配置模板
        create_config_template("config/default_config.json")
        
        # 复制示例配置
        example_config = {
            "physics": {
                "mass": 1.0,
                "spin": 0.0,
                "distance": 1.0
            },
            "simulation": {
                "photons": 1000,
                "max_steps": 10000,
                "step_size": 0.01
            },
            "output": {
                "format": "json",
                "save_trajectories": True
            }
        }
        
        import json
        with open("config/example_config.json", 'w', encoding='utf-8') as f:
            json.dump(example_config, f, indent=2, ensure_ascii=False)
        
        print("✓ 配置文件设置完成")
        return True
        
    except ImportError:
        print("警告: 无法导入config_manager模块")
        return False
    except Exception as e:
        print(f"错误: 配置文件设置失败: {e}")
        return False


def generate_license_files():
    """生成许可证文件"""
    print("生成许可证文件...")
    
    try:
        from license import (
            generate_license_file,
            generate_third_party_licenses_file,
            generate_copyright_notice
        )
        
        generate_license_file()
        generate_third_party_licenses_file()
        generate_copyright_notice()
        
        print("✓ 许可证文件生成完成")
        return True
        
    except ImportError:
        print("警告: 无法导入license模块")
        return False
    except Exception as e:
        print(f"错误: 许可证文件生成失败: {e}")
        return False


def test_installation():
    """测试安装"""
    print("测试安装...")
    
    try:
        # 测试核心模块导入
        import numpy as np
        import matplotlib.pyplot as plt
        import scipy
        
        print("✓ 核心库导入成功")
        
        # 测试项目模块
        test_imports = [
            'config_manager',
            'logger', 
            'ui_components',
            'license'
        ]
        
        for module in test_imports:
            try:
                __import__(module)
                print(f"✓ {module} 导入成功")
            except ImportError as e:
                print(f"✗ {module} 导入失败: {e}")
                return False
        
        print("✓ 安装测试通过")
        return True
        
    except Exception as e:
        print(f"错误: 安装测试失败: {e}")
        return False


def create_startup_script():
    """创建启动脚本"""
    print("创建启动脚本...")
    
    script_content = f'''#!/usr/bin/env python3
"""
黑洞光线追踪系统启动脚本
Black Hole Ray Tracing System Startup Script

自动生成的启动脚本
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 导入主启动器
try:
    from main_launcher import main
    
    if __name__ == "__main__":
        print("启动黑洞光线追踪系统...")
        main()
        
except ImportError as e:
    print(f"导入错误: {{e}}")
    print("请确保所有模块都正确安装。")
    sys.exit(1)
except KeyboardInterrupt:
    print("\\n用户中断程序执行")
    sys.exit(0)
except Exception as e:
    print(f"程序执行失败: {{e}}")
    sys.exit(1)
'''
    
    if platform.system() == "Windows":
        script_path = "start.bat"
        script_content = f'''@echo off
python "{Path(__file__).parent / "start.py"}"
pause
'''
    else:
        script_path = "start.sh"
        script_content = f'''#!/bin/bash
python3 "{Path(__file__).parent / "start.py"}"
'''
    
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(script_content)
    
    # 设置执行权限（Unix系统）
    if platform.system() != "Windows":
        os.chmod(script_path, 0o755)
    
    print(f"✓ 启动脚本创建完成: {script_path}")
    return True


def print_usage_instructions():
    """打印使用说明"""
    print("\n" + "="*60)
    print("安装完成！")
    print("="*60)
    
    print("\n使用方法:")
    
    if platform.system() == "Windows":
        print("1. 双击 start.bat 运行系统")
        print("2. 或者在命令行中运行: python main_launcher.py")
    else:
        print("1. 运行: ./start.sh")
        print("2. 或者在命令行中运行: python3 main_launcher.py")
    
    print("\n命令行选项:")
    print("  --mode gui    启动图形界面（默认）")
    print("  --mode cli    启动命令行界面") 
    print("  --mode batch  批量处理模式")
    print("  --help        显示完整帮助")
    
    print("\n配置文件:")
    print("  config/default_config.json  默认配置")
    print("  config/example_config.json  示例配置")
    
    print("\n输出目录:")
    print("  logs/     系统日志")
    print("  output/   模拟结果")
    print("  cache/    缓存文件")
    
    print("\n许可证信息:")
    print("  本软件采用 MIT 许可证")
    print("  详细请参阅 LICENSE 文件")
    
    print("\n" + "="*60)


def main():
    """主安装函数"""
    print("黑洞光线追踪系统安装程序")
    print("="*40)
    
    # 检查Python版本
    if not check_python_version():
        sys.exit(1)
    
    # 安装依赖
    if not install_dependencies():
        print("依赖安装失败，请手动安装")
        sys.exit(1)
    
    # 创建目录结构
    if not create_directories():
        print("目录创建失败")
        sys.exit(1)
    
    # 设置配置文件
    setup_configuration()
    
    # 生成许可证文件
    generate_license_files()
    
    # 创建启动脚本
    create_startup_script()
    
    # 测试安装
    if test_installation():
        print_usage_instructions()
    else:
        print("警告: 安装测试失败，但基本安装已完成")
    
    print("安装程序完成！")


if __name__ == "__main__":
    main()