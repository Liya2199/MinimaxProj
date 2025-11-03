#!/bin/bash

# C++光线轨迹跟踪引擎运行脚本

echo "=== C++光线轨迹跟踪引擎演示程序 ==="
echo "基于docs/video_analysis.md中的参数设计"
echo

# 检查构建目录是否存在
if [ ! -d "build" ]; then
    echo "错误: 构建目录不存在，请先运行 ./build.sh"
    exit 1
fi

# 检查可执行文件是否存在
if [ ! -f "build/ray_tracker_example" ]; then
    echo "错误: 可执行文件不存在，请先运行 ./build.sh"
    exit 1
fi

# 创建输出目录
echo "创建输出目录..."
mkdir -p build/output

# 运行示例程序
echo "运行光线轨迹跟踪演示..."
echo "======================================"
cd build

# 运行程序并捕获输出
./ray_tracker_example

# 检查程序是否正常运行
if [ $? -eq 0 ]; then
    echo
    echo "=== 程序运行完成! ==="
    echo
    echo "输出文件位置:"
    echo "  VTK文件 (ParaView/VisIt): build/output/*.vtk"
    echo "  CSV文件 (数据分析): build/output/*.csv"
    echo "  JSON文件 (统计信息): build/output/*.json"
    echo
    echo "生成的文件:"
    ls -la output/
    echo
    echo "查看结果:"
    echo "  ParaView: paraview build/output/single_ray.vtk"
    echo "  或使用其他VTK查看器"
    echo
    echo "数据分析:"
    echo "  Python脚本: python3 -c \"import pandas as pd; df=pd.read_csv('output/single_ray.csv'); print(df.head())\""
else
    echo
    echo "错误: 程序运行失败"
    exit 1
fi