#!/bin/bash

# 构建C++动态库脚本
# 用于编译黑洞物理引擎的Python绑定动态库

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 脚本目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BUILD_DIR="$SCRIPT_DIR/build"
SOURCE_DIR="$SCRIPT_DIR"

# 打印彩色消息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查依赖
check_dependencies() {
    print_info "检查依赖项..."
    
    # 检查CMake
    if ! command -v cmake &> /dev/null; then
        print_error "CMake 未安装。请安装CMake (>=3.16)"
        exit 1
    fi
    
    # 检查C++编译器
    if ! command -v g++ &> /dev/null && ! command -v clang++ &> /dev/null; then
        print_error "未找到C++编译器。请安装g++或clang++"
        exit 1
    fi
    
    # 检查Python开发头文件
    if ! python3 -c "import numpy; print(numpy.get_include())" &> /dev/null; then
        print_warning "Python numpy未安装或不可用。尝试安装..."
        pip3 install numpy || {
            print_error "无法安装numpy。请手动安装: pip3 install numpy"
            exit 1
        }
    fi
    
    print_success "依赖检查完成"
}

# 创建构建目录
setup_build_dir() {
    print_info "设置构建目录..."
    
    if [ -d "$BUILD_DIR" ]; then
        print_info "清理现有构建目录..."
        rm -rf "$BUILD_DIR"
    fi
    
    mkdir -p "$BUILD_DIR"
    cd "$BUILD_DIR"
    print_success "构建目录设置完成: $BUILD_DIR"
}

# 配置CMake
configure_cmake() {
    print_info "配置CMake..."
    
    cmake_args=(
        -DCMAKE_BUILD_TYPE=Release
        -DCMAKE_CXX_STANDARD=17
        -DENABLE_HIGH_PRECISION=ON
        -DENABLE_OPENMP=ON
        -DPython3_EXECUTABLE=$(which python3)
    )
    
    # 查找numpy包含目录
    if python3 -c "import numpy" &> /dev/null; then
        numpy_include=$(python3 -c "import numpy; print(numpy.get_include())")
        cmake_args+=(-DNUMPY_INCLUDE_DIR="$numpy_include")
    fi
    
    cmake "${cmake_args[@]}" "$SOURCE_DIR/CMakeLists_shared.txt"
    
    print_success "CMake配置完成"
}

# 编译
build() {
    print_info "开始编译..."
    
    # 获取CPU核心数
    cores=$(nproc 2>/dev/null || sysctl -n hw.ncpu 2>/dev/null || echo 1)
    print_info "使用 $cores 个核心并行编译"
    
    # 编译
    make -j"$cores"
    
    print_success "编译完成"
}

# 检查构建结果
check_build() {
    print_info "检查构建结果..."
    
    # 查找生成的动态库
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        lib_pattern="*.dylib"
    else
        # Linux
        lib_pattern="*.so"
    fi
    
    found_libs=$(find "$BUILD_DIR" -name "$lib_pattern" -type f)
    
    if [ -n "$found_libs" ]; then
        print_success "找到动态库:"
        echo "$found_libs"
        
        # 移动库文件到源码目录
        for lib in $found_libs; do
            if [[ $(basename "$lib") == "libblackhole."* ]] || [[ $(basename "$lib") == "blackhole."* ]]; then
                cp "$lib" "$SOURCE_DIR/"
                print_success "复制库文件到源码目录: $SOURCE_DIR/$(basename "$lib")"
            fi
        done
    else
        print_error "未找到生成的动态库"
        exit 1
    fi
}

# 运行测试
run_tests() {
    print_info "运行测试..."
    
    if [ -f "$BUILD_DIR/python_binding_test" ]; then
        print_info "运行Python绑定测试..."
        ./python_binding_test
        print_success "测试通过"
    else
        print_warning "未找到测试可执行文件"
    fi
}

# 清理函数
cleanup() {
    print_info "清理临时文件..."
    if [ -d "$BUILD_DIR" ]; then
        rm -rf "$BUILD_DIR"
        print_success "清理完成"
    fi
}

# 显示帮助信息
show_help() {
    echo "用法: $0 [选项]"
    echo ""
    echo "选项:"
    echo "  -h, --help     显示此帮助信息"
    echo "  -c, --clean    仅清理构建目录"
    echo "  -t, --test     仅运行测试"
    echo "  -j, --jobs     指定并行编译的作业数"
    echo ""
    echo "示例:"
    echo "  $0             # 默认构建"
    echo "  $0 -c          # 清理构建目录"
    echo "  $0 -t          # 仅运行测试"
    echo "  $0 -j 8        # 使用8个并行作业"
}

# 主函数
main() {
    local clean_only=false
    local test_only=false
    local jobs=""
    
    # 解析命令行参数
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            -c|--clean)
                clean_only=true
                shift
                ;;
            -t|--test)
                test_only=true
                shift
                ;;
            -j|--jobs)
                jobs="$2"
                shift 2
                ;;
            *)
                print_error "未知选项: $1"
                show_help
                exit 1
                ;;
        esac
    done
    
    # 如果指定了作业数，设置make的并行参数
    if [ -n "$jobs" ]; then
        export MAKEFLAGS="-j$jobs"
    fi
    
    # 切换到源码目录
    cd "$SOURCE_DIR"
    
    if [ "$clean_only" = true ]; then
        cleanup
        exit 0
    fi
    
    if [ "$test_only" = true ]; then
        run_tests
        exit 0
    fi
    
    # 主要构建流程
    print_info "开始构建黑洞物理引擎Python绑定"
    print_info "源码目录: $SOURCE_DIR"
    print_info "构建目录: $BUILD_DIR"
    
    check_dependencies
    setup_build_dir
    configure_cmake
    build
    check_build
    run_tests
    
    print_success "构建完成！"
    print_info "动态库已复制到: $SOURCE_DIR"
    print_info "您现在可以在Python中使用ctypes加载这些库"
    
    # 显示使用说明
    echo ""
    print_info "使用说明:"
    echo "  1. 确保库文件在正确的路径中"
    echo "  2. 在Python中使用:"
    echo "     import ctypes"
    echo "     lib = ctypes.CDLL('path/to/blackhole.so')"
    echo "  3. 查看cpp_integration_demo.py了解更多用法"
}

# 捕获退出信号
trap cleanup EXIT

# 执行主函数
main "$@"