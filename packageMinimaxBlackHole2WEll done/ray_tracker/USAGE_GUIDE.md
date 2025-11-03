# C++光线轨迹跟踪引擎使用指南

## 项目概述

本项目基于 `docs/video_analysis.md` 中的参数设计，实现了一个完整的C++光线轨迹跟踪系统。引擎能够模拟光线在史瓦西黑洞周围的传播轨迹，包括弱偏转、强偏转、捕获和逃逸等不同类型的光线行为。

## 核心功能特性

### 1. 光线轨迹点计算和存储
- 高精度数值积分（欧拉法、RK4、跳蛙法）
- 自适应步长控制
- 完整的轨迹点序列存储

### 2. 引力透镜效应计算
- 基于广义相对论零测地线方程
- 史瓦西时空几何
- 精确的克里斯托费尔符号计算

### 3. 光线分类系统
- **弱偏转** (Weak Deflection): 远距离光线，轻微偏转
- **强偏转** (Strong Deflection): 近距离光线，显著偏转
- **捕获** (Captured): 进入视界的光线
- **逃逸** (Escaped): 到达逃逸半径的光线

### 4. 数据压缩和优化
- 空间容差压缩
- 角度容差压缩
- 最大点数限制
- 自适应压缩算法

### 5. 可视化数据导出
- VTK格式 (ParaView/VisIt兼容)
- CSV格式 (数据分析和处理)
- JSON格式 (批量轨迹统计)
- 多线程批量处理支持

## 物理参数基准

根据文档分析，项目使用以下物理参数：

```
黑洞质量:     M = 8.54 × 10³⁶ kg
史瓦西半径:   rs = 2GM/c² ≈ 1.27 × 10¹⁰ m
光子球半径:   rph = 3GM/c² ≈ 1.90 × 10¹⁰ m
万有引力常数: G = 6.67430 × 10⁻¹¹ m³·kg⁻¹·s⁻²
光速:         c = 299792458 m·s⁻¹
```

## 快速开始

### 1. 构建项目

```bash
# 使用构建脚本
./build.sh

# 或手动构建
mkdir build && cd build
cmake ..
make -j$(nproc)
```

### 2. 运行示例

```bash
# 使用运行脚本
./run_example.sh

# 或直接运行
cd build && ./ray_tracker_example
```

### 3. 运行测试

```bash
cd build
make test
./ray_tracker_test
```

## 使用示例

### 基本光线跟踪

```cpp
#include "RayTracker.h"

using namespace RayTracker;

int main() {
    // 创建黑洞参数
    BlackHole black_hole(8.54e36);
    
    // 创建光线跟踪器
    RayTracker tracker(black_hole);
    
    // 设置积分参数
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 10000;
    params.escape_radius = 50.0;
    tracker.set_integration_params(params);
    
    // 定义初始条件
    Vec3 initial_position(0, -30, 0);  // 从下方30单位处开始
    Vec3 initial_direction(0, 1, 0);   // 向上传播
    
    // 跟踪光线
    auto trajectory = tracker.trace_ray(initial_position, initial_direction);
    
    // 导出结果
    tracker.export_to_vtk("trajectory.vtk", trajectory);
    tracker.export_to_csv("trajectory.csv", trajectory);
    
    // 打印统计信息
    cout << "光线类型: " << (int)trajectory.type << endl;
    cout << "轨迹点数: " << trajectory.point_count() << endl;
    cout << "最大偏转角: " << trajectory.max_deflection_angle << "°" << endl;
    cout << "最近距离: " << trajectory.closest_approach << endl;
    
    return 0;
}
```

### 批量光线跟踪

```cpp
// 创建多条不同入射参数的光线
vector<pair<Vec3, Vec3>> ray_data;

// 不同距离的平行光线
for (int i = -5; i <= 5; ++i) {
    double distance = 20.0 + i * 2.0;
    ray_data.emplace_back(
        Vec3(distance, -30, 0),  // 起始位置
        Vec3(0, 1, 0)            // 传播方向
    );
}

// 批量跟踪
auto trajectories = tracker.trace_rays_batch(ray_data);

// 导出批量结果
tracker.export_trajectories_to_json("batch_results.json", trajectories);

// 打印统计信息
tracker.print_statistics(trajectories);
```

