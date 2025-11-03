# Python API 参考手册

本手册详细介绍了黑洞模拟系统Python版本的所有类和函数。

## 📋 目录

- [核心模块](#核心模块)
- [3D渲染器](#3d渲染器)
- [光线追踪器](#光线追踪器)
- [物理计算](#物理计算)
- [交互式控制](#交互式控制)
- [导出管理](#导出管理)
- [示例代码](#示例代码)

## 核心模块

### BlackHole3DRenderer

黑洞3D渲染器是系统的核心可视化组件。

```python
class BlackHole3DRenderer:
    """黑洞3D可视化渲染器"""
```

#### 构造函数

```python
def __init__(self, mass=1.0, black_hole_type='educational'):
    """
    初始化3D渲染器
    
    参数:
        mass (float): 黑洞质量 (太阳质量单位)
        black_hole_type (str): 黑洞类型预设
            - 'educational': 教学用 (1 M☉)
            - 'sagittarius_a': 人马座A* (4.3×10⁶ M☉)
            - 'm87': M87* (6.5×10⁹ M☉)
            - 'cygnus_x1': 天鹅座X-1 (21.2 M☉)
            - 'custom': 自定义质量
    """
```

#### 主要方法

##### 渲染控制

```python
def render_black_hole(self, show_accretion_disk=True, show_light_rays=True):
    """
    渲染黑洞3D模型
    
    参数:
        show_accretion_disk (bool): 是否显示吸积盘
        show_light_rays (bool): 是否显示光线轨迹
    
    返回:
        matplotlib.figure.Figure: 图像对象
    """
```

```python
def run_interactive(self):
    """
    启动交互式控制界面
    
    提供:
    - 质量调整滑块
    - 光线数量控制
    - 视角旋转控制
    - 键盘快捷键支持
    
    返回:
        None
    """
```

##### 参数设置

```python
def set_black_hole_mass(self, mass):
    """
    设置黑洞质量
    
    参数:
        mass (float): 质量 (太阳质量单位)
    
    异常:
        ValueError: 质量必须为正数
    """
```

```python
def set_num_rays(self, num_rays):
    """
    设置光线轨迹数量
    
    参数:
        num_rays (int): 光线数量 (10-200)
    
    异常:
        ValueError: 光线数量超出范围
    """
```

```python
def set_render_quality(self, quality):
    """
    设置渲染质量
    
    参数:
        quality (str): 质量级别
            - 'low': 快速预览
            - 'medium': 平衡质量与速度
            - 'high': 最高质量
    
    异常:
        ValueError: 无效的质量级别
    """
```

##### 可视化控制

```python
def set_camera_angle(self, elevation=30, azimuth=45):
    """
    设置摄像机角度
    
    参数:
        elevation (float): 仰角 (0-90度)
        azimuth (float): 方位角 (0-360度)
    """
```

```python
def set_color_scheme(self, scheme):
    """
    设置颜色方案
    
    参数:
        scheme (str): 颜色方案
            - 'default': 默认颜色
            - 'scientific': 科学可视化配色
            - 'dark': 暗色主题
            - 'bright': 亮色主题
    """
```

```python
def add_animation(self, duration=5.0, fps=30):
    """
    添加旋转动画
    
    参数:
        duration (float): 动画持续时间 (秒)
        fps (int): 帧率
    
    返回:
        matplotlib.animation.FuncAnimation: 动画对象
    """
```

##### 图像导出

```python
def save_image(self, filename, dpi=300, bbox_inches='tight'):
    """
    保存图像为位图格式
    
    参数:
        filename (str): 输出文件名
        dpi (int): 分辨率
        bbox_inches (str): 边界框设置
    
    支持格式: PNG, JPG, PDF (通过文件扩展名自动识别)
    """
```

```python
def save_vector(self, filename):
    """
    保存矢量图形
    
    参数:
        filename (str): 输出文件名
    
    支持格式: SVG, EPS
    """
```

```python
def create_stereo_view(self, eye_separation=0.06):
    """
    创建立体视图
    
    参数:
        eye_separation (float): 眼距 (默认6cm)
    
    返回:
        tuple: (左眼图像, 右眼图像)
    """
```

#### 事件处理

```python
def on_key_press(self, event):
    """
    键盘按键事件处理
    
    快捷键:
        ' ': 播放/暂停动画
        'r': 重置参数
        's': 保存图像
        'q': 退出
    
    参数:
        event: matplotlib键盘事件对象
    """
```

```python
def on_mouse_click(self, event):
    """
    鼠标点击事件处理
    
    参数:
        event: matplotlib鼠标事件对象
    """
```

## 光线追踪器

### LightRayTracer

光线轨迹计算引擎。

```python
class LightRayTracer:
    """黑洞光线轨迹追踪器"""
```

#### 构造函数

```python
def __init__(self, mass=1.0, integration_method='RK4'):
    """
    初始化光线追踪器
    
    参数:
        mass (float): 黑洞质量 (太阳质量单位)
        integration_method (str): 数值积分方法
            - 'Euler': 欧拉法 (快速但精度低)
            - 'RK4': 四阶龙格-库塔 (推荐)
            - 'Leapfrog': 跳蛙法 (保持能量守恒)
    """
```

#### 核心方法

##### 单光线追踪

```python
def trace_ray(self, initial_position, initial_direction, max_steps=10000):
    """
    追踪单条光线轨迹
    
    参数:
        initial_position (tuple): 起始位置 (x, y, z)
        initial_direction (tuple): 传播方向 (dx, dy, dz)
        max_steps (int): 最大步数
    
    返回:
        dict: 包含轨迹信息的字典
            - 'positions': 轨迹点列表
            - 'directions': 方向列表
            - 'type': 光线类型
            - 'impact_parameter': 冲击参数
            - 'deflection_angle': 偏折角
    """
```

##### 多光线批量追踪

```python
def trace_multiple_rays(self, num_rays=50, ray_radius=10.0, azimuthal_angle=0):
    """
    批量追踪多条光线
    
    参数:
        num_rays (int): 光线数量
        ray_radius (float): 光线起始半径
        azimuthal_angle (float): 方位角 (弧度)
    
    返回:
        list: 光线轨迹字典列表
    """
```

##### 分析方法

```python
def analyze_lensing_effects(self, rays_data):
    """
    分析引力透镜效应
    
    参数:
        rays_data (list): 光线轨迹数据
    
    返回:
        dict: 分析结果
            - 'weak_deflection': 弱偏转光线数量
            - 'strong_deflection': 强偏转光线数量
            - 'captured': 被捕获光线数量
            - 'escaped': 逃逸光线数量
            - 'average_deflection': 平均偏折角
            - 'critical_parameter': 临界冲击参数
    """
```

#### 高级方法

```python
def calculate_photon_sphere(self, mass):
    """
    计算光子球半径
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: 光子球半径 (米)
    """
```

```python
def find_critical_rays(self, mass, tolerance=1e-6):
    """
    寻找临界光线 (近光子球轨道)
    
    参数:
        mass (float): 黑洞质量
        tolerance (float): 容差
    
    返回:
        dict: 临界光线信息
    """
```

```python
def calculate_deflection_angle(self, initial_direction, final_direction):
    """
    计算光线偏折角
    
    参数:
        initial_direction (tuple): 初始方向
        final_direction (tuple): 最终方向
    
    返回:
        float: 偏折角 (弧度)
    """
```

## 物理计算

### BlackHolePhysics

黑洞物理参数计算库。

```python
class BlackHolePhysics:
    """黑洞物理参数计算器"""
```

#### 预设黑洞

```python
BLACK_HOLE_CONFIGS = {
    'educational': {
        'mass': 1.0,  # M☉
        'distance': None,
        'description': '教学用1太阳质量黑洞',
        'characteristics': '标准参考黑洞，适合基础教学'
    },
    'sagittarius_a': {
        'mass': 4.3e6,
        'distance': '8.3 kpc',
        'description': '银河系中心黑洞',
        'characteristics': '已知最近的超大质量黑洞'
    },
    'm87': {
        'mass': 6.5e9,
        'distance': '16.4 Mpc',
        'description': '室女座星系团中心黑洞',
        'characteristics': '首个被直接成像的黑洞'
    },
    'cygnus_x1': {
        'mass': 21.2,
        'distance': '2.2 kpc',
        'description': '第一个被确认的恒星质量黑洞',
        'characteristics': 'X射线双星系统'
    }
}
```

#### 计算方法

##### 基本参数

```python
def calculate_schwarzschild_radius(self, mass):
    """
    计算史瓦西半径
    
    r_s = 2GM/c²
    
    参数:
        mass (float): 黑洞质量 (太阳质量单位)
    
    返回:
        float: 史瓦西半径 (米)
    """
```

```python
def calculate_photon_sphere_radius(self, mass):
    """
    计算光子球半径
    
    r_ph = 3GM/c² = 1.5 r_s
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: 光子球半径 (米)
    """
```

```python
def calculate_isco_radius(self, mass):
    """
    计算最内稳定圆轨道半径
    
    r_isco = 6GM/c² = 3 r_s (无自旋黑洞)
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: ISCO半径 (米)
    """
```

##### 热力学参数

```python
def calculate_hawking_temperature(self, mass):
    """
    计算霍金温度
    
    T = ħc³/(8πGMk_B)
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: 霍金温度 (开尔文)
    """
```

```python
def calculate_evaporation_time(self, mass):
    """
    计算霍金辐射蒸发时间
    
    t_evap ≈ 5120π G²M³/(ħc⁴)
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: 蒸发时间 (秒)
    """
```

##### 引力透镜参数

```python
def calculate_critical_impact_parameter(self, mass):
    """
    计算临界冲击参数
    
    b_crit = 3√3 GM/c² ≈ 2.598 r_s
    
    参数:
        mass (float): 黑洞质量
    
    返回:
        float: 临界冲击参数 (米)
    """
```

```python
def calculate_light_deflection(self, impact_parameter, mass):
    """
    计算光偏折角
    
    在弱场极限: α ≈ 4GM/(c²b)
    
    参数:
        impact_parameter (float): 冲击参数 (米)
        mass (float): 黑洞质量
    
    返回:
        float: 偏折角 (弧度)
    """
```

##### 潮汐效应

```python
def calculate_tidal_force(self, mass, radius):
    """
    计算潮汐加速度
    
    a_tidal = 2GM/r³ × Δr
    
    参数:
        mass (float): 黑洞质量
        radius (float): 距离 (米)
    
    返回:
        float: 潮汐加速度 (m/s²)
    """
```

#### 信息获取

```python
def get_black_hole_info(self, black_hole_type):
    """
    获取黑洞完整信息
    
    参数:
        black_hole_type (str): 黑洞类型
    
    返回:
        dict: 包含所有物理参数的字典
            - 'mass_kg': 质量 (千克)
            - 'mass_solar': 质量 (太阳质量)
            - 'schwarzschild_radius_m': 史瓦西半径 (米)
            - 'photon_sphere_radius_m': 光子球半径 (米)
            - 'isco_radius_m': ISCO半径 (米)
            - 'hawking_temperature_K': 霍金温度 (开尔文)
            - 'evaporation_time_s': 蒸发时间 (秒)
            - 'critical_impact_parameter_m': 临界冲击参数 (米)
    """
```

## 交互式控制

### InteractiveController

```python
class InteractiveController:
    """交互式控制界面管理器"""
```

#### 控制组件

```python
def create_control_panel(self, parent):
    """
    创建控制面板
    
    参数:
        parent: 父窗口对象
    
    返回:
        tkinter.Frame: 控制面板框架
    """
```

```python
def create_sliders(self, parent):
    """
    创建参数滑块
    
    参数:
        parent: 父窗口对象
    
    返回:
        dict: 滑块控件字典
            - 'mass': 质量滑块
            - 'num_rays': 光线数量滑块
            - 'time_step': 时间步长滑块
    """
```

#### 事件处理

```python
def bind_events(self, widget, event, callback):
    """
    绑定事件回调
    
    参数:
        widget: 控件对象
        event (str): 事件类型
        callback: 回调函数
    """
```

## 导出管理

### ExportManager

```python
class ExportManager:
    """数据导出管理器"""
```

#### 图像导出

```python
def export_image(self, figure, filename, format='png', dpi=300):
    """
    导出图像
    
    参数:
        figure: matplotlib图形对象
        filename (str): 输出文件名
        format (str): 图像格式 ('png', 'jpg', 'pdf', 'svg')
        dpi (int): 分辨率
    """
```

#### 数据导出

```python
def export_rays_json(self, filename, rays_data):
    """
    导出光线数据为JSON格式
    
    参数:
        filename (str): 输出文件名
        rays_data (list): 光线轨迹数据
    """
```

```python
def export_rays_csv(self, filename, rays_data):
    """
    导出光线数据为CSV格式
    
    参数:
        filename (str): 输出文件名
        rays_data (list): 光线轨迹数据
    """
```

#### 报告生成

```python
def generate_comprehensive_report(self, black_hole_info, rays_data, output_file):
    """
    生成综合分析报告
    
    参数:
        black_hole_info (dict): 黑洞信息
        rays_data (list): 光线数据
        output_file (str): 输出文件名
    
    生成格式: HTML, PDF
    """
```

```python
def create_presentation_slides(self, images, output_file):
    """
    创建演示幻灯片
    
    参数:
        images (list): 图像文件列表
        output_file (str): 输出文件名
    
    生成格式: PPTX, HTML
    """
```

## 示例代码

### 基础使用示例

```python
#!/usr/bin/env python3
"""
基础使用示例
演示如何使用核心API
"""

from blackhole_3d_renderer import BlackHole3DRenderer
from light_ray_tracer import LightRayTracer
from black_hole_physics import BlackHolePhysics

def basic_example():
    """基础示例"""
    # 1. 创建物理计算器
    physics = BlackHolePhysics()
    
    # 2. 获取黑洞信息
    info = physics.get_black_hole_info('sagittarius_a')
    print(f"人马座A*史瓦西半径: {info['schwarzschild_radius_m']:.2e} m")
    
    # 3. 创建渲染器
    renderer = BlackHole3DRenderer(
        mass=info['mass_solar'],
        black_hole_type='sagittarius_a'
    )
    
    # 4. 渲染黑洞
    renderer.render_black_hole()
    
    # 5. 创建光线追踪器
    tracer = LightRayTracer(mass=info['mass_solar'])
    
    # 6. 追踪光线
    rays_data = tracer.trace_multiple_rays(num_rays=20, ray_radius=10.0)
    
    # 7. 分析结果
    analysis = tracer.analyze_lensing_effects(rays_data)
    print(f"被捕获光线: {analysis['captured']}")
    print(f"偏折光线: {analysis['weak_deflection'] + analysis['strong_deflection']}")
    
    # 8. 导出结果
    renderer.save_image('sagittarius_a.png', dpi=300)
    
    return renderer, tracer, analysis

if __name__ == "__main__":
    renderer, tracer, analysis = basic_example()
    print("基础示例完成！")
```

### 高级分析示例

```python
#!/usr/bin/env python3
"""
高级分析示例
演示高级功能的使用
"""

import numpy as np
import matplotlib.pyplot as plt
from blackhole_3d_renderer import BlackHole3DRenderer
from light_ray_tracer import LightRayTracer
from export_manager import ExportManager

def advanced_analysis():
    """高级分析示例"""
    
    # 1. 比较不同质量黑洞
    masses = [1.0, 10.0, 100.0]  # 太阳质量
    results = {}
    
    for mass in masses:
        print(f"\n分析 {mass} M☉ 黑洞...")
        
        # 创建追踪器
        tracer = LightRayTracer(mass=mass)
        
        # 批量光线追踪
        rays_data = tracer.trace_multiple_rays(
            num_rays=30, 
            ray_radius=20.0
        )
        
        # 分析结果
        analysis = tracer.analyze_lensing_effects(rays_data)
        results[mass] = analysis
        
        # 创建可视化
        renderer = BlackHole3DRenderer(mass=mass)
        renderer.render_black_hole(show_light_rays=True)
        
        # 保存图像
        renderer.save_image(f'blackhole_{mass}solar.png')
    
    # 2. 生成对比报告
    print("\n生成对比分析报告...")
    
    # 创建图表
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))
    
    # 统计不同质量下的光线类型
    mass_values = list(results.keys())
    captured_counts = [results[m]['captured'] for m in mass_values]
    deflection_counts = [results[m]['weak_deflection'] + results[m]['strong_deflection'] 
                        for m in mass_values]
    
    ax1.bar(mass_values, captured_counts, label='被捕获', color='red', alpha=0.7)
    ax1.set_xlabel('黑洞质量 (M☉)')
    ax1.set_ylabel('被捕获光线数量')
    ax1.set_title('不同质量黑洞的光线捕获率')
    ax1.legend()
    ax1.set_xscale('log')
    
    ax2.bar(mass_values, deflection_counts, label='偏折光线', color='blue', alpha=0.7)
    ax2.set_xlabel('黑洞质量 (M☉)')
    ax2.set_ylabel('偏折光线数量')
    ax2.set_title('不同质量黑洞的光线偏折率')
    ax2.legend()
    ax2.set_xscale('log')
    
    # 3. 光子球分析
    physics = BlackHolePhysics()
    radii = [physics.calculate_photon_sphere_radius(m) for m in mass_values]
    
    ax3.plot(mass_values, np.array(radii)/1e6, 'o-')
    ax3.set_xlabel('黑洞质量 (M☉)')
    ax3.set_ylabel('光子球半径 (10⁶ m)')
    ax3.set_title('光子球半径与质量的关系')
    ax3.set_xscale('log')
    ax3.set_yscale('log')
    
    # 4. 霍金温度
    temperatures = [physics.calculate_hawking_temperature(m) for m in mass_values]
    
    ax4.plot(mass_values, temperatures, 's-', color='green')
    ax4.set_xlabel('黑洞质量 (M☉)')
    ax4.set_ylabel('霍金温度 (K)')
    ax4.set_title('霍金温度与质量的关系')
    ax4.set_xscale('log')
    ax4.set_yscale('log')
    
    plt.tight_layout()
    plt.savefig('blackhole_comparison.png', dpi=300)
    
    # 5. 导出数据
    export_manager = ExportManager()
    export_manager.export_to_json('comparison_results.json', results)
    
    print("高级分析完成！")
    return results

if __name__ == "__main__":
    results = advanced_analysis()
```

### 实时可视化示例

```python
#!/usr/bin/env python3
"""
实时可视化示例
演示交互式功能的实现
"""

import numpy as np
from blackhole_3d_renderer import BlackHole3DRenderer
from light_ray_tracer import LightRayTracer

def real_time_visualization():
    """实时可视化示例"""
    
    # 创建控制变量
    mass = 1.0
    num_rays = 20
    
    # 创建渲染器和追踪器
    renderer = BlackHole3DRenderer(mass=mass)
    tracer = LightRayTracer(mass=mass)
    
    def update_visualization(new_mass, new_num_rays):
        """更新可视化"""
        nonlocal mass, num_rays
        
        mass = new_mass
        num_rays = new_num_rays
        
        # 重新计算
        rays_data = tracer.trace_multiple_rays(
            num_rays=num_rays, 
            ray_radius=15.0
        )
        
        # 重新渲染
        renderer.render_black_hole(show_light_rays=True)
        
        print(f"更新: 质量={mass} M☉, 光线数={num_rays}")
    
    # 模拟参数变化
    masses = [0.5, 1.0, 5.0, 10.0, 50.0]
    ray_counts = [10, 20, 30, 50, 100]
    
    print("开始实时可视化演示...")
    
    for i, (m, n) in enumerate(zip(masses, ray_counts)):
        print(f"\n步骤 {i+1}: 质量={m} M☉, 光线数={n}")
        update_visualization(m, n)
        
        # 保存中间结果
        renderer.save_image(f'frame_{i+1}_mass_{m}.png')
    
    print("实时可视化演示完成！")

if __name__ == "__main__":
    real_time_visualization()
```

---

*Python API参考手册最后更新: 2025年10月30日*