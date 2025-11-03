#!/bin/bash

# 光线弯曲效果示例程序编译和运行脚本
# Light Bending Examples Build and Run Script

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                    光线弯曲效果示例程序                        ║"
echo "║                  Light Bending Examples                       ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# 检查编译工具
echo "🔍 检查编译环境..."

if ! command -v g++ &> /dev/null; then
    echo "❌ 未找到 g++ 编译器"
    echo "请安装 GCC 编译器: sudo apt-get install g++ (Ubuntu/Debian)"
    exit 1
fi

echo "✓ GCC 编译器版本: $(g++ --version | head -n1)"

# 检查必要文件
echo ""
echo "📁 检查示例文件..."

required_files=(
    "main.cpp"
    "basic_examples.cpp" 
    "advanced_examples.cpp"
    "scientific_examples.cpp"
    "educational_examples.cpp"
    "interactive_examples.cpp"
)

for file in "${required_files[@]}"; do
    if [ -f "$file" ]; then
        echo "✓ $file"
    else
        echo "❌ 缺少文件: $file"
        exit 1
    fi
done

# 创建输出目录
echo ""
echo "📂 创建输出目录..."
mkdir -p output/{basic,advanced,scientific,educational,interactive,frames}

# 编译选项
echo ""
echo "🔨 编译程序..."
COMPILER_FLAGS="-std=c++17 -O2 -Wall -Wextra"
INCLUDE_FLAGS="-I../ray_tracker/include"
LIBRARY_FLAGS=""

# 检查ray_tracker头文件是否存在
if [ -d "../ray_tracker/include" ]; then
    echo "✓ 找到光线追踪库头文件"
else
    echo "⚠️ 未找到光线追踪库，使用模拟函数编译"
fi

# 编译命令
COMPILE_CMD="g++ $COMPILER_FLAGS $INCLUDE_FLAGS $LIBRARY_FLAGS *.cpp -o light_bending_examples"

echo "执行: $COMPILE_CMD"

if eval $COMPILE_CMD; then
    echo "✓ 编译成功！"
else
    echo "❌ 编译失败，请检查错误信息"
    exit 1
fi

# 检查可执行文件
if [ -f "./light_bending_examples" ]; then
    echo "✓ 可执行文件已生成"
else
    echo "❌ 可执行文件生成失败"
    exit 1
fi

echo ""
echo "🎉 编译完成！"
echo ""
echo "运行选项:"
echo "1. 交互式运行: ./light_bending_examples"
echo "2. 查看帮助: ./light_bending_examples --help"
echo "3. 运行特定示例: 选择对应的数字"
echo ""

# 询问是否立即运行
read -p "是否立即运行程序? (y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 启动程序..."
    echo ""
    ./light_bending_examples
fi

echo ""
echo "📋 使用说明:"
echo "• 输出文件保存在 output/ 目录"
echo "• CSV文件可用Excel或数据分析软件打开"
echo "• VTK文件可用ParaView进行3D可视化"
echo "• 详细说明请查看 README.md"
echo ""
echo "🎯 推荐工作流程:"
echo "1. 从基础示例开始学习概念"
echo "2. 查看输出数据理解物理现象"
echo "3. 尝试修改参数观察变化"
echo "4. 使用可视化软件查看结果"
echo ""
echo "✨ 祝您使用愉快！"