# 快速入门指南

欢迎使用黑洞模拟系统！本指南将在10分钟内带您了解系统的主要功能。

## 🎯 目标

完成本指南后，您将能够：
- 运行基础黑洞可视化
- 进行光线轨迹分析
- 调整黑洞参数
- 导出结果

## 📦 准备

确保您已完成系统安装。如果还没有安装，请先查看[安装指南](installation.md)。

## 🚀 第一步：Hello Black Hole

让我们从最简单的例子开始：

### Python版本

```python
# 导入必要的模块
from blackhole_3d_renderer import BlackHole3DRenderer
from black_hole_physics import BlackHolePhysics

# 1. 创建黑洞物理计算器
physics = BlackHolePhysics()

# 2. 获取黑洞信息
info = physics.get_black_hole_info('educational')  # 教学用1太阳质量黑洞
print(f"黑洞质量: {info['mass_solar']} M☉")
print(f"史瓦西半径: {info['schwarzschild_radius_m']:.2e} m")
print(f"霍金温度: {info['hawking_temperature_K']:.2e} K")

# 3. 创建3D渲染器
renderer = BlackHole3DRenderer()

# 4. 渲染黑洞
renderer.render_black_hole()
renderer.show()
```

运行上述代码，您将看到：
- 黑色球体代表事件视界
- 彩色圆环代表吸积盘
- 弯曲的线条代表光线轨迹

### C++版本

```cpp
#include "RayTracker.h"
#include <iostream>

using namespace RayTracker;

int main() {
    // 1. 创建1太阳质量的黑洞
    BlackHole black_hole(1.988e30);  // 太阳质量
    
    // 2. 创建光线追踪器
    RayTracker tracker(black_hole);
    
    // 3. 定义初始光线
    Vec3 initial_position(0, -20, 0);  // 起始位置
    Vec3 initial_direction(0, 1, 0);   // 传播方向
    
    // 4. 追踪光线
    auto trajectory = tracker.trace_ray(initial_position, initial_direction);
    
    // 5. 输出结果
    std::cout << "光线轨迹点数量: " << trajectory.points.size() << std::endl;
    
    // 6. 导出为VTK文件 (可用ParaView查看)
    tracker.export_to_vtk("simple_ray.vtk", trajectory);
    
    return 0;
}
```

编译并运行：
```bash
cd ray_tracker
./ray_tracker_example
```

## 🔍 第二步：光线轨迹分析

让我们分析光线在黑洞附近的弯曲：

### Python光线追踪

```python
from light_ray_tracer import LightRayTracer
import matplotlib.pyplot as plt
import numpy as np

# 创建光线追踪器
tracer = LightRayTracer(mass=1.0)  # 1太阳质量

# 追踪多条光线
rays_data = tracer.trace_multiple_rays(
    num_rays=20,    # 光线数量
    ray_radius=10.0  # 光线起始半径
)

# 分析结果
analysis = tracer.analyze_lensing_effects(rays_data)
print("光线类型统计:")
for ray_type, count in analysis.items():
    print(f"  {ray_type}: {count} 条")

# 可视化光线轨迹
plt.figure(figsize=(10, 8))

# 绘制黑洞 (事件视界)
theta = np.linspace(0, 2*np.pi, 100)
r_s = 2.95e3  # 1太阳质量的史瓦西半径 (归一化)
x_hole = r_s * np.cos(theta)
y_hole = r_s * np.sin(theta)
plt.fill(x_hole, y_hole, 'black', label='事件视界')

# 绘制光线轨迹
for i, ray in enumerate(rays_data):
    positions = ray['positions']
    if len(positions) > 1:
        x_coords = [p[0] for p in positions]
        y_coords = [p[1] for p in positions]
        color = 'red' if ray['type'] == 'CAPTURED' else 'blue'
        alpha = 0.7 if ray['type'] == 'CAPTURED' else 0.5
        plt.plot(x_coords, y_coords, color=color, alpha=alpha, linewidth=1)

plt.xlabel('X坐标')
plt.ylabel('Y坐标')
plt.title('光线轨迹分析')
plt.axis('equal')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

### 结果解释

您将看到三种类型的光线：
- **蓝色光线**: 偏转但不捕获
- **红色光线**: 被黑洞捕获
- **黑色区域**: 事件视界

## 🎛️ 第三步：交互式控制

启动交互式界面：

```python
from blackhole_3d_renderer import BlackHole3DRenderer

# 创建渲染器
renderer = BlackHole3DRenderer()

# 配置黑洞参数
renderer.set_black_hole_mass(1.0)  # 1太阳质量
renderer.set_num_rays(50)          # 50条光线
renderer.set_accretion_disk_enabled(True)  # 启用吸积盘

# 启动交互式界面
renderer.run_interactive()
```

### 交互式控件说明

#### 键盘快捷键
- `空格键`: 播放/暂停动画
- `r`: 重置参数
- `s`: 保存当前图像
- `↑/↓/←/→`: 旋转视角
- `+ / -`: 缩放视图

#### 控制面板
- **质量滑块**: 调整黑洞质量 (0.1 - 1000 M☉)
- **光线数量**: 调整光线轨迹数量 (10 - 200)
- **时间步长**: 调整计算精度 (50 - 500)
- **显示选项**: 控制各组件的显示/隐藏

## 📊 第四步：物理参数探索

```python
from black_hole_physics import BlackHolePhysics

