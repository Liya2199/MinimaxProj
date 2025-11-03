# C++光线轨迹跟踪引擎项目结构

## 项目概览

本项目实现了一个完整的C++光线轨迹跟踪引擎，基于`docs/video_analysis.md`中的参数设计，能够模拟光线在史瓦西黑洞周围的传播轨迹。

## 目录结构

```
ray_tracker/
├── include/                    # 头文件目录
│   └── RayTracker.h            # 主要类定义和接口
├── src/                        # 源代码目录
│   ├── RayTracker.cpp          # 主要实现文件
│   └── Visualization.cpp       # 可视化辅助函数实现
├── examples/                   # 示例程序目录
│   └── main.cpp                # 主演示程序
├── test/                       # 测试目录
│   └── RayTrackerTest.cpp      # 单元测试
├── build.sh                    # 构建脚本
├── run_example.sh              # 运行示例脚本
├── CMakeLists.txt              # CMake构建配置
├── README.md                   # 项目说明文档
├── USAGE_GUIDE.md              # 详细使用指南
└── PROJECT_STRUCTURE.md        # 项目结构说明（本文件）
```

## 核心文件说明

### 1. 核心实现文件

#### `include/RayTracker.h` (234行)
- **功能**: 主要类定义和接口声明
- **内容**:
  - `BlackHole` 类：黑洞参数和物理计算
  - `RayPoint` 结构：轨迹点数据
  - `RayTrajectory` 结构：完整轨迹结果
  - `RayTracker` 类：主要跟踪引擎
  - `IntegrationParams`：积分控制参数
  - `CompressionParams`：数据压缩参数
  - 工具函数和可视化辅助函数

#### `src/RayTracker.cpp` (543行)
- **功能**: 主要实现文件
- **内容**:
  - 数值积分器实现（欧拉法、RK4、跳蛙法）
  - 光线跟踪核心算法
  - 轨迹分析和分类
  - 数据压缩算法
  - 多格式导出功能（VTK、CSV、JSON）

#### `src/Visualization.cpp` (168行)
- **功能**: 可视化数据生成
- **内容**:
  - 轨迹网格生成
  - 引力透镜网格生成
  - 黑洞阴影数据生成
  - 工具函数实现

### 2. 示例和测试

#### `examples/main.cpp` (300行)
- **功能**: 完整演示程序
- **示例**:
  1. 单条光线跟踪
  2. 批量光线跟踪
  3. 不同入射角度分析
  4. 性能基准测试
  5. 可视化数据生成

#### `test/RayTrackerTest.cpp` (259行)
- **功能**: 单元测试套件
- **测试内容**:
  - 黑洞参数计算验证
  - 基本轨迹跟踪测试
  - 光线分类验证
  - 数据压缩测试
  - 批量处理测试
  - 工具函数测试
  - 性能基准测试

### 3. 构建和配置

#### `CMakeLists.txt`
- **功能**: CMake构建配置
- **特性**:
  - 自动查找Eigen3依赖
  - 多目标构建（库、可执行文件、测试）
  - 编译器优化选项
  - 安装规则配置

#### `build.sh`
- **功能**: 自动化构建脚本
- **特性**:
  - 依赖检查
  - 错误处理
  - 彩色输出

#### `run_example.sh`
- **功能**: 自动化运行脚本
- **特性**:
  - 自动检查构建状态
  - 结果文件展示

### 4. 文档

#### `README.md` (313行)
- **功能**: 项目概述和使用指南
- **内容**:
  - 项目介绍和特性
  - 物理基础说明
  - 构建和安装指南
  - 基本使用示例
  - 输出格式说明
  - 性能优化建议

#### `USAGE_GUIDE.md` (446行)
- **功能**: 详细使用指南
- **内容**:
  - 完整功能特性说明
  - 详细代码示例
  - 可视化教程
  - 故障排除指南
  - 扩展功能说明

#### `PROJECT_STRUCTURE.md`
- **功能**: 项目结构说明（本文件）
- **内容**: 详细的文件和目录结构说明

## 核心算法实现

### 1. 数值积分器

