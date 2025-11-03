# C++光线轨迹跟踪引擎

基于广义相对论的黑洞光线轨迹计算引擎，实现光线在史瓦西时空中的零测地线数值积分。

## 项目概述

本项目基于`docs/video_analysis.md`中的参数设计，实现了一个完整的C++光线轨迹跟踪系统，包括：

- ✅ 光线轨迹点计算和存储
- ✅ 引力透镜效应计算
- ✅ 不同入射参数的光线分类（弱偏转、强偏转、捕获）
- ✅ 轨迹数据压缩和优化
- ✅ 可视化数据导出接口

## 物理基础

### 史瓦西黑洞参数
- **质量**: M = 8.54×10³⁶ kg
- **史瓦西半径**: rs = 2GM/c² ≈ 1.27×10¹⁰ m
- **光子球半径**: rph = 3GM/c² ≈ 1.90×10¹⁰ m

### 光线类型分类
1. **弱偏转** (Weak Deflection): 远距离光线，轻微偏转后逃逸
2. **强偏转** (Strong Deflection): 近距离光线，显著偏转
3. **捕获** (Captured): 进入视界的光线
4. **逃逸** (Escaped): 到达逃逸半径的光线

## 核心特性

### 1. 数值积分器
- 欧拉法 (Euler)
- 四阶龙格-库塔 (RK4)
- 跳蛙法 (Leapfrog)

### 2. 自适应步长控制
- 根据距离黑洞的远近动态调整步长
- 在强引力场区域使用更小步长保证精度

### 3. 数据压缩优化
- 空间容差压缩
- 角度容差压缩
- 最大点数限制

### 4. 多格式数据导出
- VTK格式 (ParaView/VisIt兼容)
- CSV格式 (数据分析)
- JSON格式 (批量轨迹统计)

## 依赖项

- C++17 或更高版本
- Eigen3 (线性代数库)
- CMake 3.16 或更高版本
- 线程库 (pthreads)

## 构建说明

### 1. 安装依赖

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install cmake libeigen3-dev build-essential
```

**macOS (使用Homebrew):**
```bash
brew install cmake eigen
```

**Windows:**
```bash
# 使用vcpkg
vcpkg install eigen3
```

### 2. 构建项目

```bash
# 创建构建目录
mkdir build && cd build

# 配置CMake
cmake ..

# 编译
make -j$(nproc)

# 安装 (可选)
make install
```

### 3. 运行示例程序

```bash
# 运行演示程序
./ray_tracker_example
```

## 使用示例

### 基本使用

```cpp
#include "RayTracker.h"

using namespace RayTracker;

// 创建黑洞
BlackHole black_hole(8.54e36); // 质量8.54×10^36 kg

// 创建光线跟踪器
RayTracker tracker(black_hole);

// 设置参数
IntegrationParams params;
params.step_size = 1e-3;
params.max_steps = 10000;
params.escape_radius = 50.0;
tracker.set_integration_params(params);

// 定义初始条件
Vec3 initial_position(0, -30, 0);  // 起始位置
Vec3 initial_direction(0, 1, 0);   // 传播方向

// 跟踪光线
auto trajectory = tracker.trace_ray(initial_position, initial_direction);

// 导出结果
tracker.export_to_vtk("trajectory.vtk", trajectory);
tracker.export_to_csv("trajectory.csv", trajectory);
```

### 批量光线跟踪

```cpp
// 创建多条光线
vector<pair<Vec3, Vec3>> ray_data;

for (int i = -5; i <= 5; ++i) {
    double distance = 20.0 + i * 2.0;
    ray_data.emplace_back(
        Vec3(distance, -30, 0),  // 位置
        Vec3(0, 1, 0)            // 方向
    );
}

// 批量跟踪
auto trajectories = tracker.trace_rays_batch(ray_data);

// 导出批量结果
tracker.export_trajectories_to_json("batch_results.json", trajectories);
tracker.print_statistics(trajectories);
```

### 自定义回调函数

```cpp
// 点级别回调
auto point_callback = [](const RayPoint& point) {
    cout << "λ=" << point.lambda 
         << ", 位置=(" << point.position.x() << ","
         << point.position.y() << "," << point.position.z() << ")" << endl;
};

