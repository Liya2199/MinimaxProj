# 高级用法指南

本指南涵盖黑洞模拟系统的高级功能、自定义方法和性能优化技巧。

## 📋 目录

- [高级配置](#高级配置)
- [自定义渲染](#自定义渲染)
- [批量处理](#批量处理)
- [性能优化](#性能优化)
- [高级物理模型](#高级物理模型)
- [可视化增强](#可视化增强)
- [数据处理](#数据处理)
- [扩展开发](#扩展开发)

## 高级配置

### 配置管理系统

```python
import json
import os
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class SimulationConfig:
    """模拟配置类"""
    # 基本参数
    mass: float = 1.0
    black_hole_type: str = 'educational'
    
    # 数值参数
    integration_method: str = 'RK4'
    step_size: float = 1e-3
    tolerance: float = 1e-6
    max_steps: int = 10000
    
    # 渲染参数
    render_quality: str = 'medium'
    num_rays: int = 50
    figure_size: tuple = (12, 8)
    dpi: int = 150
    
    # 物理参数
    include_tidal_effects: bool = False
    include_accretion_disk: bool = True
    disk_temperature_profile: str = 'power_law'
    
    def save_to_file(self, filename: str):
        """保存配置到文件"""
        config_dict = {
            'mass': self.mass,
            'black_hole_type': self.black_hole_type,
            'integration_method': self.integration_method,
            'step_size': self.step_size,
            'tolerance': self.tolerance,
            'max_steps': self.max_steps,
            'render_quality': self.render_quality,
            'num_rays': self.num_rays,
            'figure_size': self.figure_size,
            'dpi': self.dpi,
            'include_tidal_effects': self.include_tidal_effects,
            'include_accretion_disk': self.include_accretion_disk,
            'disk_temperature_profile': self.disk_temperature_profile
        }
        with open(filename, 'w') as f:
            json.dump(config_dict, f, indent=2)
    
    @classmethod
    def load_from_file(cls, filename: str):
        """从文件加载配置"""
        with open(filename, 'r') as f:
            config_dict = json.load(f)
        return cls(**config_dict)

# 使用示例
config = SimulationConfig(
    mass=4.3e6,  # 人马座A*
    integration_method='RK4',
    num_rays=100,
    render_quality='high'
)

# 保存配置
config.save_to_file('sagittarius_a_config.json')

# 加载配置
loaded_config = SimulationConfig.load_from_file('sagittarius_a_config.json')
```

### 环境配置

```python
import os
from typing import Optional

class EnvironmentConfig:
    """环境配置管理"""
    
    def __init__(self):
        self.config_file = os.path.expanduser('~/.blackhole/config.json')
        self.load_environment_vars()
    
    def load_environment_vars(self):
        """加载环境变量"""
        self.num_threads = int(os.getenv('BLACKHOLE_NUM_THREADS', '1'))
        self.output_dir = os.getenv('BLACKHOLE_OUTPUT_DIR', './output')
        self.temp_dir = os.getenv('BLACKHOLE_TEMP_DIR', './temp')
        self.log_level = os.getenv('BLACKHOLE_LOG_LEVEL', 'INFO')
        self.enable_gpu = os.getenv('BLACKHOLE_ENABLE_GPU', 'false').lower() == 'true'
    
    def setup_directories(self):
        """创建必要的目录"""
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(self.temp_dir, exist_ok=True)

# 全局配置实例
env_config = EnvironmentConfig()
env_config.setup_directories()
```

## 自定义渲染

### 自定义着色器

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource

class CustomBlackHoleRenderer(BlackHole3DRenderer):
    """自定义黑洞渲染器"""
    
    def __init__(self, mass=1.0, **kwargs):
        super().__init__(mass, **kwargs)
        self.custom_shader = None
        self.color_map = 'plasma'
        self.shading_intensity = 0.8
    
    def apply_custom_shading(self, surface_data, light_source_direction):
        """应用自定义着色"""
        # 计算表面法线
        normals = self.calculate_surface_normals(surface_data)
        
        # 计算光照
        light_intensity = np.dot(normals, light_source_direction)
        light_intensity = np.clip(light_intensity, 0, 1)
        
        # 应用自定义着色
        shaded_colors = self.apply_shading_model(
            light_intensity, 
            self.color_map,
            self.shading_intensity
        )
        
        return shaded_colors
    
    def calculate_surface_normals(self, surface_data):
        """计算表面法线"""
        # 实现表面法线计算
        x, y, z = surface_data
        
        # 计算偏导数
        dx = np.gradient(x, axis=0)
        dy = np.gradient(y, axis=0)
        dz = np.gradient(z, axis=0)
        
        # 计算法线 (叉积)
        normals = np.cross(dx, dy, axis=0)
        normals = normals / np.linalg.norm(normals, axis=0)
        
        return normals
    
    def apply_shading_model(self, intensity, colormap, intensity_factor):
        """应用着色模型"""
        from matplotlib.cm import get_cmap
        
        # 获取颜色映射
        cmap = get_cormap(colormap)
        
        # 应用强度
        modified_intensity = intensity ** intensity_factor
        
        # 获取颜色
        colors = cmap(modified_intensity)
        
        return colors
    
    def render_with_custom_effects(self):
        """使用自定义效果渲染"""
        # 获取基础几何数据
        geometry = self.generate_geometry()
        
        # 计算光照方向
        light_dir = np.array([0.5, 0.5, 1.0])
        light_dir = light_dir / np.linalg.norm(light_dir)
        
        # 应用自定义着色
        shaded_colors = self.apply_custom_shading(geometry, light_dir)
        
        # 渲染
        self.fig = plt.figure(figsize=self.figure_size)
        ax = self.fig.add_subplot(111, projection='3d')
        
        x, y, z = geometry
        surface = ax.plot_surface(x, y, z, 
                                 facecolors=shaded_colors,
                                 alpha=0.8,
                                 linewidth=0,
                                 antialiased=True)
        
        return surface

# 使用示例
renderer = CustomBlackHoleRenderer(mass=1.0)
renderer.color_map = 'viridis'
renderer.shading_intensity = 0.6
renderer.render_with_custom_effects()
```

### 自定义物理效果

```python
class EnhancedPhysics(BlackHolePhysics):
    """增强的物理计算"""
    
    def __init__(self, include_relativistic_effects=True):
        super().__init__()
        self.include_relativistic_effects = include_relativistic_effects
    
    def calculate_time_dilation(self, mass, radius):
        """计算引力时间膨胀"""
        # 基本时间膨胀
        basic_factor = np.sqrt(1 - 2*self.G*mass/(self.c**2 * radius))
        
        if not self.include_relativistic_effects:
            return basic_factor
        
        # 增强的相对论修正
        velocity = np.sqrt(self.G*mass/radius)
        gamma = 1/np.sqrt(1 - velocity**2/self.c**2)
        
        # 组合效应
        enhanced_factor = basic_factor / gamma
        
        return enhanced_factor
    
    def calculate_gravitational_redshift(self, mass, radius_source, radius_observer):
        """计算引力红移"""
        # 基本红移
        basic_shift = np.sqrt((1 - 2*self.G*mass/(self.c**2 * radius_source)) /
                             (1 - 2*self.G*mass/(self.c**2 * radius_observer)))
        
        if not self.include_relativistic_effects:
            return basic_shift
        
        # 多普勒效应修正
        source_velocity = np.sqrt(self.G*mass/radius_source)
        observer_velocity = np.sqrt(self.G*mass/radius_observer)
        
        doppler_shift = np.sqrt((1 + source_velocity/self.c) /
                               (1 - observer_velocity/self.c))
        
        return basic_shift * doppler_shift
    
    def calculate_frame_dragging(self, mass, angular_velocity, radius):
        """计算参考系拖拽效应"""
        if not self.include_relativistic_effects:
            return 0.0
        
        # Lense-Thirring效应
        c = self.c
        G = self.G
        
        # 角动量 (假设单位质量的角动量)
        angular_momentum = angular_velocity * radius**2
        
        # 拖拽角速度
        dragging_rate = 2 * G * angular_momentum / (c**2 * radius**3)
        
        return dragging_rate

# 使用示例
enhanced_physics = EnhancedPhysics(include_relativistic_effects=True)

# 计算时间膨胀
dilation = enhanced_physics.calculate_time_dilation(1.0, 10.0)  # 1太阳质量, 10r_s
print(f"引力时间膨胀因子: {dilation:.6f}")

# 计算红移
redshift = enhanced_physics.calculate_gravitational_redshift(1.0, 5.0, 100.0)
print(f"引力红移: {redshift:.6f}")

# 计算参考系拖拽
dragging = enhanced_physics.calculate_frame_dragging(1.0, 0.01, 10.0)
print(f"参考系拖拽: {dragging:.2e} rad/s")
```

## 批量处理

### 批量模拟

```python
import concurrent.futures
from tqdm import tqdm
import pandas as pd

class BatchSimulator:
    """批量模拟管理器"""
    
    def __init__(self, config):
        self.config = config
        self.results = []
    
    def run_parameter_sweep(self, parameter_name, parameter_values):
        """运行参数扫描"""
        print(f"运行参数扫描: {parameter_name}")
        
        def simulate_single_value(value):
            # 复制配置
            sim_config = self.config.copy()
            
            # 设置参数值
            setattr(sim_config, parameter_name, value)
            
            # 运行模拟
            result = self.run_single_simulation(sim_config)
            result[parameter_name] = value
            
            return result
        
        # 并行执行
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            self.results = list(tqdm(
                executor.map(simulate_single_value, parameter_values),
                total=len(parameter_values),
                desc="模拟进度"
            ))
        
        return pd.DataFrame(self.results)
    
    def run_mass_survey(self, mass_range):
        """运行质量调研"""
        mass_values = np.logspace(mass_range[0], mass_range[1], 20)
        return self.run_parameter_sweep('mass', mass_values)
    
    def run_comprehensive_survey(self):
        """运行综合调研"""
        # 质量扫描
        mass_results = self.run_mass_survey([0, 8])  # 1到1e8太阳质量
        
        # 光线数量扫描
        ray_count_values = [10, 20, 50, 100, 200]
        ray_results = self.run_parameter_sweep('num_rays', ray_count_values)
        
        # 精度扫描
        tolerance_values = [1e-3, 1e-4, 1e-5, 1e-6]
        tolerance_results = self.run_parameter_sweep('tolerance', tolerance_values)
        
        # 合并结果
        all_results = {
            'mass_survey': mass_results,
            'ray_count_survey': ray_results,
            'tolerance_survey': tolerance_results
        }
        
        return all_results
    
    def save_results(self, filename):
        """保存结果"""
        if isinstance(self.results, dict):
            # 保存多个结果文件
            for name, data in self.results.items():
                data.to_csv(f"{filename}_{name}.csv", index=False)
        else:
            # 保存单个结果文件
            pd.DataFrame(self.results).to_csv(filename, index=False)
        
        print(f"结果已保存到 {filename}")

# 使用示例
config = SimulationConfig(
    mass=1.0,
    num_rays=50,
    integration_method='RK4'
)

batch_simulator = BatchSimulator(config)

# 运行质量调研 (1到1e8太阳质量)
mass_results = batch_simulator.run_mass_survey([0, 8])

# 保存结果
batch_simulator.save_results('mass_survey_results')

# 查看结果
print(mass_results.head())
```

### 自动化工作流

```python
import schedule
import time
from datetime import datetime

class AutomatedWorkflow:
    """自动化工作流"""
    
    def __init__(self):
        self.simulation_tasks = []
        self.output_manager = OutputManager()
    
    def add_scheduled_simulation(self, task_config, schedule_time):
        """添加定时模拟任务"""
        def task():
            print(f"运行定时模拟: {task_config['name']}")
            self.run_simulation(task_config)
        
        schedule.every().day.at(schedule_time).do(task)
    
    def add_conditional_simulation(self, condition_func, task_config):
        """添加条件模拟任务"""
        def check_and_run():
            if condition_func():
                print(f"条件满足，运行模拟: {task_config['name']}")
                self.run_simulation(task_config)
        
        schedule.every(1).hours.do(check_and_run)
    
    def start_workflow(self):
        """启动工作流"""
        print("启动自动化工作流...")
        while True:
            schedule.run_pending()
            time.sleep(60)  # 每分钟检查一次

# 条件函数示例
def check_system_load():
    """检查系统负载"""
    import psutil
    cpu_percent = psutil.cpu_percent(interval=1)
    return cpu_percent < 50.0  # CPU使用率低于50%时运行

# 使用示例
workflow = AutomatedWorkflow()

# 添加定时任务
workflow.add_scheduled_simulation({
    'name': 'daily_m87_simulation',
    'config': SimulationConfig(mass=6.5e9, num_rays=100)
}, '02:00')  # 每天凌晨2点运行

# 添加条件任务
workflow.add_conditional_simulation(check_system_load, {
    'name': 'high_priority_simulation',
    'config': SimulationConfig(mass=1.0, num_rays=200)
})

# 启动工作流
# workflow.start_workflow()
```

## 性能优化

### 多线程优化

```python
import multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import numpy as np

class OptimizedRayTracer:
    """优化的光线追踪器"""
    
    def __init__(self, mass, n_threads=None):
        self.mass = mass
        self.n_threads = n_threads or mp.cpu_count()
        self.chunk_size = 1000
    
    def trace_rays_multithreaded(self, ray_configs):
        """多线程光线追踪"""
        # 分块处理
        chunks = [ray_configs[i:i + self.chunk_size] 
                 for i in range(0, len(ray_configs), self.chunk_size)]
        
        results = []
        
        for chunk in chunks:
            with ThreadPoolExecutor(max_workers=self.n_threads) as executor:
                futures = [executor.submit(self.trace_single_ray, config) 
                          for config in chunk]
                
                chunk_results = [future.result() for future in futures]
                results.extend(chunk_results)
        
        return results
    
    def trace_rays_multiprocess(self, ray_configs):
        """多进程光线追踪"""
        def worker_function(config_chunk):
            """工作进程函数"""
            local_tracer = LightRayTracer(self.mass)
            return [local_tracer.trace_ray(config['position'], config['direction'])
                   for config in config_chunk]
        
        # 分块处理
        chunks = [ray_configs[i:i + self.chunk_size] 
                 for i in range(0, len(ray_configs), self.chunk_size)]
        
        with ProcessPoolExecutor(max_workers=self.n_threads) as executor:
            results = list(executor.map(worker_function, chunks))
        
        return [item for sublist in results for item in sublist]
    
    def trace_single_ray(self, config):
        """追踪单条光线"""
        tracer = LightRayTracer(self.mass)
        return tracer.trace_ray(config['position'], config['direction'])

# 使用示例
ray_configs = []
for i in range(1000):
    angle = 2 * np.pi * i / 1000
    config = {
        'position': (20*np.cos(angle), -10, 20*np.sin(angle)),
        'direction': (0, 1, 0)
    }
    ray_configs.append(config)

optimized_tracer = OptimizedRayTracer(mass=1.0, n_threads=4)

# 多线程追踪
print("开始多线程追踪...")
results_threaded = optimized_tracer.trace_rays_multithreaded(ray_configs)

# 多进程追踪
print("开始多进程追踪...")
results_multiprocess = optimized_tracer.trace_rays_multiprocess(ray_configs)
```

### 内存优化

```python
import gc
import psutil
import os
from functools import lru_cache

class MemoryOptimizedSimulator:
    """内存优化的模拟器"""
    
    def __init__(self, max_memory_mb=1000):
        self.max_memory_mb = max_memory_mb
        self.memory_threshold = 0.8 * max_memory_mb * 1024**2  # 80%阈值
    
    def check_memory_usage(self):
        """检查内存使用"""
        process = psutil.Process(os.getpid())
        memory_mb = process.memory_info().rss / 1024**2
        
        if memory_mb > self.max_memory_mb:
            print(f"警告: 内存使用 {memory_mb:.1f} MB 超过限制")
            return False
        
        return True
    
    def run_with_memory_monitoring(self, simulation_func, *args, **kwargs):
        """带内存监控的模拟"""
        gc.collect()  # 垃圾回收
        
        initial_memory = psutil.Process(os.getpid()).memory_info().rss
        
        try:
            result = simulation_func(*args, **kwargs)
            
            final_memory = psutil.Process(os.getpid()).memory_info().rss
            memory_increase = (final_memory - initial_memory) / 1024**2
            
            print(f"内存增加: {memory_increase:.1f} MB")
            
            # 内存清理
            if memory_increase > self.max_memory_mb * 0.5:
                self.cleanup_memory()
            
            return result
            
        except MemoryError:
            print("内存不足，尝试清理...")
            self.cleanup_memory()
            raise
    
    def cleanup_memory(self):
        """清理内存"""
        # 强制垃圾回收
        gc.collect()
        
        # 清理matplotlib缓存
        import matplotlib.pyplot as plt
        plt.clf()
        plt.close('all')
        
        # 清理numpy缓存
        import numpy as np
        np.random.seed(None)
        
        print("内存清理完成")
    
    @lru_cache(maxsize=128)
    def cached_calculation(self, key):
        """缓存计算结果"""
        # 这里实现具体的计算
        return np.random.random(1000)

# 使用示例
simulator = MemoryOptimizedSimulator(max_memory_mb=500)

# 运行带监控的模拟
def run_large_simulation():
    # 模拟大量光线追踪
    results = []
    for i in range(100):
        # 模拟计算
        data = np.random.random((1000, 3))
        results.append(data)
    return results

result = simulator.run_with_memory_monitoring(run_large_simulation)
```

### GPU加速

```python
try:
    import cupy as cp
    import cupyx.scipy.sparse as sp
    HAS_CUPY = True
except ImportError:
    HAS_CUPY = False
    print("CuPy未安装，将使用CPU计算")

class GPUAcceleratedTracer:
    """GPU加速的光线追踪器"""
    
    def __init__(self, mass):
        self.mass = mass
        if HAS_CUPY:
            self.use_gpu = True
            print("启用GPU加速")
        else:
            self.use_gpu = False
            print("使用CPU计算")
    
    def trace_rays_gpu(self, positions, directions):
        """GPU光线追踪"""
        if not self.use_gpu:
            # 回退到CPU
            return self.trace_rays_cpu(positions, directions)
        
        # GPU计算
        positions_gpu = cp.asarray(positions)
        directions_gpu = cp.asarray(directions)
        
        # 在GPU上计算轨迹
        trajectories = self.compute_trajectories_gpu(
            positions_gpu, directions_gpu
        )
        
        # 移回CPU
        return trajectories.get()
    
    def compute_trajectories_gpu(self, positions, directions):
        """在GPU上计算轨迹"""
        # 简化的GPU计算示例
        # 实际实现需要CUDA内核
        
        batch_size = positions.shape[0]
        max_steps = 1000
        step_size = 0.01
        
        # 初始化轨迹
        trajectories = cp.zeros((batch_size, max_steps, 3))
        trajectories[:, 0, :] = positions
        
        # 迭代计算
        for step in range(1, max_steps):
            # 计算加速度 (简化)
            r = cp.linalg.norm(trajectories[:, step-1, :], axis=1, keepdims=True)
            accel = -self.mass * trajectories[:, step-1, :] / (r**3 + 1e-10)
            
            # 更新位置
            trajectories[:, step, :] = (trajectories[:, step-1, :] + 
                                      step_size * directions +
                                      0.5 * step_size**2 * accel)
            
            # 检查边界
            mask = cp.linalg.norm(trajectories[:, step, :], axis=1) > 50
            trajectories[mask, step:, :] = cp.nan
        
        return trajectories
    
    def trace_rays_cpu(self, positions, directions):
        """CPU光线追踪 (回退)"""
        # 使用原始的CPU实现
        tracer = LightRayTracer(self.mass)
        results = []
        
        for pos, dir_vec in zip(positions, directions):
            result = tracer.trace_ray(pos, dir_vec)
            results.append(result)
        
        return results

# 使用示例
if HAS_CUPY:
    gpu_tracer = GPUAcceleratedTracer(mass=1.0)
    
    # 生成测试数据
    positions = cp.random.random((100, 3)) * 20
    directions = cp.random.random((100, 3)) - 0.5
    directions = directions / cp.linalg.norm(directions, axis=1, keepdims=True)
    
    # GPU追踪
    trajectories = gpu_tracer.trace_rays_gpu(positions, directions)
    print(f"GPU计算完成，处理了 {len(trajectories)} 条光线")
```

## 高级物理模型

### 克尔黑洞 (旋转黑洞)

```python
class KerrBlackHole:
    """克尔黑洞 (旋转黑洞) 模型"""
    
    def __init__(self, mass, spin_parameter):
        """
        初始化克尔黑洞
        
        参数:
            mass (float): 黑洞质量
            spin_parameter (float): 自旋参数 a = J/Mc (0到1之间)
        """
        self.mass = mass
        self.spin = spin_parameter
        self.a = spin_parameter * mass  # 几何单位
    
    def calculate_horizon_radius(self):
        """计算事件视界半径"""
        # r_+ = M + sqrt(M² - a²)
        return self.mass + np.sqrt(self.mass**2 - self.a**2)
    
    def calculate_ergosphere_radius(self):
        """计算能层半径"""
        # r_ = M + sqrt(M² - a²cos²θ)
        # 赤道面最大
        return self.mass + np.sqrt(self.mass**2)
    
    def calculate_isco(self):
        """计算最内稳定圆轨道"""
        # 对于自旋黑洞，ISCO依赖于自旋方向和大小
        if self.spin > 0:
            # 顺行轨道
            z1 = 1 + (1 - self.spin**2)**(1/3) * ((1 + self.spin)**(1/3) + (1 - self.spin)**(1/3))
            z2 = np.sqrt(3 * self.spin**2 + z1**2)
            return 3 + z2 - np.sqrt((3 - z1) * (3 + z1 + 2*z2))
        else:
            # 逆行轨道
            return 3 + np.sqrt(3 * self.spin**2 + 9)
    
    def calculate_frame_dragging_frequency(self, radius, theta=np.pi/2):
        """计算参考系拖拽频率"""
        # Ω = (aM)/(r² + a²M²cos²θ)
        c = 299792458  # 光速
        G = 6.67430e-11  # 引力常数
        
        # 转换为几何单位
        r_geo = radius * G * self.mass / c**2
        
        omega = (self.a * self.mass) / (r_geo**2 + self.a**2 * self.mass**2 * np.cos(theta)**2)
        
        return omega

# 使用示例
kerr_bh = KerrBlackHole(mass=6.5e9, spin_parameter=0.9)  # M87*高自旋模型

print(f"事件视界半径: {kerr_bh.calculate_horizon_radius():.2e} m")
print(f"ISCO半径: {kerr_bh.calculate_isco():.2e} m")
print(f"参考系拖拽频率: {kerr_bh.calculate_frame_dragging_frequency(1e11):.2e} rad/s")
```

### 动态黑洞模型

```python
class DynamicBlackHole:
    """动态黑洞模型 (质量损失/增长)"""
    
    def __init__(self, initial_mass, mass_change_rate):
        """
        初始化动态黑洞
        
        参数:
            initial_mass (float): 初始质量
            mass_change_rate (float): 质量变化率 (kg/s)
        """
        self.initial_mass = initial_mass
        self.current_mass = initial_mass
        self.mass_change_rate = mass_change_rate
    
    def evolve_mass(self, time_step):
        """演化黑洞质量"""
        self.current_mass += self.mass_change_rate * time_step
        
        # 质量不能为负
        if self.current_mass < 0:
            self.current_mass = 0
    
    def get_current_properties(self, time):
        """获取当前属性"""
        # 更新质量
        self.evolve_mass(time)
        
        # 计算相关属性
        properties = {
            'mass': self.current_mass,
            'schwarzschild_radius': self.calculate_schwarzschild_radius(),
            'hawking_temperature': self.calculate_hawking_temperature(),
            'evaporation_rate': self.calculate_evaporation_rate(),
            'lifetime_remaining': self.calculate_remaining_lifetime()
        }
        
        return properties
    
    def calculate_schwarzschild_radius(self):
        """计算当前史瓦西半径"""
        G = 6.67430e-11
        c = 299792458
        return 2 * G * self.current_mass / c**2
    
    def calculate_hawking_temperature(self):
        """计算当前霍金温度"""
        hbar = 1.05457182e-34
        k_B = 1.380649e-23
        G = 6.67430e-11
        c = 299792458
        
        if self.current_mass == 0:
            return float('inf')
        
        return hbar * c**3 / (8 * np.pi * G * self.current_mass * k_B)
    
    def calculate_evaporation_rate(self):
        """计算质量损失率 (霍金辐射)"""
        # dm/dt = -C/M²，其中C是常数
        if self.current_mass == 0:
            return 0
        
        # 霍金辐射功率
        c = 299792458
        hbar = 1.05457182e-34
        k_B = 1.380649e-23
        G = 6.67430e-11
        
        # Stefan-Boltzmann常数
        sigma = 2 * np.pi**5 * k_B**4 / (15 * hbar**3 * c**2)
        
        # 霍金温度
        T = self.calculate_hawking_temperature()
        
        # 辐射功率
        A = 4 * np.pi * self.calculate_schwarzschild_radius()**2
        power = sigma * A * T**4
        
        # 质量损失率
        return power / c**2
    
    def calculate_remaining_lifetime(self):
        """计算剩余寿命"""
        if self.mass_change_rate >= 0:
            return float('inf')  # 质量增长
        
        rate = abs(self.mass_change_rate)
        if rate == 0:
            return float('inf')
        
        return self.current_mass / rate

# 使用示例
dynamic_bh = DynamicBlackHole(
    initial_mass=1e12,  # 1e12 kg小黑洞
    mass_change_rate=-1e8  # 质量损失率 kg/s
)

# 模拟演化
time_step = 3600  # 1小时
simulation_duration = 24 * 3600  # 24小时

for t in range(0, simulation_duration, time_step):
    properties = dynamic_bh.get_current_properties(time_step)
    
    if t % (6 * 3600) == 0:  # 每6小时输出一次
        print(f"时间: {t/3600:.1f} 小时")
        print(f"  质量: {properties['mass']:.2e} kg")
        print(f"  霍金温度: {properties['hawking_temperature']:.2e} K")
        print(f"  剩余寿命: {properties['lifetime_remaining']/3600:.1f} 小时")
        print()
```

## 扩展开发

### 自定义模块接口

```python
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BlackHoleModel(ABC):
    """黑洞模型抽象基类"""
    
    @abstractmethod
    def __init__(self, parameters: Dict[str, Any]):
        """初始化模型参数"""
        pass
    
    @abstractmethod
    def calculate_geometry(self, r: float, theta: float) -> Dict[str, float]:
        """计算度规几何量"""
        pass
    
    @abstractmethod
    def calculate_horizon(self) -> float:
        """计算事件视界"""
        pass
    
    @abstractmethod
    def trace_geodesic(self, initial_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """追踪测地线"""
        pass

class CustomBlackHoleModel(BlackHoleModel):
    """自定义黑洞模型实现"""
    
    def __init__(self, parameters: Dict[str, Any]):
        self.mass = parameters.get('mass', 1.0)
        self.charge = parameters.get('charge', 0.0)  # Reissner-Nordström
        self.spin = parameters.get('spin', 0.0)      # Kerr
    
    def calculate_geometry(self, r: float, theta: float) -> Dict[str, float]:
        """计算Reissner-Nordström-Kerr度规"""
        # 度规分量计算
        g_tt = -(1 - 2*self.mass/r + self.charge**2/r**2)
        g_rr = 1/(1 - 2*self.mass/r + self.charge**2/r**2)
        g_thth = r**2
        g_phph = r**2 * np.sin(theta)**2
        
        # 自旋修正
        if self.spin != 0:
            a = self.spin
            delta = r**2 - 2*self.mass*r + a**2 + self.charge**2
            g_tt += 2*self.mass*a*np.sin(theta)**2/r  # 拖拽项
        
        return {
            'g_tt': g_tt,
            'g_rr': g_rr,
            'g_thth': g_thth,
            'g_phph': g_phph
        }
    
    def calculate_horizon(self) -> float:
        """计算外事件视界"""
        discriminant = self.mass**2 - self.charge**2
        if discriminant < 0:
            return 0  # 裸奇点
        
        return self.mass + np.sqrt(discriminant)
    
    def trace_geodesic(self, initial_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """追踪测地线"""
        # 实现自定义测地线追踪
        position = np.array(initial_conditions['position'])
        direction = np.array(initial_conditions['direction'])
        
        # 数值积分
        trajectory = self._integrate_geodesic(position, direction)
        
        return {
            'positions': trajectory['positions'],
            'velocities': trajectory['velocities'],
            'affine_parameter': trajectory['lambda'],
            'type': self._classify_geodesic(trajectory)
        }
    
    def _integrate_geodesic(self, position, direction):
        """数值积分测地线"""
        # 实现积分算法
        return {'positions': [position], 'velocities': [direction], 'lambda': [0]}
    
    def _classify_geodesic(self, trajectory):
        """分类测地线"""
        positions = np.array(trajectory['positions'])
        min_radius = np.min(np.linalg.norm(positions, axis=1))
        
        horizon_radius = self.calculate_horizon()
        
        if min_radius < horizon_radius:
            return 'CAPTURED'
        elif min_radius < 2 * horizon_radius:
            return 'STRONG_DEFLECTION'
        else:
            return 'WEAK_DEFLECTION'

# 模型注册系统
class BlackHoleModelRegistry:
    """黑洞模型注册器"""
    
    _models = {}
    
    @classmethod
    def register(cls, name: str, model_class: type):
        """注册模型"""
        cls._models[name] = model_class
    
    @classmethod
    def create_model(cls, name: str, parameters: Dict[str, Any]) -> BlackHoleModel:
        """创建模型实例"""
        if name not in cls._models:
            raise ValueError(f"未知模型: {name}")
        
        return cls._models[name](parameters)
    
    @classmethod
    def list_models(cls) -> List[str]:
        """列出可用模型"""
        return list(cls._models.keys())

# 注册自定义模型
BlackHoleModelRegistry.register('custom_rn_kerr', CustomBlackHoleModel)

# 使用示例
model = BlackHoleModelRegistry.create_model('custom_rn_kerr', {
    'mass': 1.0,
    'charge': 0.1,
    'spin': 0.5
})

geometry = model.calculate_geometry(10.0, np.pi/2)
print(f"度规分量: {geometry}")
```

### 插件系统

```python
import importlib
import sys
from typing import Dict, List, Any

class PluginManager:
    """插件管理器"""
    
    def __init__(self):
        self.plugins = {}
        self.hooks = {}
    
    def load_plugin(self, plugin_path: str):
        """加载插件"""
        try:
            module_name = plugin_path.replace('/', '.').replace('.py', '')
            
            if module_name in sys.modules:
                del sys.modules[module_name]
            
            module = importlib.import_module(module_name)
            
            if hasattr(module, 'register_plugin'):
                plugin_instance = module.register_plugin()
                self.plugins[plugin_instance.name] = plugin_instance
                
                print(f"插件加载成功: {plugin_instance.name}")
                return True
            else:
                print(f"错误: 插件 {plugin_path} 缺少 register_plugin 函数")
                return False
                
        except Exception as e:
            print(f"插件加载失败: {e}")
            return False
    
    def execute_hook(self, hook_name: str, *args, **kwargs):
        """执行钩子"""
        if hook_name not in self.hooks:
            return
        
        for plugin in self.plugins.values():
            if hasattr(plugin, hook_name):
                try:
                    getattr(plugin, hook_name)(*args, **kwargs)
                except Exception as e:
                    print(f"插件 {plugin.name} 执行钩子 {hook_name} 失败: {e}")
    
    def register_hook(self, plugin_name: str, hook_name: str):
        """注册钩子"""
        if hook_name not in self.hooks:
            self.hooks[hook_name] = []
        self.hooks[hook_name].append(plugin_name)

# 示例插件文件: plugins/enhanced_renderer.py
class EnhancedRendererPlugin:
    """增强渲染插件"""
    
    def __init__(self):
        self.name = "enhanced_renderer"
    
    def post_render(self, renderer, figure):
        """渲染后处理钩子"""
        # 添加自定义元素
        self.add_custom_overlays(figure)
    
    def pre_save(self, filename):
        """保存前钩子"""
        # 可以添加水印、注释等
        print(f"准备保存文件: {filename}")
    
    def add_custom_overlays(self, figure):
        """添加自定义覆盖"""
        # 实现自定义覆盖层
        pass

def register_plugin():
    """插件注册函数"""
    return EnhancedRendererPlugin()

# 使用插件系统
plugin_manager = PluginManager()

# 加载插件
plugin_manager.load_plugin('plugins.enhanced_renderer')

# 执行钩子
plugin_manager.execute_hook('pre_save', 'output.png')
```

---

*高级用法指南最后更新: 2025年10月30日*