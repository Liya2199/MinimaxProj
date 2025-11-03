#!/bin/bash

# 黑洞物理引擎编译和测试脚本
# BlackHolePhysicsEngine Build and Test Script

set -e  # 出错时退出

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
BUILD_DIR="$PROJECT_ROOT/build"
INSTALL_DIR="$PROJECT_ROOT/install"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印函数
print_header() {
    echo -e "\n${BLUE}=== $1 ===${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

# 检查依赖
check_dependencies() {
    print_header "检查系统依赖"
    
    # 检查CMake
    if ! command -v cmake &> /dev/null; then
        print_error "CMake未安装，请安装CMake 3.12+"
        exit 1
    fi
    
    CMAKE_VERSION=$(cmake --version | head -n1 | cut -d' ' -f3)
    print_success "CMake版本: $CMAKE_VERSION"
    
    # 检查C++编译器
    if command -v g++ &> /dev/null; then
        CXX_COMPILER="g++"
        CXX_VERSION=$(g++ --version | head -n1 | cut -d' ' -f3)
        print_success "找到编译器: g++ $CXX_VERSION"
    elif command -v clang++ &> /dev/null; then
        CXX_COMPILER="clang++"
        CXX_VERSION=$(clang++ --version | head -n1 | cut -d' ' -f3)
        print_success "找到编译器: clang++ $CXX_VERSION"
    else
        print_error "未找到C++编译器"
        exit 1
    fi
    
    # 检查Python (可选)
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        print_success "找到Python: $PYTHON_VERSION"
        
        # 检查Python开发头文件
        if python3 -c "import Python.h" 2>/dev/null; then
            print_success "Python开发头文件已安装"
            PYTHON_AVAILABLE=true
        else
            print_warning "Python开发头文件未安装，Python绑定将被禁用"
            PYTHON_AVAILABLE=false
        fi
        
        # 检查NumPy
        if python3 -c "import numpy" 2>/dev/null; then
            NUMPY_VERSION=$(python3 -c "import numpy; print(numpy.__version__)")
            print_success "找到NumPy: $NUMPY_VERSION"
            NUMPY_AVAILABLE=true
        else
            print_warning "NumPy未安装，Python绑定将被禁用"
            NUMPY_AVAILABLE=false
        fi
    else
        print_warning "Python未找到，Python绑定将被禁用"
        PYTHON_AVAILABLE=false
        NUMPY_AVAILABLE=false
    fi
}

# 清理构建目录
clean_build() {
    print_header "清理构建目录"
    
    if [ -d "$BUILD_DIR" ]; then
        rm -rf "$BUILD_DIR"
        print_success "清理完成"
    else
        print_warning "构建目录不存在"
    fi
}

# 配置CMake
configure_cmake() {
    print_header "配置CMake"
    
    mkdir -p "$BUILD_DIR"
    cd "$BUILD_DIR"
    
    # 设置CMake参数
    CMAKE_ARGS=(
        -DCMAKE_BUILD_TYPE=Release
        -DENABLE_HIGH_PRECISION=ON
    )
    
    # 添加Python支持
    if [ "$PYTHON_AVAILABLE" = true ] && [ "$NUMPY_AVAILABLE" = true ]; then
        CMAKE_ARGS+=(
            -DPython_EXECUTABLE=$(which python3)
        )
        print_success "启用Python绑定支持"
    else
        print_warning "Python绑定支持不可用"
    fi
    
    # 运行CMake
    cmake "${CMAKE_ARGS[@]}" "$PROJECT_ROOT"
    print_success "CMake配置完成"
    
    cd "$PROJECT_ROOT"
}

# 编译项目
build_project() {
    print_header "编译项目"
    
    cd "$BUILD_DIR"
    
    # 获取CPU核心数
    if command -v nproc &> /dev/null; then
        JOBS=$(nproc)
    elif command -v sysctl &> /dev/null; then
        JOBS=$(sysctl -n hw.ncpu)
    else
        JOBS=4
    fi
    
    print_success "使用 $JOBS 个并行作业编译"
    
    # 编译
    make -j"$JOBS"
    print_success "编译完成"
    
    cd "$PROJECT_ROOT"
}

# 运行测试
run_tests() {
    print_header "运行测试"
    
    cd "$BUILD_DIR"
    
    # 运行C++单元测试
    if [ -f "./bin/schwarzschild_demo" ]; then
        print_header "运行C++单元测试"
        ./bin/schwarzschild_demo --test
        print_success "C++测试通过"
    else
        print_warning "未找到C++测试可执行文件"
    fi
    
    # 运行Python测试 (如果可用)
    if [ "$PYTHON_AVAILABLE" = true ] && [ -f "./blackhole_physics.so" ]; then
        print_header "运行Python绑定测试"
        python3 "$PROJECT_ROOT/python_examples/basic_usage.py"
        print_success "Python测试通过"
    else
        print_warning "Python测试不可用"
    fi
    
    cd "$PROJECT_ROOT"
}

# 运行基准测试
run_benchmarks() {
    print_header "运行性能基准测试"
    
    cd "$BUILD_DIR"
    
    if [ -f "./bin/schwarzschild_demo" ]; then
        print_header "C++性能基准"
        ./bin/schwarzschild_demo --benchmark
    fi
    
    if [ "$PYTHON_AVAILABLE" = true ] && [ -f "./blackhole_physics.so" ]; then
        print_header "Python性能基准"
        python3 -c "
import sys
sys.path.append('.')
import blackhole_physics
import time
import numpy as np

# 性能测试
engine = blackhole_physics.create_engine(1.0)
initial_state = {
    'position': [0.0, 10.0, np.pi/2.0, 0.0],
    'velocity': [1.0, 0.0, 0.0, 0.1],
    'affine_parameter': 0.0
}

times = []
for i in range(100):
    start = time.time()
    blackhole_physics.compute_geodesic(engine, initial_state, 10.0)
    times.append(time.time() - start)

print(f'平均计算时间: {np.mean(times)*1000:.2f} ms')
print(f'标准差: {np.std(times)*1000:.2f} ms')
print(f'每秒计算量: {1/np.mean(times):.1f} 次')

blackhole_physics.destroy_engine(engine)
"
    fi
    
    cd "$PROJECT_ROOT"
}

# 安装项目
install_project() {
    print_header "安装项目"
    
    mkdir -p "$INSTALL_DIR"
    
    # 复制库文件
    if [ -f "$BUILD_DIR/blackhole_physics.so" ]; then
        cp "$BUILD_DIR/blackhole_physics.so" "$INSTALL_DIR/"
        print_success "复制Python库到 $INSTALL_DIR"
    fi
    
    # 复制可执行文件
    if [ -f "$BUILD_DIR/bin/schwarzschild_demo" ]; then
        cp "$BUILD_DIR/bin/schwarzschild_demo" "$INSTALL_DIR/"
        print_success "复制可执行文件到 $INSTALL_DIR"
    fi
    
    # 复制文档
    cp "$PROJECT_ROOT/README.md" "$INSTALL_DIR/"
    print_success "复制文档"
    
    print_success "安装完成，文件位于 $INSTALL_DIR"
}

# 生成文档
generate_docs() {
    print_header "生成文档"
    
    # 检查Doxygen
    if command -v doxygen &> /dev/null; then
        print_success "找到Doxygen，开始生成文档"
        doxygen "$PROJECT_ROOT/Doxyfile"
        print_success "文档生成完成"
    else
        print_warning "Doxygen未安装，跳过文档生成"
    fi
}

# 显示帮助信息
show_help() {
    echo "黑洞物理引擎构建脚本"
    echo ""
    echo "用法: $0 [选项]"
    echo ""
    echo "选项:"
    echo "  --help, -h          显示此帮助信息"
    echo "  --clean             清理构建目录"
    echo "  --configure-only    仅运行CMake配置"
    echo "  --build-only        仅编译项目"
    echo "  --test-only         仅运行测试"
    echo "  --benchmark-only    仅运行基准测试"
    echo "  --install           安装项目到 $INSTALL_DIR"
    echo "  --docs              生成文档"
    echo "  --all               运行完整流程 (默认)"
    echo ""
}

# 主函数
main() {
    CLEAN_ONLY=false
    CONFIGURE_ONLY=false
    BUILD_ONLY=false
    TEST_ONLY=false
    BENCHMARK_ONLY=false
    INSTALL=false
    DOCS=false
    RUN_ALL=true
    
    # 解析命令行参数
    while [[ $# -gt 0 ]]; do
        case $1 in
            --help|-h)
                show_help
                exit 0
                ;;
            --clean)
                CLEAN_ONLY=true
                RUN_ALL=false
                shift
                ;;
            --configure-only)
                CONFIGURE_ONLY=true
                RUN_ALL=false
                shift
                ;;
            --build-only)
                BUILD_ONLY=true
                RUN_ALL=false
                shift
                ;;
            --test-only)
                TEST_ONLY=true
                RUN_ALL=false
                shift
                ;;
            --benchmark-only)
                BENCHMARK_ONLY=true
                RUN_ALL=false
                shift
                ;;
            --install)
                INSTALL=true
                shift
                ;;
            --docs)
                DOCS=true
                shift
                ;;
            --all)
                RUN_ALL=true
                shift
                ;;
            *)
                print_error "未知选项: $1"
                show_help
                exit 1
                ;;
        esac
    done
    
    # 显示标题
    print_header "黑洞物理引擎构建脚本"
    echo "项目目录: $PROJECT_ROOT"
    echo "构建目录: $BUILD_DIR"
    
    # 执行操作
    if [ "$CLEAN_ONLY" = true ]; then
        clean_build
        exit 0
    fi
    
    if [ "$RUN_ALL" = true ] || [ "$CONFIGURE_ONLY" = true ]; then
        check_dependencies
        clean_build
        configure_cmake
    fi
    
    if [ "$RUN_ALL" = true ] || [ "$BUILD_ONLY" = true ]; then
        build_project
    fi
    
    if [ "$RUN_ALL" = true ] || [ "$TEST_ONLY" = true ]; then
        run_tests
    fi
    
    if [ "$RUN_ALL" = true ] || [ "$BENCHMARK_ONLY" = true ]; then
        run_benchmarks
    fi
    
    if [ "$INSTALL" = true ]; then
        install_project
    fi
    
    if [ "$DOCS" = true ]; then
        generate_docs
    fi
    
    if [ "$RUN_ALL" = true ]; then
        print_header "构建完成"
        print_success "所有任务完成"
        echo ""
        echo "要运行示例，请执行:"
        echo "  cd $PROJECT_ROOT"
        echo "  python3 python_examples/basic_usage.py"
    fi
}

# 执行主函数
main "$@"