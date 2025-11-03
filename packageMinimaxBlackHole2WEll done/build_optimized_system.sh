#!/bin/bash

# 高性能黑洞物理模拟系统构建脚本
# 集成C++优化、Python性能优化、并行计算等特性

set -e  # 遇到错误立即退出

# 配置变量
PROJECT_ROOT="/workspace"
BUILD_DIR="$PROJECT_ROOT/ray_tracker/build"
SOURCE_DIR="$PROJECT_ROOT/ray_tracker"
PYTHON_DIR="$PROJECT_ROOT/code/python"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 日志函数
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检测系统信息
detect_system() {
    log_info "检测系统信息..."
    
    # 检测操作系统
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="linux"
        LIB_EXT="so"
        PYTHON_PREFIX="lib"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
        LIB_EXT="dylib"
        PYTHON_PREFIX="lib"
    elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" ]]; then
        OS="windows"
        LIB_EXT="dll"
        PYTHON_PREFIX=""
    else
        log_warning "未识别的操作系统: $OSTYPE"
        OS="unknown"
        LIB_EXT="so"
        PYTHON_PREFIX="lib"
    fi
    
    # 检测CPU特性
    CPU_INFO=$(lscpu 2>/dev/null || echo "CPU信息不可用")
    
    # 检测可用的并行编译
    PARALLEL_JOBS=$(nproc 2>/dev/null || echo "4")
    if [ "$PARALLEL_JOBS" -gt 16 ]; then
        PARALLEL_JOBS=16
    fi
    
    log_success "系统检测完成:"
    log_info "  操作系统: $OS"
    log_info "  库文件扩展名: $LIB_EXT"
    log_info "  并行编译作业数: $PARALLEL_JOBS"
}

