# 黑洞模拟系统全面测试套件

这是一个全面的黑洞模拟系统测试套件，包含物理计算准确性验证、C++核心引擎单元测试、Python可视化和集成测试、系统集成测试以及性能基准测试和内存泄漏检测。

## 📁 测试套件结构

```
test/
├── run_all_tests.py              # 主测试运行脚本
├── build.sh                      # 快速构建脚本
├── test_config.ini               # 测试配置文件
├── README.md                     # 本文件
│
├── validation_tests/             # 物理计算准确性验证
│   └── test_physics_accuracy.py  # 物理计算与理论值对比测试
│
├── cpp_tests/                    # C++核心引擎测试
│   ├── test_core_engine.cpp      # C++单元测试
│   ├── performance_benchmark.cpp # C++性能基准测试
│   └── CMakeLists.txt            # CMake配置文件
│
├── python_tests/                 # Python可视化和集成测试
│   └── test_visualization_integration.py  # 可视化和集成测试
│
├── integration_tests/            # 系统集成测试
│   └── test_system_integration.py        # 端到端集成测试
│
└── performance_tests/            # 性能基准测试和内存泄漏检测
    └── test_performance_benchmarks.py     # 性能测试和内存检测
```

## 🚀 快速开始

### 1. 快速构建和设置

```bash
# 进入测试目录
cd test/

# 运行构建脚本（自动安装依赖和编译C++代码）
chmod +x build.sh
./build.sh
```

### 2. 运行所有测试

```bash
# 运行完整的测试套件
python3 run_all_tests.py

# 查看可用选项
python3 run_all_tests.py --help
```

### 3. 分步运行测试

```bash
# 仅运行Python测试
python3 run_all_tests.py --skip-cpp

# 跳过性能测试（快速验证）
python3 run_all_tests.py --skip-performance

# 单独运行特定测试模块
cd validation_tests/
python3 test_physics_accuracy.py
```

## 📊 测试类型详解

### 1. 物理计算准确性验证 (`validation_tests/`)

验证Python端黑洞物理计算与理论值的一致性：

- **史瓦西半径计算**: 验证 `r_s = 2GM/c²`
- **光子球半径**: 验证 `r_ph = 1.5 × r_s`
- **ISCO半径**: 验证非旋转黑洞的 `r_ISCO = 3 × r_s`
- **引力红移**: 验证史瓦西红移公式
- **光线偏折**: 验证广义相对论偏折角预测
- **物理常数一致性**: 验证内部计算的一致性

### 2. C++核心引擎测试 (`cpp_tests/`)

测试C++核心计算引擎的正确性和性能：

- **度规计算**: 史瓦西度规分量计算
- **克里斯托费尔符号**: 张量计算正确性
- **测地线积分**: Runge-Kutta 4阶数值积分
- **射线追踪**: 光线传播和引力透镜效应
- **数值稳定性**: 长时间积分的稳定性
- **能量守恒**: 物理守恒定律验证

### 3. Python可视化和集成测试 (`python_tests/`)

测试Python端可视化和系统集成：

- **2D可视化**: 史瓦西半径、光子球分析图表
- **3D渲染**: 三维黑洞场景渲染
- **动画系统**: 轨道动画和模拟动画
- **数据导出**: 多格式数据导出（PNG, PDF, JSON, CSV）
- **配置系统**: 配置文件的加载和验证
- **错误处理**: 优雅的错误处理和降级

### 4. 系统集成测试 (`integration_tests/`)

测试完整的系统工作流程：

- **端到端模拟**: 从物理计算到可视化的完整流程
- **Python-C++集成**: 跨语言接口测试
- **多黑洞系统**: 复杂引力系统模拟
- **数据一致性**: 模块间数据传递的一致性
- **错误传播**: 系统级错误处理和恢复
- **并发操作**: 多线程计算的安全性

### 5. 性能基准测试 (`performance_tests/`)

评估系统性能和资源使用：

- **计算性能**: 物理计算的速度测试
- **内存使用**: 长时间运行的内存稳定性
- **内存泄漏**: 自动化内存泄漏检测
- **渲染性能**: 不同分辨率下的渲染速度
- **端到端性能**: 完整工作流程的耗时分析

## 📈 性能基准和指标

### 性能要求

- **物理计算**: < 1ms per calculation
- **模拟执行**: < 5秒 for 1000 steps
- **渲染速度**: > 1000 pixels/ms
- **内存增长**: < 0.1MB per 1000 operations
- **端到端流程**: < 1 second

### 精度要求

- **物理计算精度**: 相对误差 < 1e-6
- **数值积分精度**: 相对误差 < 1e-8
- **渲染精度**: 像素误差 < 0.1%

## 🔧 开发和扩展

### 添加新的测试

1. **物理验证测试**: 在 `validation_tests/` 中添加新的理论验证
2. **C++单元测试**: 在 `cpp_tests/test_core_engine.cpp` 中添加新的测试用例
3. **Python集成测试**: 在 `python_tests/test_visualization_integration.py` 中添加新的集成测试
4. **性能基准**: 在 `performance_tests/test_performance_benchmarks.py` 中添加新的性能指标

### 配置文件说明

`test_config.ini` 包含所有可配置的测试参数：

```ini
[test]
enable_physics_validation = true
physics_tolerance = 1e-6

[performance]
max_computation_time_ms = 1000
max_memory_usage_mb = 512

[visualization]
test_resolutions = [(100,100), (200,200), (500,500)]
enable_3d_rendering = true
```

## 📊 测试报告

每次测试运行后会生成详细的报告：

- **JSON格式**: `test_results_detailed.json` - 机器可读的详细结果
- **Markdown格式**: `test_report.md` - 人类可读的测试报告
- **性能数据**: 各模块的性能基准数据文件

### 报告内容

- 测试执行时间和统计
- 每个测试模块的详细结果
- 性能基准对比
- 内存使用分析
- 错误和失败信息

## 🐛 故障排除

### 常见问题

1. **C++编译失败**
   ```bash
   # 检查CMake版本
   cmake --version
   
   # 手动编译C++测试
   cd cpp_tests
   mkdir build && cd build
   cmake .. && make
   ```

2. **Python模块缺失**
   ```bash
   pip3 install numpy matplotlib psutil memory-profiler
   ```

3. **内存测试失败**
   ```bash
   # 安装内存分析工具
   # Ubuntu/Debian:
   sudo apt-get install valgrind
   
   # macOS:
   brew install valgrind
   ```

### 调试模式

```bash
# 启用详细输出
python3 run_all_tests.py --verbose

# 调试特定测试
python3 -m unittest validation_tests.test_physics_accuracy.TestPhysicsAccuracy.test_schwarzschild_radius_accuracy -v
```

## 📝 贡献指南

1. **新测试**: 为新功能添加相应的测试
2. **性能监控**: 关注性能基准的变化
3. **文档更新**: 保持测试文档的同步更新
4. **代码质量**: 遵循测试套件的代码规范

## 📄 许可证

本测试套件与黑洞模拟系统共享相同的许可证。

---

**注意**: 本测试套件设计为与完整黑洞模拟系统一起运行，确保所有依赖都已正确安装和配置。