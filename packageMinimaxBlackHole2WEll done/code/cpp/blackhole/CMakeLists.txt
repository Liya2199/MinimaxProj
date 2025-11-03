cmake_minimum_required(VERSION 3.16)
project(BlackholeGeodesicSolver VERSION 1.0.0 LANGUAGES CXX)

# 设置C++标准
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# 编译选项
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Wall -Wextra -O3 -march=native")
set(CMAKE_CXX_FLAGS_DEBUG "${CMAKE_CXX_FLAGS_DEBUG} -g -DDEBUG")
set(CMAKE_CXX_FLAGS_RELEASE "${CMAKE_CXX_FLAGS_RELEASE} -O3 -DNDEBUG")

# 寻找依赖项
find_package(Threads REQUIRED)
find_package(MathLibs REQUIRED)

# 源文件列表 - 测地线求解器组件
set(GEODESIC_SOURCES
    geodesic_system.cpp
    geodesic_solver.cpp
)

# 示例程序
set(DEMO_SOURCES
    example_geodesic_solver.cpp
)

# 源文件列表
file(GLOB HEADER_FILES "*.h")
file(GLOB SOURCE_FILES "*.cpp")

# 移除示例程序的文件
list(FILTER HEADER_FILES EXCLUDE REGEX "example_geodesic_solver\\.h")
list(FILTER SOURCE_FILES EXCLUDE REGEX "example_geodesic_solver\\.cpp")

# 设置输出目录
set_target_properties(example_geodesic_solver 
    PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin
    RUNTIME_OUTPUT_DIRECTORY_DEBUG ${CMAKE_BINARY_DIR}/bin
    RUNTIME_OUTPUT_DIRECTORY_RELEASE ${CMAKE_BINARY_DIR}/bin
)

# 如果启用高精度计算
option(ENABLE_HIGH_PRECISION "Enable high precision calculations" ON)
if(ENABLE_HIGH_PRECISION)
    target_compile_definitions(example_geodesic_solver PRIVATE ENABLE_HIGH_PRECISION=1)
endif()

# 如果启用OpenMP并行计算
option(ENABLE_OPENMP "Enable OpenMP parallelization" OFF)
if(ENABLE_OPENMP)
    find_package(OpenMP REQUIRED)
    target_link_libraries(example_geodesic_solver OpenMP::OpenMP_CXX)
    target_compile_definitions(example_geodesic_solver PRIVATE ENABLE_OPENMP=1)
endif()

# 如果启用性能分析
option(ENABLE_PROFILING "Enable profiling support" OFF)
if(ENABLE_PROFILING)
    target_compile_definitions(example_geodesic_solver PRIVATE ENABLE_PROFILING=1)
endif()

# 创建测地线求解器库
add_library(geodesic_solver STATIC ${SOURCE_FILES})
target_link_libraries(geodesic_solver Threads::Threads m)
target_include_directories(geodesic_solver PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})

# 创建示例程序
add_executable(example_geodesic_solver example_geodesic_solver.cpp ${SOURCE_FILES})
target_link_libraries(example_geodesic_solver Threads::Threads m)
target_include_directories(example_geodesic_solver PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})

# 安装规则
install(TARGETS example_geodesic_solver geodesic_solver
    RUNTIME DESTINATION bin
    ARCHIVE DESTINATION lib
)

# 安装头文件
install(FILES ${HEADER_FILES}
    DESTINATION include/blackhole/geodesic
)

# 性能测试可执行文件
add_executable(performance_test performance_test.cpp ${SOURCE_FILES})
target_link_libraries(performance_test Threads::Threads m)
target_include_directories(performance_test PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})

# 创建测试目标
enable_testing()

# 添加基本编译测试
add_test(NAME basic_compilation
    COMMAND example_geodesic_solver --help
)

# 添加性能测试
add_test(NAME performance_test
    COMMAND performance_test
)

# 零测地线测试
add_test(NAME null_geodesic_test
    COMMAND example_geodesic_solver
    WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
)

# 文档生成（如果Doxygen可用）
find_package(Doxygen)
if(DOXYGEN_FOUND)
    set(DOXYGEN_IN ${CMAKE_CURRENT_SOURCE_DIR}/Doxyfile.in)
    set(DOXYGEN_OUT ${CMAKE_CURRENT_BINARY_DIR}/Doxyfile)
    
    configure_file(${DOXYGEN_IN} ${DOXYGEN_OUT} @ONLY)
    
    add_custom_target(doc
        COMMAND ${DOXYGEN_EXECUTABLE} ${DOXYGEN_OUT}
        WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
        COMMENT "Generating API documentation with Doxygen"
        VERBATIM
    )
endif()

# 包含目录
target_include_directories(example_geodesic_solver PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})
target_include_directories(performance_test PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})

# 自定义目标：运行所有测试
add_custom_target(test ALL
    COMMAND ${CMAKE_CURRENT_BINARY_DIR}/bin/null_geodesic_test
    DEPENDS example_geodesic_solver
    WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
    COMMENT "Running C++ tests"
)

# 清理目标
add_custom_target(clean_all
    COMMAND ${CMAKE_COMMAND} --build ${CMAKE_BINARY_DIR} --target clean
    COMMAND rm -rf ${CMAKE_CURRENT_BINARY_DIR}
    COMMAND rm -f *.dat *.pyc __pycache__ *.so *.pyd
    COMMENT "Cleaning build artifacts"
)

# 打印配置信息
message(STATUS "=============================================")
message(STATUS "黑洞测地线求解器配置:")
message(STATUS "  项目版本: ${PROJECT_VERSION}")
message(STATUS "  C++标准: ${CMAKE_CXX_STANDARD}")
message(STATUS "  编译模式: ${CMAKE_BUILD_TYPE}")
message(STATUS "  高精度计算: ${ENABLE_HIGH_PRECISION}")
message(STATUS "  OpenMP并行: ${ENABLE_OPENMP}")
message(STATUS "  性能分析: ${ENABLE_PROFILING}")
message(STATUS "  输出目录: ${CMAKE_BINARY_DIR}/bin")
message(STATUS "  包含目录: ${CMAKE_CURRENT_SOURCE_DIR}")
message(STATUS "=============================================")