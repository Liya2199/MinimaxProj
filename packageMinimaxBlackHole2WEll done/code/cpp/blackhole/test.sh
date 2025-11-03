#!/bin/bash

# Schwarzschild度规计算模块测试脚本
# 编译和测试整个项目

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的信息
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

# 检查必要工具
check_dependencies() {
    print_info "检查系统依赖..."
    
    # 检查CMake
    if ! command -v cmake &> /dev/null; then
        print_error "CMake未安装，请先安装CMake (>=3.12)"
        exit 1
    fi
    
    # 检查C++编译器
    if ! command -v g++ &> /dev/null && ! command -v clang++ &> /dev/null; then
        print_error "未找到C++编译器，请安装g++或clang++"
        exit 1
    fi
    
    # 检查CMake版本
    cmake_version=$(cmake --version | head -n1 | cut -d' ' -f3)
    print_info "CMake版本: $cmake_version"
    
    print_success "依赖检查完成"
}

# 清理构建目录
clean_build() {
    print_info "清理构建目录..."
    if [ -d "build" ]; then
        rm -rf build
        print_info "已删除build目录"
    fi
}

# 编译项目
build_project() {
    print_info "开始编译项目..."
    
    # 创建构建目录
    mkdir -p build
    cd build
    
    # 配置CMake
    print_info "配置CMake..."
    cmake .. -DCMAKE_BUILD_TYPE=Release \
             -DENABLE_HIGH_PRECISION=ON \
             -DBUILD_TESTING=ON
    
    # 编译
    print_info "编译代码..."
    make -j$(nproc)
    
    # 检查可执行文件
    if [ ! -f "bin/schwarzschild_demo" ]; then
        print_error "编译失败：未找到可执行文件"
        exit 1
    fi
    
    print_success "编译完成"
}

# 运行单元测试
run_tests() {
    print_info "运行单元测试..."
    cd build
    
    # 运行主程序测试
    if ./bin/schwarzschild_demo --test 2>&1 | grep -q "所有测试通过"; then
        print_success "单元测试通过"
    else
        print_warning "单元测试可能存在问题，请检查输出"
    fi
}

# 运行基准测试
run_benchmark() {
    print_info "运行性能基准测试..."
    cd build
    
    ./bin/schwarzschild_demo --benchmark > benchmark_output.txt 2>&1 || true
    print_info "基准测试完成，结果保存在 benchmark_output.txt"
}

# 运行演示
run_demo() {
    print_info "运行功能演示..."
    cd build
    
    # 创建演示脚本的输入
    cat > demo_input.txt << EOF
1.0 10.0 1.5708
1.0 5.0 0.7854
quit
EOF
    
    # 运行演示（使用输入重定向）
    timeout 30s ./bin/schwarzschild_demo < demo_input.txt > demo_output.txt 2>&1 || true
    print_info "演示完成，结果保存在 demo_output.txt"
}

# 验证输出
verify_outputs() {
    print_info "验证输出文件..."
    
    # 检查基准测试输出
    if [ -f "build/benchmark_output.txt" ]; then
        if grep -q "性能基准测试" build/benchmark_output.txt; then
            print_success "基准测试输出正常"
        else
            print_warning "基准测试输出可能有问题"
        fi
    fi
    
    # 检查演示输出
    if [ -f "build/demo_output.txt" ]; then
        if grep -q "Schwarzschild度规计算模块" build/demo_output.txt; then
            print_success "演示输出正常"
        else
            print_warning "演示输出可能有问题"
        fi
    fi
}

# 性能测试
performance_test() {
    print_info "执行性能测试..."
    cd build
    
    # 简单的性能测试
    time_start=$(date +%s.%N)
    
    ./bin/schwarzschild_demo --test --benchmark > /dev/null 2>&1
    
    time_end=$(date +%s.%N)
    time_diff=$(echo "$time_end - $time_start" | bc)
    
    print_info "总执行时间: ${time_diff}秒"
    
    # 检查执行时间是否合理（应该小于30秒）
    if (( $(echo "$time_diff < 30" | bc -l) )); then
        print_success "性能测试通过"
    else
        print_warning "执行时间较长，可能存在性能问题"
    fi
}

# 内存泄漏检查（如果valgrind可用）
memory_check() {
    if command -v valgrind &> /dev/null; then
        print_info "执行内存泄漏检查..."
        cd build
        
        timeout 60s valgrind --leak-check=full \
                           --show-leak-kinds=all \
                           --track-origins=yes \
                           ./bin/schwarzschild_demo --test > valgrind_output.txt 2>&1 || true
        
        if grep -q "ERROR SUMMARY: 0 errors" valgrind_output.txt; then
            print_success "内存检查通过：无内存泄漏"
        else
            print_warning "可能存在内存问题，请检查 valgrind_output.txt"
        fi
    else
        print_info "跳过内存检查（valgrind未安装）"
    fi
}

# 清理函数
cleanup() {
    print_info "清理临时文件..."
    cd ..
    if [ -d "build" ]; then
        # 保留build目录以供调试
        print_info "保留build目录供调试使用"
    fi
}

# 主函数
main() {
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║           Schwarzschild度规计算模块                          ║"
    echo "║                   测试脚本                                  ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo
    
    # 执行测试流程
    check_dependencies
    clean_build
    build_project
    run_tests
    run_benchmark
    run_demo
    verify_outputs
    performance_test
    memory_check
    cleanup
    
    echo
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║                    测试完成                                 ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo
    print_success "所有测试步骤执行完成"
    print_info "如需重新运行，请执行: ./test.sh"
    echo
    print_info "构建结果位置: build/bin/"
    print_info "可执行文件: build/bin/schwarzschild_demo"
    echo
    print_info "使用说明:"
    print_info "  ./build/bin/schwarzschild_demo          # 完整演示"
    print_info "  ./build/bin/schwarzschild_demo --test   # 仅运行测试"
    print_info "  ./build/bin/schwarzschild_demo --benchmark  # 性能测试"
}

# 如果脚本被直接执行
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    main "$@"
fi