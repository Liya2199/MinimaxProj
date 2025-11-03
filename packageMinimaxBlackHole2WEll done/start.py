#!/usr/bin/env python3
"""
黑洞光线追踪系统启动脚本
Black Hole Ray Tracing System Startup Script

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def main():
    """主启动函数"""
    try:
        from main_launcher import main as launcher_main
        
        print("启动黑洞光线追踪系统...")
        print("-" * 40)
        
        # 运行主启动器
        launcher_main()
        
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保所有模块都正确安装。")
        print("运行 'python install.py' 进行完整安装。")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n用户中断程序执行")
        sys.exit(0)
    except Exception as e:
        print(f"程序执行失败: {e}")
        print("请检查错误日志或联系技术支持。")
        sys.exit(1)


if __name__ == "__main__":
    main()