// 光线类型回调
auto type_callback = [](RayType type, const RayTrajectory& trajectory) {
    switch (type) {
        case RayType::WEAK_DEFLECTION:
            cout << "弱偏转光线" << endl;
            break;
        case RayType::STRONG_DEFLECTION:
            cout << "强偏转光线" << endl;
            break;
        case RayType::CAPTURED:
            cout << "被捕获光线" << endl;
            break;
        case RayType::ESCAPED:
            cout << "逃逸光线" << endl;
            break;
    }
};

// 使用回调
auto trajectory = tracker.trace_ray(position, direction, 
                                  point_callback, type_callback);
```

## 输出文件说明

### VTK文件 (*.vtk)
- 适用于ParaView、VisIt等科学可视化软件
- 包含完整的3D轨迹数据
- 支持线段连接显示

### CSV文件 (*.csv)
- 便于数据分析和处理
- 包含轨迹点的详细信息：
  - λ: 仿射参数
  - x,y,z: 位置坐标
  - vx,vy,vz: 速度分量
  - time: 坐标时间

### JSON文件 (*.json)
- 批量轨迹统计信息
- 包含光线类型、距离、偏转角等元数据
- 适用于结果汇总和分析

## 性能优化

### 1. 步长选择
- **大步长** (1e-2): 快速预览，适合初步分析
- **中步长** (1e-3): 平衡精度和速度
- **小步长** (1e-4): 高精度计算，适合最终结果

### 2. 自适应压缩
```cpp
CompressionParams comp_params;
comp_params.enable_compression = true;
comp_params.spatial_tolerance = 1e-4;    // 空间容差
comp_params.angular_tolerance = 1e-3;    // 角度容差
comp_params.max_points = 5000;           // 最大点数
tracker.set_compression_params(comp_params);
```

### 3. 并行处理
批量光线跟踪天然支持并行化，可以轻松扩展到多线程版本。

## 物理验证

### 1. 关键半径验证
- 史瓦西半径: rs = 2GM/c²
- 光子球半径: rph = 3GM/c² ≈ 1.5 rs

### 2. 偏转角估算
在弱场近似下：α ≈ 4GM/(c²b)
其中b是入射参数。

### 3. 轨迹分类判据
- 捕获: 最近距离 < rs
- 强偏转: 最近距离 < 1.2 rs 或 < rph × 1.1
- 弱偏转: 其他情况

## 示例输出

```
=== 光线轨迹统计信息 ===
总光线数量: 11

光线类型分布:
弱偏转: 7
强偏转: 2
捕获: 0
逃逸: 2

平均统计:
平均轨迹距离: 45.23
平均偏转角: 12.45 度
平均点数: 1247

黑洞参数:
质量: 8.54e+36 kg
史瓦西半径: 1.27e+10 m
光子球半径: 1.90e+10 m
```

## 扩展功能

### 1. 不同黑洞模型
可以扩展支持克尔黑洞（旋转黑洞）、赖斯纳-诺德斯特罗姆黑洞（带电黑洞）等。

### 2. 多层介质
考虑吸积盘、尘埃云等对光线传播的影响。

### 3. GPU加速
通过CUDA或OpenCL实现GPU并行计算。

### 4. 实时可视化
集成OpenGL或Vulkan实现实时3D渲染。

## 故障排除

### 1. 编译错误
- 确保安装了Eigen3: `sudo apt-get install libeigen3-dev`
- 检查C++版本: `g++ --version` (需要C++17)

### 2. 运行时错误
- 验证初始条件：光线不能从黑洞内部开始
- 检查步长设置：过小的步长可能导致数值不稳定

### 3. 性能问题
- 减少最大步数限制
- 启用数据压缩
- 适当增大步长进行初步分析

## 参考资料

1. **视频分析报告**: `docs/video_analysis.md`
2. **史瓦西度规**: Schwarzschild metric
3. **零测地线方程**: Null geodesic equations
4. **克里斯托费尔符号**: Christoffel symbols for Schwarzschild metric

## 许可证

本项目基于学术研究目的创建，遵循MIT许可证。

## 贡献

欢迎提交bug报告、功能请求或代码改进！

---

**注意**: 本项目仅用于科学计算和教育目的。如需用于实际天体物理研究，请验证物理模型的准确性和适用性。