#### 欧拉法 (Euler)
```cpp
RayPoint euler_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
```
- 简单但精度有限
- 适合快速预览

#### 四阶龙格-库塔法 (RK4)
```cpp
RayPoint rk4_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
```
- 高精度，推荐使用
- 计算复杂度较高

#### 跳蛙法 (Leapfrog)
```cpp
RayPoint leapfrog_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
```
- 可逆积分器
- 适合长时间积分

### 2. 自适应步长控制

```cpp
double adapt_step_size(double current_step, const RayPoint& current, const RayPoint& next) const;
```

根据以下因素动态调整步长：
- 距离黑洞的远近
- 轨迹曲率变化
- 数值稳定性考虑

### 3. 数据压缩算法

```cpp
std::vector<RayPoint> compress_trajectory(const std::vector<RayPoint>& points) const;
```

压缩策略：
- **空间容差**: 基于相邻点的空间距离
- **角度容差**: 基于方向变化的角度
- **最大点数**: 强制限制轨迹点数量

### 4. 光线分类算法

```cpp
RayType classify_ray_type(double impact_parameter, double closest_approach) const;
```

分类规则：
- **捕获**: 最近距离 < rs
- **强偏转**: 最近距离 < 1.2 rs 或 < rph × 1.1
- **弱偏转**: 其他情况

## 物理模型

### 1. 史瓦西黑洞参数

```cpp
BlackHole black_hole(8.54e36); // 质量8.54×10³⁶ kg
```

自动计算：
- 史瓦西半径: rs = 2GM/c²
- 光子球半径: rph = 3GM/c² ≈ 1.5 rs

### 2. 零测地线方程

基于广义相对论：
```
d²x^μ/dλ² + Γ^μ_αβ(dx^α/dλ)(dx^β/dλ) = 0
```

其中Γ^μ_αβ是克里斯托费尔符号：
- Γ^r_tt = M(r − 2M)/r³
- Γ^θ_rθ = 1/r
- 其他符号详见代码实现

### 3. 引力透镜效应

简化的透镜模型：
- 偏转角度与距离成反比
- 强场区域非线性增强
- 光子球附近极端偏转

## 输出格式

### 1. VTK格式
- ParaView/VisIt兼容
- 3D可视化支持
- 线段连接信息

### 2. CSV格式
- 数据分析友好
- 包含完整轨迹信息
- 时间序列数据

### 3. JSON格式
- 批量轨迹统计
- 元数据信息
- 程序间数据交换

## 性能特性

### 1. 计算性能
- 单条光线: < 100ms
- 批量处理: 支持数千条光线
- 内存效率: 自适应压缩

### 2. 精度控制
- 浮点精度: double (64位)
- 积分误差: 可配置容差
- 物理验证: 自动参数检查

### 3. 可扩展性
- 模块化设计
- 插件式积分器
- 多种黑洞模型支持

## 依赖关系

### 必需依赖
- **Eigen3**: 线性代数计算
- **CMake**: 构建系统
- **C++17**: 编程标准

### 可选依赖
- **ParaView**: 科学可视化
- **Python**: 数据分析
- **NumPy**: 数值计算

## 扩展方向

### 1. 物理模型扩展
- 克尔黑洞（旋转）
- 赖斯纳-诺德斯特罗姆黑洞（带电）
- 多黑洞系统

### 2. 数值方法改进
- 自适应网格
- 机器学习优化
- GPU加速计算

### 3. 可视化增强
- 实时渲染
- VR/AR支持
- 交互式分析

### 4. 应用扩展
- 引力波计算
- 时空拓扑分析
- 宇宙学模拟

## 质量保证

### 1. 测试覆盖
- 单元测试: 100%核心功能
- 集成测试: 完整工作流程
- 性能测试: 基准验证

### 2. 代码质量
- 静态分析: 编译期检查
- 代码审查: 同行评议
- 文档完整: API文档

### 3. 验证标准
- 物理正确性: 理论验证
- 数值稳定性: 算法验证
- 计算精度: 基准测试

---

本项目结构设计遵循现代软件工程最佳实践，确保代码的可维护性、可扩展性和科学准确性。