### 使用回调函数

```cpp
// 点级别回调
auto point_callback = [](const RayPoint& point) {
    static int counter = 0;
    if (counter % 100 == 0) {
        cout << "点 " << counter << ": λ=" << point.lambda 
             << ", 位置=(" << point.position.x() << "," 
             << point.position.y() << "," << point.position.z() << ")" << endl;
    }
    counter++;
};

// 光线类型回调
auto type_callback = [](RayType type, const RayTrajectory& trajectory) {
    string type_name;
    switch (type) {
        case RayType::WEAK_DEFLECTION:
            type_name = "弱偏转";
            break;
        case RayType::STRONG_DEFLECTION:
            type_name = "强偏转";
            break;
        case RayType::CAPTURED:
            type_name = "捕获";
            break;
        case RayType::ESCAPED:
            type_name = "逃逸";
            break;
    }
    cout << "光线类型: " << type_name << endl;
};

// 使用回调
auto trajectory = tracker.trace_ray(position, direction, 
                                  point_callback, type_callback);
```

## 输出文件格式

### VTK文件 (*.vtk)
适用于科学可视化软件：
- **ParaView**: 专业的科学数据可视化工具
- **VisIt**: 科学计算可视化工具
- **Mayavi**: Python科学可视化库

**文件结构**:
```
# vtk DataFile Version 3.0
Ray Trajectory Data
ASCII
DATASET POLYDATA
POINTS 1247 float
x1 y1 z1
x2 y2 z2
...
LINES 1246 3738
2 0 1
2 1 2
...
```

### CSV文件 (*.csv)
便于数据分析和处理：
```csv
lambda,x,y,z,vx,vy,vz,time
0.000000,0.000000,-30.000000,0.000000,0.000000,1.000000,0.000000,0.000000
0.001000,0.000000,-29.999000,0.000000,0.000000,1.000000,0.000000,0.001000
...
```

### JSON文件 (*.json)
批量轨迹统计信息：
```json
{
  "metadata": {
    "total_rays": 11,
    "black_hole_mass": 8.54e+36,
    "schwarzschild_radius": 1.27e+10,
    "photon_sphere": 1.90e+10
  },
  "trajectories": [
    {
      "id": 0,
      "type": "1",
      "points": 1247,
      "total_distance": 45.23,
      "max_deflection_angle": 12.45,
      "closest_approach": 25.67,
      "impact_parameter": 30.00,
      "is_captured": false,
      "escaped": true
    }
  ]
}
```

## 性能优化

### 1. 积分步长选择
- **大步长** (1e-2): 快速预览，适合初步探索
- **中步长** (1e-3): 平衡精度和速度，推荐默认
- **小步长** (1e-4): 高精度计算，适合最终结果

### 2. 自适应步长控制
引擎会根据距离黑洞的远近自动调整步长：
- 靠近黑洞时使用小步长保证精度
- 远距离时使用大步长提高效率

### 3. 数据压缩优化
```cpp
CompressionParams comp_params;
comp_params.enable_compression = true;
comp_params.spatial_tolerance = 1e-4;    // 空间容差
comp_params.angular_tolerance = 1e-3;    // 角度容差
comp_params.max_points = 5000;           // 最大点数限制
tracker.set_compression_params(comp_params);
```

### 4. 批量处理
- 天然支持并行处理
- 内存使用优化
- 共享计算结果

## 可视化示例

### ParaView可视化步骤
1. 打开ParaView
2. File → Open → 选择 *.vtk 文件
3. 在Pipeline Browser中选择数据
4. Apply按钮应用过滤器
5. 使用3D视图查看轨迹

