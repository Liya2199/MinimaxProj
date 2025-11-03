#!/bin/bash

# C++光线轨迹跟踪引擎构建脚本

echo "=== C++光线轨迹跟踪引擎构建脚本 ==="
echo "基于docs/video_analysis.md中的参数设计"
echo

# 检查CMake是否安装
if ! command -v cmake &> /dev/null; then
    echo "错误: 未找到CMake，请先安装CMake"
    exit 1
fi

# 检查C++编译器
if ! command -v g++ &> /dev/null && ! command -v clang++ &> /dev/null; then
    echo "错误: 未找到C++编译器，请安装g++或clang++"
    exit 1
fi

# 检查Eigen3
echo "检查依赖项..."
if [ ! -d "/usr/include/eigen3" ] && [ ! -d "/opt/homebrew/include/eigen3" ]; then
    echo "警告: 未找到Eigen3，请确保已安装Eigen3库"
    echo "Ubuntu/Debian: sudo apt-get install libeigen3-dev"
    echo "macOS: brew install eigen"
    echo "Windows: 使用vcpkg install eigen3"
fi

# 创建构建目录
echo "创建构建目录..."
mkdir -p build

# 进入构建目录
cd build

# 配置CMake
echo "配置CMake..."
cmake .. -DCMAKE_BUILD_TYPE=Release

# 检查CMake配置是否成功
if [ $? -ne 0 ]; then
    echo "错误: CMake配置失败"
    exit 1
fi

# 编译项目
echo "编译项目..."
make -j$(nproc)

# 检查编译是否成功
if [ $? -ne 0 ]; then
    echo "错误: 编译失败"
    exit 1
fi

echo
echo "=== 构建成功! ==="
echo "可执行文件位置: $(pwd)/ray_tracker_example"
echo
echo "运行示例程序:"
echo "  cd build && ./ray_tracker_example"
echo
echo "输出文件将保存在 build/output/ 目录中"