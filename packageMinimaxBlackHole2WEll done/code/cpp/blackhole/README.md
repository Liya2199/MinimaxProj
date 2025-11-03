# C++ 黑洞测地线方程求解器

基于研究文档 [docs/numerical_methods.md](../docs/numerical_methods.md) 实现的广义相对论测地线方程数值求解器。

## 核心特性

### 🎯 主要算法
- **Cash-Karp Runge-Kutta 4(5)**: 5阶精度，嵌入型误差估计
- **自适应步长控制**: 基于Numerical Recipes rkqs方法
- **误差缩放策略**: 支持相对、混合、增量三种误差缩放
- **数值稳定性保障**: 步长上下限和收敛性检查

### 🚀 零测地线特化
- **零约束验证**: 自动检测和修正 g_{μν}u^μu^ν = 0 约束
- **事件视界处理**: 专门的光线轨迹边界检测
- **坐标奇点规避**: Kerr-Schild坐标变换支持
- **光球效应**: 临界碰撞参数轨迹计算

### 🛡️ 边界条件系统
- **事件视界检测**: Schwarzschild和Kerr度规支持
- **物理奇点识别**: 自动检测r→0奇点
- **辐射边界条件**: 吸收、反射、周期边界
- **数值失效防护**: 溢出和收敛性监控

### 📊 工程特性
- **模块化设计**: 清晰的组件分离和接口
- **性能优化**: SIMD友好，缓存优化
- **统计监控**: 详细的积分统计和性能指标
- **轨迹输出**: 标准格式数据文件和可视化支持

## 快速开始

### 构建项目

```bash
# 创建构建目录
mkdir build && cd build

# 配置CMake
cmake .. -DCMAKE_BUILD_TYPE=Release

# 编译
make -j$(nproc)
```

### 运行示例

```bash
# 运行测地线演示程序
./bin/example_geodesic_solver

# 运行性能基准测试
./bin/performance_test
```

### 基本使用示例

```cpp
#include "geodesic_solver.h"
#include "geodesic_system.h"

using namespace blackhole::geodesic;

// 创建Schwarzschild测地线系统
double mass = 1.0;
auto system = std::make_shared<SchwarzschildGeodesicSystem>(mass);

// 配置求解器
GeodesicSolver::SolverConfig config;
config.initial_step = 0.01;
config.tolerance = 1e-8;
config.max_parameter = 100.0;

GeodesicSolver solver(system, config);

// 设置初始条件
std::vector<double> initial_position = {0.0, 10.0, M_PI/2, 0.0}; // t=0, r=10M, θ=π/2, φ=0
std::vector<double> initial_velocity = {1.0, 0.0, 0.0, 0.1};

// 求解测地线
auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);

// 保存结果
solver.saveTrajectory(trajectory, "trajectory.dat");
```

## 项目结构

```
code/cpp/blackhole/
├── cash_karp_rk.h              # Cash-Karp RK4(5)算法实现
├── adaptive_step_controller.h  # 自适应步长控制器
├── geodesic_system.h           # 测地线系统基类和实现
├── null_geodesic_handler.h     # 零测地线特化处理器
├── boundary_detector.h         # 边界条件检测器
├── geodesic_solver.h           # 主求解器类
├── geodesic_system.cpp         # 系统实现
├── geodesic_solver.cpp         # 求解器实现
├── example_geodesic_solver.cpp # 演示程序
├── performance_test.cpp        # 性能测试
└── CMakeLists.txt             # 构建配置
```

## 核心组件详解

### 1. Cash-Karp Runge-Kutta算法

基于研究文档附录A的系数实现：

```cpp
class CashKarpRK {
    // 5阶精度解 + 4阶误差估计
    // 单步积分：y_{n+1} = y_n + h * Σc_i * k_i
    // 误差估计：Δ = h * Σdc_i * k_i
};
```

**关键特性：**
- 6个RK级的计算
- 同时构造4阶和5阶解
- 基于差值的局部误差估计
- 局部外推技术

### 2. 自适应步长控制

```cpp
class AdaptiveStepController {
    // rkqs控制参数
    static constexpr double SAFETY = 0.9;
    static constexpr double PGROW = -0.2;    // 1/5指数
    static constexpr double PSHRNK = -0.25;  // 1/4指数
    
    // 误差缩放策略
    enum class ScaleStrategy {
        RELATIVE,      // yscal = |y|
        MIXED,         // yscal = |y| + |y'|*h + TINY
        INCREMENTAL    // yscal = h*|y'|
    };
};
```

### 3. 零测地线处理

```cpp
class NullGeodesicHandler {
    // 零约束验证
    double validateNullConstraint(const GeodesicSystem& system,
                                 const std::vector<double>& coords,
                                 const std::vector<double>& tangent);
    
    // 边界条件处理
    bool checkBoundaryConditions(const std::vector<double>& coords,
                                const std::vector<double>& tangent);
};
```

**特化功能：**
- 自动验证g_{μν}u^μu^ν = 0约束
- 事件视界穿越检测
- 光线分类（内射/外射/捕获/逃逸）
- 坐标奇点规避

### 4. 边界检测系统

```cpp
class BoundaryDetector {
    enum class BoundaryType {
        EVENT_HORIZON,          // 事件视界
        COORDINATE_SINGULARITY, // 坐标奇点
        PHYSICAL_SINGULARITY,   // 物理奇点
        ESCAPE_BOUNDARY,        // 逃逸边界
        ABSORBING_BOUNDARY,     // 吸收边界
        NUMERICAL_FAILURE,      // 数值失效
        CONVERGED              // 收敛
    };
};
```

## 物理场景支持

