#!/usr/bin/env python3
"""
黑洞光线轨迹动画系统启动器
提供多种启动模式的选择菜单
"""

import sys
import os
import subprocess

def check_dependencies():
    """检查依赖包"""
    print("检查依赖包...")
    
    required_packages = ['numpy', 'matplotlib', 'scipy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n缺少依赖包: {', '.join(missing_packages)}")
        print("请运行以下命令安装:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    print("✓ 所有依赖包检查通过")
    return True

def main_menu():
    """主菜单"""
    print("\n" + "="*60)
    print("    黑洞光线轨迹动画系统启动器")
    print("="*60)
    
    options = [
        ("1", "图形界面 (GUI)", "启动GUI界面"),
        ("2", "命令行模式", "使用命令行创建动画"),
        ("3", "运行示例", "运行各种示例程序"),
        ("4", "系统测试", "运行系统测试"),
        ("5", "查看文档", "显示系统文档"),
        ("6", "安装依赖", "安装所需的Python包"),
        ("0", "退出", "退出程序")
    ]
    
    print("\n请选择启动模式:")
    for key, title, desc in options:
        print(f"  {key}. {title:<15} - {desc}")
    
    return options

def run_gui():
    """运行GUI"""
    print("\n启动图形界面...")
    try:
        subprocess.run([sys.executable, "gui_controller.py"])
    except Exception as e:
        print(f"启动GUI失败: {e}")

def run_command_line():
    """运行命令行模式"""
    print("\n命令行模式启动...")
    print("使用以下参数:")
    print("  --rays 20     : 光线数量")
    print("  --fps 25      : 动画帧率")  
    print("  --duration 8  : 动画时长")
    print("  --show        : 显示动画")
    print("  --export-all  : 导出所有格式")
    print("\n示例命令:")
    print("  python main_animation.py --rays 30 --fps 25 --show")
    print("  python main_animation.py --rays 20 --export-all --output demo")
    
    choice = input("\n是否现在运行示例命令? (y/n): ").lower()
    if choice == 'y':
        rays = input("光线数量 (默认20): ").strip()
        rays = rays if rays else "20"
        
        cmd = [sys.executable, "main_animation.py", "--rays", rays]
        
        show = input("是否显示动画? (y/n): ").lower()
        if show == 'y':
            cmd.append("--show")
        
        export_all = input("是否导出所有格式? (y/n): ").lower()
        if export_all == 'y':
            cmd.extend(["--export-all", "--output", "ray_demo"])
        
        print(f"\n运行命令: {' '.join(cmd)}")
        try:
            subprocess.run(cmd)
        except Exception as e:
            print(f"运行失败: {e}")

def run_examples():
    """运行示例"""
    print("\n运行示例程序...")
    try:
        subprocess.run([sys.executable, "examples.py"])
    except Exception as e:
        print(f"运行示例失败: {e}")

def run_tests():
    """运行测试"""
    print("\n运行系统测试...")
    try:
        subprocess.run([sys.executable, "test_system.py"])
    except Exception as e:
        print(f"运行测试失败: {e}")

def show_documentation():
    """显示文档"""
    doc_content = """
=== 系统文档 ===

主要文件说明:
1. config.py          - 系统配置文件
2. ray_tracer.py      - 光线追踪引擎
3. animation_renderer.py - 动画渲染器
4. export_utils.py    - 导出功能
5. main_animation.py  - 主程序
6. gui_controller.py  - 图形界面

快速使用:
1. GUI模式: python gui_controller.py
2. 命令行: python main_animation.py --rays 30 --show
3. 示例程序: python examples.py

物理原理:
- 基于史瓦西黑洞度规
- 使用测地线方程计算轨迹
- 支持四种光线类型: 弱偏转、强偏转、捕获、逃逸

导出格式:
- GIF: 通用动画格式
- MP4/AVI: 视频格式
- PNG: 静态图像
- JSON: 原始数据
- MD: 分析报告

更多详细信息请查看 README.md 文件
"""
    print(doc_content)

def install_dependencies():
    """安装依赖"""
    print("\n安装依赖包...")
    
    commands = [
        "pip install numpy",
        "pip install matplotlib", 
        "pip install scipy",
        "pip install Pillow"
    ]
    
    for cmd in commands:
        print(f"运行: {cmd}")
        try:
            subprocess.run(cmd.split(), check=True)
            print("  ✓ 成功")
        except subprocess.CalledProcessError:
            print("  ✗ 失败")
    
    print("\n可选依赖 (用于视频导出):")
    print("pip install ffmpeg-python imageio-ffmpeg")

def main():
    """主函数"""
    print("欢迎使用黑洞光线轨迹动画系统!")
    
    # 检查当前目录
    if not os.path.exists("config.py"):
        print("错误: 请在python目录下运行此脚本")
        sys.exit(1)
    
    # 检查依赖
    if not check_dependencies():
        install = input("\n是否现在安装依赖包? (y/n): ").lower()
        if install == 'y':
            install_dependencies()
        else:
            return
    
    # 主循环
    while True:
        options = main_menu()
        choice = input("\n请输入选项 (0-6): ").strip()
        
        if choice == '0':
            print("\n感谢使用黑洞光线轨迹动画系统!")
            break
        elif choice == '1':
            run_gui()
        elif choice == '2':
            run_command_line()
        elif choice == '3':
            run_examples()
        elif choice == '4':
            run_tests()
        elif choice == '5':
            show_documentation()
        elif choice == '6':
            install_dependencies()
        else:
            print("无效选项，请重新选择")
        
        input("\n按回车键继续...")

if __name__ == "__main__":
    main()