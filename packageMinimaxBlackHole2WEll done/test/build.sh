#!/bin/bash
# 黑洞模拟系统测试套件快速构建脚本

set -e

echo "🚀 黑洞模拟系统测试套件构建脚本"
echo "=================================="

# 检查Python环境
echo "检查Python环境..."
python_version=$(python3 --version 2>&1 | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "Python版本: $python_version"

if [ "$python_version" < "3.6" ]; then
    echo "❌ 需要Python 3.6或更高版本"
    exit 1
fi

# 安装Python依赖
echo "安装Python依赖..."
pip3 install numpy matplotlib psutil memory-profiler --quiet

# 编译C++代码（如果CMake可用）
if command -v cmake >/dev/null 2>&1; then
    echo "🔨 编译C++测试代码..."
    
    cd cpp_tests
    
    if [ ! -d "build" ]; then
        mkdir build
    fi
    
    cd build
    
    # 检查并安装Catch2测试框架
    if ! pkg-config --exists catch2; then
        echo "安装Catch2测试框架..."
        # 尝试从系统包管理器安装
        if command -v apt-get >/dev/null 2>&1; then
            sudo apt-get update && sudo apt-get install -y catch2
        elif command -v brew >/dev/null 2>&1; then
            brew install catch2
        fi
    fi
    
    # CMake配置
    echo "配置CMake..."
    cmake ..
    
    # 编译
    echo "编译测试代码..."
    make -j$(nproc)
    
    cd ../..
    
    echo "✅ C++代码编译完成"
else
    echo "⚠️  CMake未找到，跳过C++测试编译"
    echo "   请手动安装CMake以启用C++测试: sudo apt-get install cmake"
fi

# 设置执行权限
echo "设置脚本执行权限..."
chmod +x run_all_tests.py
chmod +x ../code/python/*.py 2>/dev/null || true

# 创建测试输出目录
echo "创建测试输出目录..."
mkdir -p test_output
mkdir -p performance_test_results
mkdir -p test_artifacts

# 验证测试环境
echo "验证测试环境..."
python3 -c "
import sys
import importlib.util

required_modules = ['numpy', 'matplotlib']
missing_modules = []

for module in required_modules:
    if importlib.util.find_spec(module) is None:
        missing_modules.append(module)

if missing_modules:
    print(f'❌ 缺少必要模块: {missing_modules}')
    sys.exit(1)
else:
    print('✅ 所有必要模块可用')
"

echo ""
echo "🎉 测试套件构建完成!"
echo ""
echo "运行测试:"
echo "  完整测试:        python3 test/run_all_tests.py"
echo "  仅Python测试:    python3 test/run_all_tests.py --skip-cpp"
echo "  跳过性能测试:    python3 test/run_all_tests.py --skip-performance"
echo ""
echo "测试文件结构:"
echo "  test/validation_tests/       - 物理计算准确性验证"
echo "  test/python_tests/           - Python可视化和集成测试"
echo "  test/cpp_tests/              - C++核心引擎测试"
echo "  test/integration_tests/      - 系统集成测试"
echo "  test/performance_tests/      - 性能基准测试和内存泄漏检测"
echo ""