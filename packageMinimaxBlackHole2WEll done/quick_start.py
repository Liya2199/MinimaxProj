#!/usr/bin/env python3
"""
黑洞模拟系统 - 快速启动脚本
Black Hole Simulation System - Quick Start Script

作者: MiniMax AI
版本: 2.0.0
日期: 2025-10-30
许可证: MIT License

这是一个快速启动脚本，可以自动检测环境并启动适当的模式。
"""

import os
import sys
import subprocess
from pathlib import Path


def check_environment():
    """检查运行环境"""
    issues = []
    
    # 检查Python版本
    if sys.version_info < (3, 7):
        issues.append("需要Python 3.7或更高版本")
    
    # 检查必需的包
    try:
        import numpy
        import matplotlib
        import tkinter
    except ImportError as e:
        issues.append(f"缺少必需的包: {e}")
    
    return issues


def install_requirements():
    """安装依赖包"""
    print("📦 正在安装依赖包...")
    
    requirements = [
        "numpy>=1.19.0",
        "matplotlib>=3.3.0",
        "scipy>=1.6.0"
    ]
    
    for package in requirements:
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package
            ])
            print(f"✅ {package} 安装成功")
        except subprocess.CalledProcessError:
            print(f"❌ {package} 安装失败")


def main():
    """主函数"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║              🕳️  黑洞模拟系统 - 快速启动               ║
║              Black Hole Simulation System - Quick Start      ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    # 检查环境
    print("🔍 检查系统环境...")
    issues = check_environment()
    
    if issues:
        print("⚠️  发现以下问题:")
        for issue in issues:
            print(f"   - {issue}")
        
        response = input("\n是否尝试自动安装缺失的依赖? (y/n): ").lower()
        if response == 'y':
            install_requirements()
        else:
            print("请手动安装依赖包后重新运行。")
            sys.exit(1)
    
    print("✅ 环境检查通过")
    
    # 启动模式选择
    print("\n请选择启动模式:")
    print("1. 图形界面 (推荐)")
    print("2. 命令行模式")
    print("3. 演示模式")
    print("4. 系统检查")
    
    try:
        choice = input("\n请输入选择 (1-4): ").strip()
        
        if choice == '1':
            print("🖥️  启动图形界面...")
            os.system(f'"{sys.executable}" blackhole_system_launcher.py --mode gui')
        elif choice == '2':
            mass = input("请输入黑洞质量 (太阳质量，默认 1.0): ").strip() or "1.0"
            print("💻 启动命令行模式...")
            os.system(f'"{sys.executable}" blackhole_system_launcher.py --mode cli --mass {mass}')
        elif choice == '3':
            print("🎭 启动演示模式...")
            os.system(f'"{sys.executable}" blackhole_system_launcher.py --demo')
        elif choice == '4':
            print("🔍 启动系统检查...")
            os.system(f'"{sys.executable}" blackhole_system_launcher.py --check-env')
        else:
            print("❌ 无效选择")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n\n👋 用户取消操作")
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()