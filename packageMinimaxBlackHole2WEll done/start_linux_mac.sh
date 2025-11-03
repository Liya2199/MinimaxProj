#!/bin/bash
# 黑洞模拟系统 - Linux/macOS启动脚本
# Black Hole Simulation System - Linux/macOS Launcher

# 设置脚本目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 显示欢迎横幅
show_banner() {
    echo -e "${BLUE}"
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              🕳️  黑洞模拟系统 - Linux/macOS启动器           ║"
    echo "║              Black Hole Simulation System - Launcher        ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

# 检查Python环境
check_python() {
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
    else
        echo -e "${RED}❌ 未检测到Python，请安装Python 3.7或更高版本${NC}"
        echo "安装命令: sudo apt install python3 python3-pip  # Ubuntu/Debian"
        echo "或者: brew install python3  # macOS"
        exit 1
    fi
    
    # 检查Python版本
    python_version=$($PYTHON_CMD -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
    if $PYTHON_CMD -c "import sys; exit(0 if sys.version_info >= (3, 7) else 1)"; then
        echo -e "${GREEN}✅ Python $python_version 检测通过${NC}"
    else
        echo -e "${RED}❌ 需要Python 3.7+，当前版本: $python_version${NC}"
        exit 1
    fi
}

# 检查依赖包
check_dependencies() {
    echo -e "${YELLOW}🔍 检查依赖包...${NC}"
    
    if $PYTHON_CMD -c "import numpy, matplotlib, tkinter" &> /dev/null; then
        echo -e "${GREEN}✅ 依赖包检查通过${NC}"
    else
        echo -e "${YELLOW}⚠️  缺少必要的依赖包，正在安装...${NC}"
        
        # 尝试安装依赖
        if $PYTHON_CMD -m pip install numpy matplotlib scipy &> /dev/null; then
            echo -e "${GREEN}✅ 依赖包安装完成${NC}"
        else
            echo -e "${RED}❌ 依赖包安装失败${NC}"
            echo "请手动运行: $PYTHON_CMD -m pip install numpy matplotlib scipy"
            exit 1
        fi
    fi
}

# 显示菜单
show_menu() {
    echo
    echo "请选择启动模式:"
    echo "1. 图形界面 (推荐)"
    echo "2. 命令行模式"
    echo "3. 演示模式"
    echo "4. 系统环境检查"
    echo "5. 快速启动向导"
    echo "6. 运行基准测试"
    echo "7. 显示许可证信息"
    echo "8. 退出"
    echo
}

# 图形界面模式
gui_mode() {
    echo -e "${BLUE}🖥️  启动图形界面...${NC}"
    $PYTHON_CMD blackhole_system_launcher.py --mode gui
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 图形界面启动失败${NC}"
        read -p "按 Enter 键继续..."
    fi
}

# 命令行模式
cli_mode() {
    echo -e "${BLUE}💻 启动命令行模式${NC}"
    read -p "请输入黑洞质量 (太阳质量，默认 1.0): " mass
    mass=${mass:-1.0}
    
    echo "正在启动黑洞模拟..."
    $PYTHON_CMD blackhole_system_launcher.py --mode cli --mass "$mass"
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 命令行模式启动失败${NC}"
        read -p "按 Enter 键继续..."
    fi
}

# 演示模式
demo_mode() {
    echo -e "${BLUE}🎭 启动演示模式...${NC}"
    $PYTHON_CMD blackhole_system_launcher.py --demo
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 演示模式启动失败${NC}"
        read -p "按 Enter 键继续..."
    fi
}

# 系统检查
check_env() {
    echo -e "${BLUE}🔍 启动系统环境检查...${NC}"
    $PYTHON_CMD blackhole_system_launcher.py --check-env
    read -p "按 Enter 键继续..."
}

# 快速启动
quick_start() {
    echo -e "${BLUE}🚀 启动快速启动向导...${NC}"
    if [ -f "quick_start.py" ]; then
        $PYTHON_CMD quick_start.py
    else
        echo -e "${RED}❌ 未找到 quick_start.py 文件${NC}"
        read -p "按 Enter 键继续..."
    fi
}

# 基准测试
benchmark_mode() {
    echo -e "${BLUE}⚡ 运行性能基准测试...${NC}"
    $PYTHON_CMD blackhole_system_launcher.py --benchmark
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 基准测试启动失败${NC}"
        read -p "按 Enter 键继续..."
    fi
}

# 显示许可证
show_license() {
    echo -e "${BLUE}📄 显示许可证信息...${NC}"
    $PYTHON_CMD blackhole_system_launcher.py --license
    read -p "按 Enter 键继续..."
}

# 主函数
main() {
    show_banner
    check_python
    check_dependencies
    
    while true; do
        show_menu
        read -p "请输入选择 (1-8): " choice
        
        case $choice in
            1) gui_mode ;;
            2) cli_mode ;;
            3) demo_mode ;;
            4) check_env ;;
            5) quick_start ;;
            6) benchmark_mode ;;
            7) show_license ;;
            8) 
                echo
                echo -e "${GREEN}👋 感谢使用黑洞模拟系统！${NC}"
                echo
                exit 0
                ;;
            *) 
                echo -e "${RED}❌ 无效选择，请重新输入${NC}"
                ;;
        esac
    done
}

# 捕获Ctrl+C信号
trap 'echo; echo -e "${YELLOW}⚠️  用户取消操作${NC}"; exit 0' INT

# 运行主函数
main "$@"