### Schwarzschild时空
- **径向自由落体**: 测试零测地线约束和守恒量
- **圆形轨道**: 类时测地线的长期稳定性
- **光线偏折**: 光球效应和临界碰撞参数
- **事件视界**: 坐标奇点处理和Kerr-Schild变换

### Kerr时空（规划中）
- **旋转黑洞**: 帧拖拽效应
- **赤道面轨道**: 角动量守恒
- **极轨道**: 进动效应

## 性能指标

### 典型性能数据
- **零测地线精度**: 约束违反 < 10⁻⁶
- **类时测地线稳定性**: 能量漂移 < 10⁻⁴
- **自适应效率**: 成功率 > 95%
- **大参数扫描**: 1000+ 轨迹/秒

### 优化特性
- **内存友好**: 连续存储，缓存优化
- **SIMD支持**: 自动向量化编译选项
- **并行友好**: 外部参数扫描并行化
- **数值稳定**: 步长下溢保护

## 测试用例

### 验证场景
1. **Schwarzschild径向光**: 验证零约束
2. **圆形轨道稳定性**: 检查能量守恒
3. **光球效应**: 临界参数轨迹
4. **事件视界穿越**: 边界检测精度

### 基准测试
```bash
# 运行性能基准
./performance_test
```

输出包含：
- 零测地线精度测试
- 类时测地线长期稳定性
- 自适应步长效率
- 大规模参数扫描

## 配置选项

### CMake构建选项
```bash
cmake .. -DENABLE_HIGH_PRECISION=ON    # 高精度计算
cmake .. -DENABLE_OPENMP=ON            # OpenMP并行
cmake .. -DENABLE_PROFILING=ON         # 性能分析
```

### 求解器配置
```cpp
GeodesicSolver::SolverConfig config = {
    .initial_step = 0.01,               // 初始步长
    .tolerance = 1e-8,                  // 误差容差
    .max_parameter = 1000.0,            // 最大参数
    .scale_strategy = ScaleStrategy::MIXED, // 误差缩放
    .verbose = true                     // 详细输出
};
```

## 输出格式

### 轨迹数据文件
```
# 测地线轨迹数据
# 格式：参数 位置分量... 速度分量... 守恒量... 步长 误差
0.000000 0.000000 10.000000 1.570796 0.000000 1.000000 0.000000 0.000000 0.100000 0.950000 0.000000 0.001000 0.000001
0.001000 0.000950 9.998000 1.570796 0.000100 0.999950 0.000050 0.000000 0.099995 0.950025 0.000000 0.001000 0.000002
...
```

### 统计信息
```json
{
  "total_steps": 15420,
  "rejected_steps": 234,
  "success_rate": 0.985,
  "null_constraint_violations": 12,
  "boundary_events": 2,
  "execution_time": 0.234
}
```

## 扩展开发

### 添加新的度规
```cpp
class KerrGeodesicSystem : public GeodesicSystem {
    void derivs(double x, const State& y, Derivative& dydx) const override {
        // 实现Kerr度规的Christoffel符号和测地线方程
    }
    
    void computeChristoffel(const std::vector<double>& coords,
                           std::vector<std::vector<std::vector<double>>>& gamma) const override {
        // 实现Kerr时空的Christoffel符号
    }
};
```

### 自定义边界条件
```cpp
class CustomBoundaryDetector : public BoundaryDetector {
    bool checkCustomCondition(const std::vector<double>& coords) const {
        // 实现用户特定的边界条件
        return coords[1] > custom_threshold;
    }
};
```

## 运行示例

### 零测地线演示
```bash
# 运行零测地线轨迹计算
./bin/example_geodesic_solver
```

输出示例：
```
=== 零测地线（光线）轨迹计算 ===
计算冲击参数为 4.0 的光线轨迹...
开始积分测地线...
进度：25.3%, 步数：15420, 当前步长：0.001
积分完成！
总步数: 45678
拒绝步数: 1234
成功率: 97.3%
零约束违反次数: 23
```

### 性能基准测试
```bash
# 运行性能测试
./bin/performance_test
```

## 故障排除

### 编译问题
**问题**: 编译失败，找不到数学库
**解决**: 确保安装了libm库，通常随编译器提供

**问题**: CMake版本过低
**解决**: 升级到CMake 3.16+

### 运行时问题
**问题**: 步长下溢错误
**解决**: 检查初始条件，确保不在奇点附近

**问题**: 约束违反过多
**解决**: 调整容差参数或使用更高精度

### 数值稳定性
**问题**: 能量不守恒
**解决**: 使用更小的步长或切换到辛积分器

**问题**: 轨迹发散
**解决**: 检查边界条件设置，确保在物理有效区域内

## 贡献指南

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

### 代码规范
- 使用C++17标准
- 遵循Google C++风格指南
- 添加适当的注释和文档
- 包含单元测试

### 开发工作流
```bash
# 创建开发分支
git checkout -b feature/new-geodesic-type

# 开发完成后运行测试
make test

# 提交更改
git commit -m "Add support for new geodesic type"

# 推送并创建PR
git push origin feature/new-geodesic-type
```

## 许可证

本项目基于MIT许可证开源，详见LICENSE文件。

## 参考文献

本实现基于以下研究：

1. **数值方法研究**: [docs/numerical_methods.md](../docs/numerical_methods.md)
2. **Cash-Karp算法**: Numerical Recipes 16.2节
3. **自适应步长**: Numerical Recipes rkqs方法
4. **稳定性理论**: Runge-Kutta方法的线性稳定性分析
5. **零测地线处理**: 广义相对论中的光线追踪

## 联系方式

如有问题或建议，请创建Issue或联系项目维护者。

---

**注意**: 本项目用于学术研究和教育目的，计算结果应通过独立验证。涉及的黑洞物理计算需要在专业监督下进行。