physics = BlackHolePhysics()

# 定义不同质量的黑洞 (太阳质量单位)
black_holes = [
    ('sagittarius_a', '人马座A*'),
    ('m87', 'M87*'),
    ('cygnus_x1', '天鹅座X-1'),
    ('educational', '教学用黑洞')
]

print("=" * 60)
print("黑洞物理参数对比")
print("=" * 60)

for bh_id, name in black_holes:
    info = physics.get_black_hole_info(bh_id)
    print(f"\n{name} ({bh_id}):")
    print(f"  质量: {info['mass_solar']:.2e} M☉")
    print(f"  史瓦西半径: {info['schwarzschild_radius_m']:.2e} m")
    print(f"  光子球半径: {info['photon_sphere_radius_m']:.2e} m")
    print(f"  最内稳定轨道: {info['isco_radius_m']:.2e} m")
    print(f"  霍金温度: {info['hawking_temperature_K']:.2e} K")
    print(f"  蒸发时间: {info['evaporation_time_s']:.2e} s")
```

## 💾 第五步：结果导出

### 导出图像

```python
renderer = BlackHole3DRenderer()
renderer.render_black_hole()

# 导出多种格式
renderer.save_image('blackhole_render.png', dpi=300)
renderer.save_vector('blackhole_render.svg')
renderer.save_pdf('blackhole_render.pdf')
```

### 导出数据

```python
from export_manager import ExportManager

export_manager = ExportManager()

# 导出光线轨迹数据
rays_data = tracer.trace_multiple_rays(num_rays=10)
export_manager.export_rays_json('rays_data.json', rays_data)
export_manager.export_rays_csv('rays_data.csv', rays_data)

# 生成综合报告
export_manager.generate_comprehensive_report(
    black_hole_info=info,
    rays_data=rays_data,
    output_file='simulation_report.html'
)
```

## 🎮 第六步：综合演示

运行完整演示：

### Python综合演示

```python
from main import BlackHoleVisualizationSuite

# 创建可视化套件
suite = BlackHoleVisualizationSuite()

# 运行综合演示
results = suite.run_comprehensive_demo()

# 输出结果摘要
print("演示完成！生成的文件:")
for filename in results['output_files']:
    print(f"  - {filename}")
```

### 命令行运行

```bash
# 基础模式
python main.py --mode basic --mass 2.0

# 交互式模式
python main.py --mode interactive --mass 1.0

# 光线分析
python main.py --mode rays --mass 4.3e6 --num-rays 100

# 物理比较
python main.py --mode physics

# 立体视图
python main.py --mode stereo --mass 1.0

# 导出模式
python main.py --mode export --black-hole-type sagittarius_a

# 综合演示
python main.py --mode demo
```

## ⚡ 性能优化技巧

### 提升计算速度

```python
# 1. 减少光线数量 (快速预览)
tracer = LightRayTracer(mass=1.0)
rays_data = tracer.trace_multiple_rays(num_rays=10, ray_radius=5.0)  # 而不是50

# 2. 使用较低精度 (快速计算)
renderer = BlackHole3DRenderer()
renderer.set_render_quality('low')  # 'low', 'medium', 'high'

# 3. 启用数据压缩 (节省内存)
renderer.set_data_compression(True, max_points=1000)
```

### 提升可视化质量

```python
# 1. 提高分辨率
renderer.set_figure_size(16, 12)  # 更大的画布
renderer.set_dpi(300)              # 更高的DPI

# 2. 启用抗锯齿
renderer.set_antialiasing(True)

# 3. 添加更多细节
renderer.set_enhanced_details(True)
```

## 🔧 常见问题快速解决

### 问题1: 图像不显示
```python
# 添加这行代码
import matplotlib
matplotlib.use('TkAgg')  # 或 'Qt5Agg'
```

### 问题2: 计算太慢
```python
# 减少参数
tracer.trace_multiple_rays(num_rays=5)  # 而不是50或100
```

### 问题3: 内存不足
```python
# 启用数据压缩
renderer.set_data_compression(True)
renderer.set_max_points(500)  # 限制最大点数
```

## 📚 下一步学习

完成快速入门后，建议您：

1. **[详细教程](tutorials.md)** - 学习高级功能
2. **[Python API参考](api_python.md)** - 了解所有函数
3. **[物理原理](physics_theory.md)** - 理解理论背景
4. **[高级用法](advanced_usage.md)** - 掌握专业技巧

## 🎯 今日挑战

尝试完成以下任务：

1. ✅ 运行基础黑洞可视化
2. ✅ 分析50条光线轨迹
3. ✅ 比较不同质量黑洞的参数
4. ✅ 生成高分辨率图像
5. ✅ 导出完整分析报告

完成挑战后，您就掌握了黑洞模拟系统的核心功能！

---

*快速入门指南最后更新: 2025年10月30日*