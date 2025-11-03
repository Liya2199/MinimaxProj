cmake_minimum_required(VERSION 3.12)
project(BlackHoleTestSuite)

# 设置C++标准
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# 设置构建类型
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release)
endif()

# 编译器优化设置
set(CMAKE_CXX_FLAGS_RELEASE "-O3 -DNDEBUG")
set(CMAKE_CXX_FLAGS_DEBUG "-g -O0 -DDEBUG")

# 查找所需的库
find_package(PkgConfig REQUIRED)

# 查找数学库
find_library(MATH_LIBRARY m)
if(NOT MATH_LIBRARY)
    message(FATAL_ERROR "数学库未找到")
endif()

# 头文件目录
include_directories(
    ${CMAKE_CURRENT_SOURCE_DIR}/../code/cpp/blackhole/include
    ${CMAKE_CURRENT_SOURCE_DIR}/../ray_tracker/include
)

# 源文件目录
set(SOURCES
    ${CMAKE_CURRENT_SOURCE_DIR}/../code/cpp/blackhole/src/*.cpp
    ${CMAKE_CURRENT_SOURCE_DIR}/../ray_tracker/src/*.cpp
)

# 查找测试框架
# 优先使用Catch2
find_package(Catch2 QUIET)
if(Catch2_FOUND)
    message(STATUS "使用Catch2测试框架")
    set(USE_CATCH2 ON)
else()
    # 使用简单的测试框架
    message(STATUS "使用简单测试框架")
    set(USE_CATCH2 OFF)
endif()

# 创建测试可执行文件
add_executable(blackhole_tests test_core_engine.cpp ${SOURCES})

# 链接库
target_link_libraries(blackhole_tests ${MATH_LIBRARY})

# 链接Catch2（如果可用）
if(USE_CATCH2)
    target_link_libraries(blackhole_tests Catch2::Catch2)
else()
    # 添加简单的测试框架
    target_compile_definitions(blackhole_tests SIMPLE_TEST_FRAMEWORK)
endif()

# 添加测试
enable_testing()

# 运行测试
add_test(NAME BlackHoleCoreTests COMMAND blackhole_tests)

# 添加性能测试
add_executable(performance_benchmark performance_benchmark.cpp ${SOURCES})
target_link_libraries(performance_benchmark ${MATH_LIBRARY})

# 添加内存泄漏检测
find_package(Valgrind QUIET)
if(Valgrind_FOUND)
    add_test(NAME MemoryLeakTest 
        COMMAND valgrind --leak-check=full --error-exitcode=1 ./performance_benchmark)
endif()

# 安装目标
install(TARGETS blackhole_tests performance_benchmark
    RUNTIME DESTINATION bin)

# 文档目标
add_custom_target(docs
    COMMAND echo "测试文档生成待实现"
    WORKING_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR})

# 自定义目标
add_custom_target(test
    COMMAND ${CMAKE_CTEST_COMMAND} --output-on-failure
    DEPENDS blackhole_tests
    COMMENT "运行所有测试")

# 性能分析目标
add_custom_target(profile
    COMMAND gprof performance_benchmark gmon.out > performance_analysis.txt
    DEPENDS performance_benchmark
    COMMENT "性能分析")

# 代码覆盖率
find_package(Gcov QUIET)
if(GCOV_FOUND)
    set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} --coverage")
    add_custom_target(coverage
        COMMAND ${CMAKE_CTEST_COMMAND} --output-on-failure
        COMMAND lcov --directory . --capture --output-file coverage.info
        COMMAND genhtml coverage.info --output-directory coverage_html
        COMMENT "生成代码覆盖率报告")
endif()

# 调试信息
if(CMAKE_BUILD_TYPE STREQUAL "Debug")
    target_compile_definitions(blackhole_tests DEBUG_MODE)
    target_compile_definitions(performance_benchmark DEBUG_MODE)
endif()

# 静态分析
find_program(CLANG_TIDY_EXE NAMES "clang-tidy")
if(CLANG_TIDY_EXE)
    set_target_properties(blackhole_tests PROPERTIES
        CXX_CLANG_TIDY "${CLANG_TIDY_EXE}")
endif()

# 格式化
find_program(CLANG_FORMAT_EXE NAMES "clang-format")
if(CLANG_FORMAT_EXE)
    add_custom_target(format
        COMMAND ${CLANG_FORMAT_EXE} -i *.cpp *.h
        COMMENT "代码格式化")
endif()

# 消息
message(STATUS "测试套件配置完成")
message(STATUS "构建类型: ${CMAKE_BUILD_TYPE}")
message(STATUS "使用Catch2: ${USE_CATCH2}")
message(STATUS "Valgrind可用: ${Valgrind_FOUND}")
message(STATUS "Gcov可用: ${GCOV_FOUND}")