### Python数据处理示例
```python
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 读取CSV数据
df = pd.read_csv('trajectory.csv')

# 绘制轨迹
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111)

# 3D轨迹投影到2D
ax.plot(df['x'], df['y'], 'b-', linewidth=2, label='光线轨迹')

# 标记黑洞位置
ax.plot(0, 0, 'ko', markersize=10, label='黑洞')

# 设置坐标轴
ax.set_xlabel('X坐标')
ax.set_ylabel('Y坐标')
ax.set_title('光线轨迹可视化')
ax.legend()
ax.grid(True, alpha=0.3)
ax.axis('equal')

plt.show()
```

## 物理验证

### 1. 关键半径验证
引擎会自动验证物理参数的合理性：
- 史瓦西半径 rs = 2GM/c²
- 光子球半径 rph = 3GM/c² ≈ 1.5 rs

### 2. 轨迹类型验证
根据入射参数和最近距离自动分类光线类型：
- 捕获: 最近距离 < rs
- 强偏转: 最近距离 < 1.2 rs 或 < rph × 1.1
- 弱偏转: 其他情况

### 3. 偏转角验证
在弱场近似下：α ≈ 4GM/(c²b)
其中b是入射参数。

## 扩展功能

### 1. 不同积分器
```cpp
// 欧拉法（快速但精度低）
tracker.set_integrator_type(IntegratorType::EULER);

// 四阶龙格-库塔（推荐，精度高）
tracker.set_integrator_type(IntegratorType::RK4);

// 跳蛙法（可逆，适合长时间积分）
tracker.set_integrator_type(IntegratorType::LEAPFROG);
```

### 2. 可视化数据生成
```cpp
// 生成引力透镜网格
auto lensing_grid = Visualization::generate_lensing_grid(40.0, 50);

// 生成黑洞阴影
auto shadow = Visualization::generate_black_hole_shadow(black_hole, 100);
```

### 3. 统计分析
```cpp
// 批量轨迹统计
tracker.print_statistics(trajectories);

// 输出示例:
/*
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
*/
```

## 故障排除

### 常见问题

**Q: 编译时找不到Eigen3**
```bash
# Ubuntu/Debian
sudo apt-get install libeigen3-dev

# macOS  
brew install eigen

# 使用vcpkg (Windows)
vcpkg install eigen3
```

**Q: 程序运行时崩溃**
- 检查初始位置是否在黑洞内部
- 验证步长设置（过小可能导致数值不稳定）
- 增加最大步数限制

**Q: 计算时间过长**
- 增加积分步长
- 启用数据压缩
- 减少最大步数限制

**Q: 轨迹看起来不合理**
- 减小积分步长提高精度
- 检查物理参数设置
- 验证初始条件

### 调试技巧

1. **启用详细输出**：
   ```cpp
   auto point_callback = [](const RayPoint& point) {
       cout << "Debug: λ=" << point.lambda 
            << ", 位置=(" << point.position.x() << "," 
            << point.position.y() << "," << point.position.z() << ")" << endl;
   };
   ```

2. **检查收敛性**：
   ```cpp
   // 监控偏转角变化
   cout << "当前偏转角: " << trajectory.max_deflection_angle << "°" << endl;
   ```

3. **验证物理参数**：
   ```cpp
   BlackHole bh(8.54e36);
   cout << "验证参数:" << endl;
   cout << "史瓦西半径: " << bh.radius_s << endl;
   cout << "光子球半径: " << bh.photon_sphere << endl;
   ```

## 参考资料

1. **视频分析报告**: `docs/video_analysis.md` - 详细的光线弯曲与引力透镜效应分析
2. **广义相对论基础**: 史瓦西度规和零测地线方程
3. **数值计算方法**: 数值积分技术和稳定性分析
4. **科学可视化**: ParaView、VisIt等工具使用指南

## 许可证

本项目基于MIT许可证开源，遵循学术研究最佳实践。

---

**注意**: 本引擎仅用于科学计算和教育目的。如需用于实际天体物理研究，请验证物理模型的准确性和适用性。