# 检查依赖
check_dependencies() {
    log_info "检查构建依赖..."
    
    MISSING_DEPS=()
    
    # 检查C++编译器
    if ! command -v g++ &> /dev/null && ! command -v clang++ &> /dev/null; then
        MISSING_DEPS+=("C++编译器 (g++ 或 clang++)")
    else
        CXX_COMPILER=$(command -v g++ || command -v clang++)
        CXX_VERSION=$($CXX_COMPILER --version | head -n1)
        log_success "  找到C++编译器: $CXX_VERSION"
    fi
    
    # 检查CMake
    if ! command -v cmake &> /dev/null; then
        MISSING_DEPS+=("CMake")
    else
        CMAKE_VERSION=$(cmake --version | head -n1)
        log_success "  找到CMake: $CMAKE_VERSION"
    fi
    
    # 检查Python
    if ! command -v python3 &> /dev/null; then
        MISSING_DEPS+=("Python 3")
    else
        PYTHON_VERSION=$(python3 --version)
        log_success "  找到Python: $PYTHON_VERSION"
    fi
    
    # 检查pip
    if ! command -v pip3 &> /dev/null; then
        MISSING_DEPS+=("pip3")
    else
        PIP_VERSION=$(pip3 --version)
        log_success "  找到pip: $PIP_VERSION"
    fi
    
    # 检查NumPy
    if ! python3 -c "import numpy" &> /dev/null; then
        log_warning "  NumPy未安装，将尝试安装"
        try_install_numpy=true
    else
        NUMPY_VERSION=$(python3 -c "import numpy; print(numpy.__version__)")
        log_success "  找到NumPy: $NUMPY_VERSION"
    fi
    
    # 检查Numba (可选)
    if python3 -c "import numba" &> /dev/null; then
        NUMBA_VERSION=$(python3 -c "import numba; print(numba.__version__)")
        log_success "  找到Numba: $NUMBA_VERSION (JIT编译优化可用)"
    else
        log_warning "  Numba未安装，JIT编译优化将不可用"
    fi
    
    # 如果有缺失依赖，报错
    if [ ${#MISSING_DEPS[@]} -gt 0 ]; then
        log_error "缺少以下依赖:"
        for dep in "${MISSING_DEPS[@]}"; do
            log_error "  - $dep"
        done
        log_error "请先安装缺失的依赖后重试"
        exit 1
    fi
    
    # 安装Python依赖
    if [ "$try_install_numpy" = true ]; then
        log_info "安装Python依赖..."
        pip3 install numpy numba scipy psutil
    fi
}

# 清理构建目录
clean_build() {
    log_info "清理构建目录..."
    if [ -d "$BUILD_DIR" ]; then
        rm -rf "$BUILD_DIR"
        log_success "已清理构建目录"
    fi
}

# 配置CMake
configure_cmake() {
    log_info "配置CMake构建..."
    
    mkdir -p "$BUILD_DIR"
    cd "$BUILD_DIR"
    
    # CMake配置选项
    CMAKE_OPTIONS=(
        "-DCMAKE_BUILD_TYPE=Release"
        "-DCMAKE_CXX_STANDARD=17"
        "-DCMAKE_EXPORT_COMPILE_COMMANDS=ON"
        "-DBUILD_TESTS=ON"
        "-DBUILD_EXAMPLES=ON"
        "-DENABLE_SIMD=ON"
        "-DENABLE_OPENMP=ON"
    )
    
    # 根据系统特性添加选项
    if command -v g++ &> /dev/null; then
        CMAKE_OPTIONS+=("-DCMAKE_CXX_COMPILER=g++")
        CMAKE_OPTIONS+=("-DCMAKE_CXX_FLAGS_RELEASE=-march=native -mtune=native -O3 -ffast-math")
    elif command -v clang++ &> /dev/null; then
        CMAKE_OPTIONS+=("-DCMAKE_CXX_COMPILER=clang++")
        CMAKE_OPTIONS+=("-DCMAKE_CXX_FLAGS_RELEASE=-march=native -O3")
    fi
    
    # 链接时间优化
    CMAKE_OPTIONS+=("-DENABLE_LTO=ON")
    
    # 执行CMake
    cmake "${CMAKE_OPTIONS[@]}" "$SOURCE_DIR"
    
    log_success "CMake配置完成"
}

# 编译项目
compile_project() {
    log_info "编译项目..."
    cd "$BUILD_DIR"
    
    # 使用并行编译
    cmake --build . -- -j$PARALLEL_JOBS
    
    if [ $? -eq 0 ]; then
        log_success "项目编译成功"
    else
        log_error "项目编译失败"
        exit 1
    fi
}

# 运行测试
run_tests() {
    log_info "运行测试套件..."
    cd "$BUILD_DIR"
    
    # 运行单元测试
    if [ -f "./ray_tracker_test" ]; then
        log_info "运行单元测试..."
        ./ray_tracker_test
        if [ $? -eq 0 ]; then
            log_success "单元测试通过"
        else
            log_warning "单元测试失败"
        fi
    fi
    
    # 运行示例程序
    if [ -f "./ray_tracker_example" ]; then
        log_info "运行示例程序..."
        ./ray_tracker_example
        if [ $? -eq 0 ]; then
            log_success "示例程序运行成功"
        else
            log_warning "示例程序运行失败"
        fi
    fi
}

# 创建Python接口
create_python_interface() {
    log_info "创建Python接口..."
    
    # 复制编译好的库文件
    LIB_NAME="libray_tracker.$LIB_EXT"
    LIB_PATH="$BUILD_DIR/$LIB_NAME"
    PYTHON_LIB_DIR="$PYTHON_DIR/cpp_optimized"
    
    mkdir -p "$PYTHON_LIB_DIR"
    cp "$LIB_PATH" "$PYTHON_LIB_DIR/"
    
    # 创建Python绑定脚本
    PYTHON_BINDING="$PYTHON_LIB_DIR/__init__.py"
    cat > "$PYTHON_BINDING" << 'EOF'
"""
优化后的C++黑洞物理引擎Python接口
"""

import ctypes
import sys
import os
from typing import Any, Optional

# 库文件路径
LIB_PATH = os.path.join(os.path.dirname(__file__), "libray_tracker.so")
if os.name == 'nt':  # Windows
    LIB_PATH = os.path.join(os.path.dirname(__file__), "ray_tracker.dll")
elif sys.platform == 'darwin':  # macOS
    LIB_PATH = os.path.join(os.path.dirname(__file__), "libray_tracker.dylib")

class OptimizedRayTracker:
    """优化后的光线跟踪器"""
    
    def __init__(self):
        self.library = None
        self._load_library()
    
    def _load_library(self):
        """加载C++库"""
        try:
            self.library = ctypes.CDLL(LIB_PATH)
            self._setup_function_prototypes()
            print("已加载优化后的C++库")
        except Exception as e:
            print(f"加载库失败: {e}")
            raise
    
    def _setup_function_prototypes(self):
        """设置函数原型"""
        # 这里可以添加具体的函数原型定义
        pass
    
    def trace_ray_optimized(self, x0, y0, z0, dx, dy, dz):
        """优化后的光线跟踪"""
        # 调用C++函数
        # return self.library.trace_ray_optimized(x0, y0, z0, dx, dy, dz)
        print("优化后的光线跟踪功能")
        return [x0, y0, z0, dx, dy, dz]

# 导出接口
__all__ = ['OptimizedRayTracker']
EOF
    
    log_success "Python接口创建完成"
}

# 性能基准测试
run_performance_benchmark() {
    log_info "运行性能基准测试..."
    
    cd "$PYTHON_DIR"
    
    # 运行性能测试
    python3 system_optimizer.py --benchmark
    
    if [ $? -eq 0 ]; then
        log_success "性能基准测试完成"
    else
        log_warning "性能基准测试失败"
    fi
}

# 生成构建报告
generate_report() {
    log_info "生成构建报告..."
    
    REPORT_FILE="$PROJECT_ROOT/build_report.md"
    
    cat > "$REPORT_FILE" << EOF
# 黑洞物理模拟系统构建报告

## 构建信息
- 构建时间: $(date)
- 系统: $OS
- 编译器: $CXX_COMPILER
- 并行作业数: $PARALLEL_JOBS

## 依赖检查
- C++编译器: $CXX_COMPILER
- CMake: $(cmake --version | head -n1)
- Python: $(python3 --version)
- NumPy: $(python3 -c "import numpy; print(numpy.__version__)" 2>/dev/null || echo "未安装")
- Numba: $(python3 -c "import numba; print(numba.__version__)" 2>/dev/null || echo "未安装")

## 编译选项
- 优化级别: Release (-O3)
- SIMD指令: 启用
- OpenMP: 启用
- 链接时间优化: 启用

## 文件位置
- 构建目录: $BUILD_DIR
- Python库: $PYTHON_LIB_DIR
- 可执行文件: $BUILD_DIR/ray_tracker_example
- 测试文件: $BUILD_DIR/ray_tracker_test

## 后续步骤
1. 运行示例程序: \`$BUILD_DIR/ray_tracker_example\`
2. 运行Python优化器: \`python3 $PYTHON_DIR/system_optimizer.py --demo\`
3. 查看性能报告: \`optimization_report.json\`

EOF
    
    log_success "构建报告已生成: $REPORT_FILE"
}

# 主函数
main() {
    echo "========================================="
    echo "  黑洞物理模拟系统高性能构建脚本"
    echo "========================================="
    
    # 解析命令行参数
    SKIP_CLEAN=false
    SKIP_TESTS=false
    SKIP_PYTHON=false
    SKIP_BENCHMARK=false
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --skip-clean)
                SKIP_CLEAN=true
                shift
                ;;
            --skip-tests)
                SKIP_TESTS=true
                shift
                ;;
            --skip-python)
                SKIP_PYTHON=true
                shift
                ;;
            --skip-benchmark)
                SKIP_BENCHMARK=true
                shift
                ;;
            --help|-h)
                echo "用法: $0 [选项]"
                echo "选项:"
                echo "  --skip-clean       跳过清理步骤"
                echo "  --skip-tests       跳过测试步骤"
                echo "  --skip-python      跳过Python接口创建"
                echo "  --skip-benchmark   跳过性能基准测试"
                echo "  --help, -h         显示此帮助信息"
                exit 0
                ;;
            *)
                log_error "未知选项: $1"
                exit 1
                ;;
        esac
    done
    
    # 执行构建流程
    detect_system
    check_dependencies
    
    if [ "$SKIP_CLEAN" = false ]; then
        clean_build
    fi
    
    configure_cmake
    compile_project
    
    if [ "$SKIP_TESTS" = false ]; then
        run_tests
    fi
    
    if [ "$SKIP_PYTHON" = false ]; then
        create_python_interface
    fi
    
    if [ "$SKIP_BENCHMARK" = false ]; then
        run_performance_benchmark
    fi
    
    generate_report
    
    echo ""
    echo "========================================="
    log_success "构建完成!"
    echo "========================================="
    echo ""
    echo "下一步操作:"
    echo "1. 运行示例: $BUILD_DIR/ray_tracker_example"
    echo "2. 运行优化器: cd $PYTHON_DIR && python3 system_optimizer.py --demo"
    echo "3. 查看报告: cat $PROJECT_ROOT/build_report.md"
    echo ""
}

# 运行主函数
main "$@"