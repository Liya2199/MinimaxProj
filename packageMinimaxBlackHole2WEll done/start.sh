#!/bin/bash

# 黑洞光线追踪系统启动脚本
# Black Hole Ray Tracing System Startup Script

echo "========================================"
echo "   黑洞光线追踪系统 (Black Hole Ray Tracing System)"
echo "========================================"
echo

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "错误: 未找到Python，请先安装Python 3.7或更高版本"
        echo "Ubuntu/Debian: sudo apt install python3 python3-pip"
        echo "CentOS/RHEL: sudo yum install python3 python3-pip"
        echo "macOS: brew install python3"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# 检查是否需要安装依赖
if [ ! -f "requirements.txt" ]; then
    echo "错误: 未找到requirements.txt文件"
    exit 1
fi

echo "检查依赖包..."
if ! $PYTHON_CMD -c "import numpy, matplotlib, scipy, tkinter" &> /dev/null; then
    echo "正在安装依赖包..."
    $PYTHON_CMD install.py
    if [ $? -ne 0 ]; then
        echo "安装失败，请手动运行: pip3 install -r requirements.txt"
        exit 1
    fi
fi

echo "启动黑洞光线追踪系统..."
echo

# 启动主程序
$PYTHON_CMD main_launcher.py "$@"

if [ $? -ne 0 ]; then
    echo
    echo "程序执行出错，请检查错误信息"
    read -p "按Enter键继续..."
fi