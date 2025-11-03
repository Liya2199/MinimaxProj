cmake_minimum_required(VERSION 3.16)
project(RayTracker VERSION 1.0.0 LANGUAGES CXX)

# 设置C++标准
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 编译器选项 - 性能优化版本
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Wall -Wextra -O3 -march=native -mtune=native")
set(CMAKE_CXX_FLAGS_DEBUG "-g -DDEBUG -fsanitize=address -fsanitize=leak")
set(CMAKE_CXX_FLAGS_RELEASE "-DNDEBUG -O3 -ffast-math -flto -funroll-loops")

# SIMD指令集支持
if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -msse4.2 -maes -mavx2 -mfma")
endif()

# 并行编译支持
if(CMAKE_BUILD_TYPE STREQUAL "Release")
    set(CMAKE_CXX_FLAGS_RELEASE "${CMAKE_CXX_FLAGS_RELEASE} -fopenmp")
endif()

# 链接时间优化
if(CMAKE_BUILD_TYPE STREQUAL "Release")
    set(CMAKE_EXE_LINKER_FLAGS "${CMAKE_EXE_LINKER_FLAGS} -flto")
endif()

# 查找依赖包
find_package(Eigen3 REQUIRED NO_MODULE)
find_package(Threads REQUIRED)

# OpenMP支持
find_package(OpenMP REQUIRED)

# 包含目录
include_directories(${CMAKE_CURRENT_SOURCE_DIR}/include)

# 源文件
set(SOURCES
    src/RayTracker.cpp
    src/Visualization.cpp
)

# 创建库
add_library(ray_tracker ${SOURCES})
target_link_libraries(ray_tracker Eigen3::Eigen Threads::Threads OpenMP::OpenMP_CXX)

# 创建可执行文件
add_executable(ray_tracker_example examples/main.cpp)

# 链接库
target_link_libraries(ray_tracker_example ray_tracker OpenMP::OpenMP_CXX)

# 创建测试可执行文件
add_executable(ray_tracker_test test/RayTrackerTest.cpp)

# 链接测试可执行文件
target_link_libraries(ray_tracker_test ray_tracker OpenMP::OpenMP_CXX)

# 安装设置
install(TARGETS ray_tracker ray_tracker_example
    ARCHIVE DESTINATION lib
    LIBRARY DESTINATION lib
    RUNTIME DESTINATION bin
)

install(FILES
    include/RayTracker.h
    DESTINATION include
)

# 创建构建目录
file(MAKE_DIRECTORY ${CMAKE_BINARY_DIR}/data)
file(MAKE_DIRECTORY ${CMAKE_BINARY_DIR}/output)

# 测试
enable_testing()
add_test(NAME basic_functionality COMMAND ray_tracker_example)
add_test(NAME unit_tests COMMAND ray_tracker_test)

# 打印配置信息
message(STATUS "Build configuration:")
message(STATUS "  C++ Standard: ${CMAKE_CXX_STANDARD}")
message(STATUS "  Build Type: ${CMAKE_BUILD_TYPE}")
message(STATUS "  Compiler: ${CMAKE_CXX_COMPILER}")
message(STATUS "  Eigen3 include dir: ${EIGEN3_INCLUDE_DIR}")
message(STATUS "  Install prefix: ${CMAKE_INSTALL_PREFIX}")