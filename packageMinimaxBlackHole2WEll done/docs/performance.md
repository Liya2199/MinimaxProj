# 性能优化指南

本指南提供了黑洞模拟系统的性能优化建议和最佳实践。

## 📋 目录

- [性能分析](#性能分析)
- [计算优化](#计算优化)
- [内存优化](#内存优化)
- [可视化优化](#可视化优化)
- [并行计算](#并行计算)
- [GPU加速](#gpu加速)
- [实际案例](#实际案例)

## 性能分析

### 性能分析工具

```python
import cProfile
import pstats
import io
import time
import psutil
import matplotlib.pyplot as plt
import numpy as np

class PerformanceAnalyzer:
    """性能分析器"""
    
    def __init__(self):
        self.profiler = cProfile.Profile()
        self.memory_usage = []
        self.cpu_usage = []
        self.timestamps = []
    
    def start_profiling(self):
        """开始性能分析"""
        self.profiler.enable()
    
    def stop_profiling(self):
        """停止性能分析"""
        self.profiler.disable()
    
    def get_profile_results(self):
        """获取分析结果"""
        stream = io.StringIO()
        stats = pstats.Stats(self.profiler, stream=stream)
        stats.sort_stats('cumulative')
        stats.print_stats(20)  # 显示前20个函数
        
        return stream.getvalue()
    
    def start_monitoring(self):
        """开始系统监控"""
        self.memory_usage = []
        self.cpu_usage = []
        self.timestamps = []
        self.monitoring = True
        
        import threading
        self.monitor_thread = threading.Thread(target=self._monitor_system)
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """停止系统监控"""
        self.monitoring = False
        if hasattr(self, 'monitor_thread'):
            self.monitor_thread.join()
    
    def _monitor_system(self):
        """系统资源监控"""
        while self.monitoring:
            process = psutil.Process()
            
            memory_mb = process.memory_info().rss / 1024 / 1024
            cpu_percent = process.cpu_percent()
            
            timestamp = time.time()
            
            self.memory_usage.append(memory_mb)
            self.cpu_usage.append(cpu_percent)
            self.timestamps.append(timestamp)
            
            time.sleep(0.1)  # 每100ms采样一次
    
    def plot_performance(self, save_path=None):
        """绘制性能图表"""
        if not self.memory_usage:
            print("没有性能数据可绘制")
            return
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # 内存使用
        ax1.plot(self.timestamps, self.memory_usage, 'b-', linewidth=2)
        ax1.set_title('内存使用 (MB)')
        ax1.set_xlabel('时间 (秒)')
        ax1.grid(True, alpha=0.3)
        
        # CPU使用
        ax2.plot(self.timestamps, self.cpu_usage, 'r-', linewidth=2)
        ax2.set_title('CPU使用率 (%)')
        ax2.set_xlabel('时间 (秒)')
        ax2.set_ylim(0, 100)
        ax2.grid(True, alpha=0.3)
        
        # 内存分布
        ax3.hist(self.memory_usage, bins=20, alpha=0.7, color='blue')
        ax3.set_title('内存使用分布')
        ax3.set_xlabel('内存 (MB)')
        ax3.set_ylabel('频次')
        ax3.grid(True, alpha=0.3)
        
        # CPU分布
        ax4.hist(self.cpu_usage, bins=20, alpha=0.7, color='red')
        ax4.set_title('CPU使用分布')
        ax4.set_xlabel('CPU使用率 (%)')
        ax4.set_ylabel('频次')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"性能图表已保存到: {save_path}")
        
        return fig
    
    def generate_report(self, save_path="performance_report.txt"):
        """生成性能报告"""
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("黑洞模拟系统性能报告\n")
            f.write("=" * 60 + "\n\n")
            
            # 基本统计信息
            if self.memory_usage:
                f.write(f"内存使用统计:\n")
                f.write(f"  平均内存: {np.mean(self.memory_usage):.1f} MB\n")
                f.write(f"  峰值内存: {np.max(self.memory_usage):.1f} MB\n")
                f.write(f"  最小内存: {np.min(self.memory_usage):.1f} MB\n\n")
            
            if self.cpu_usage:
                f.write(f"CPU使用统计:\n")
                f.write(f"  平均CPU: {np.mean(self.cpu_usage):.1f}%\n")
                f.write(f"  峰值CPU: {np.max(self.cpu_usage):.1f}%\n")
                f.write(f"  最小CPU: {np.min(self.cpu_usage):.1f}%\n\n")
            
            # 性能分析结果
            profile_results = self.get_profile_results()
            f.write("函数调用分析:\n")
            f.write("-" * 40 + "\n")
            f.write(profile_results)
        
        print(f"性能报告已保存到: {save_path}")

# 使用性能分析器
def performance_test():
    """性能测试函数"""
    analyzer = PerformanceAnalyzer()
    analyzer.start_profiling()
    analyzer.start_monitoring()
    
    try:
        # 运行模拟代码
        from light_ray_tracer import LightRayTracer
        
        tracer = LightRayTracer(mass=1.0)
        
        # 模拟大量光线追踪
        print("开始性能测试...")
        for i in range(10):
            print(f"批次 {i+1}/10")
            rays_data = tracer.trace_multiple_rays(num_rays=50, ray_radius=10.0)
            time.sleep(0.1)  # 模拟处理时间
        
        print("性能测试完成")
    
    finally:
        analyzer.stop_profiling()
        analyzer.stop_monitoring()
        
        # 生成报告
        analyzer.generate_report("test_performance.txt")
        analyzer.plot_performance("test_performance.png")

if __name__ == "__main__":
    performance_test()
```

### 性能基准测试

```python
class PerformanceBenchmark:
    """性能基准测试"""
    
    def __init__(self):
        self.results = {}
    
    def benchmark_ray_tracing(self, mass=1.0, num_rays_list=[10, 50, 100, 200]):
        """光线追踪性能基准测试"""
        print("开始光线追踪基准测试...")
        
        from light_ray_tracer import LightRayTracer
        
        for num_rays in num_rays_list:
            print(f"测试光线数量: {num_rays}")
            
            tracer = LightRayTracer(mass=mass)
            
            # 多次测试取平均
            times = []
            for _ in range(3):
                start_time = time.time()
                rays_data = tracer.trace_multiple_rays(num_rays=num_rays, ray_radius=10.0)
                end_time = time.time()
                times.append(end_time - start_time)
            
            avg_time = np.mean(times)
            self.results[f"ray_tracing_{num_rays}"] = {
                'time': avg_time,
                'rays_per_second': num_rays / avg_time,
                'num_rays': num_rays
            }
            
            print(f"  平均时间: {avg_time:.3f}秒")
            print(f"  光线/秒: {num_rays/avg_time:.1f}")
    
    def benchmark_physics_calculation(self, masses=[0.1, 1.0, 10.0, 100.0]):
        """物理计算性能基准测试"""
        print("\n开始物理计算基准测试...")
        
        from black_hole_physics import BlackHolePhysics
        
        for mass in masses:
            print(f"测试质量: {mass} M☉")
            
            physics = BlackHolePhysics()
            
            # 多次计算取平均
            times = []
            for _ in range(1000):
                start_time = time.time()
                info = physics.get_black_hole_info('educational')  # 使用固定配置
                # 模拟质量设置
                r_s = physics.calculate_schwarzschild_radius(mass)
                t_h = physics.calculate_hawking_temperature(mass)
                end_time = time.time()
                times.append(end_time - start_time)
            
            avg_time = np.mean(times)
            self.results[f"physics_calc_{mass}"] = {
                'time': avg_time,
                'calculations_per_second': 1.0 / avg_time,
                'mass': mass
            }
            
            print(f"  平均时间: {avg_time*1000:.3f}毫秒")
            print(f"  计算/秒: {1.0/avg_time:.0f}")
    
    def benchmark_rendering(self, quality_levels=['low', 'medium', 'high']):
        """渲染性能基准测试"""
        print("\n开始渲染基准测试...")
        
        from blackhole_3d_renderer import BlackHole3DRenderer
        
        for quality in quality_levels:
            print(f"测试渲染质量: {quality}")
            
            renderer = BlackHole3DRender(quality=quality)
            
            # 测试不同复杂度
            ray_counts = [10, 50, 100]
            for num_rays in ray_counts:
                start_time = time.time()
                fig = renderer.render_black_hole(num_rays=num_rays)
                end_time = time.time()
                
                render_time = end_time - start_time
                self.results[f"rendering_{quality}_{num_rays}"] = {
                    'time': render_time,
                    'quality': quality,
                    'num_rays': num_rays
                }
                
                print(f"  {num_rays} 光线: {render_time:.3f}秒")
                
                # 清理图形
                plt.close(fig)
    
    def plot_benchmark_results(self, save_path="benchmark_results.png"):
        """绘制基准测试结果"""
        if not self.results:
            print("没有基准测试结果可绘制")
            return
        
        # 提取光线追踪数据
        ray_data = {k: v for k, v in self.results.items() if k.startswith('ray_tracing_')}
        physics_data = {k: v for k, v in self.results.items() if k.startswith('physics_calc_')}
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # 光线追踪性能
        if ray_data:
            ray_counts = [data['num_rays'] for data in ray_data.values()]
            times = [data['time'] for data in ray_data.values()]
            throughputs = [data['rays_per_second'] for data in ray_data.values()]
            
            ax1.bar(range(len(ray_counts)), times, alpha=0.7, color='blue')
            ax1.set_title('光线追踪时间')
            ax1.set_xlabel('光线数量')
            ax1.set_ylabel('时间 (秒)')
            ax1.set_xticks(range(len(ray_counts)))
            ax1.set_xticklabels([str(c) for c in ray_counts])
            
            ax2.bar(range(len(ray_counts)), throughputs, alpha=0.7, color='green')
            ax2.set_title('光线追踪吞吐量')
            ax2.set_xlabel('光线数量')
            ax2.set_ylabel('光线/秒')
            ax2.set_xticks(range(len(ray_counts)))
            ax2.set_xticklabels([str(c) for c in ray_counts])
        
        # 物理计算性能
        if physics_data:
            masses = [data['mass'] for data in physics_data.values()]
            times = [data['time']*1000 for data in physics_data.values()]  # 转换为毫秒
            
            ax3.semilogx(masses, times, 'o-', color='red')
            ax3.set_title('物理计算时间')
            ax3.set_xlabel('质量 (M☉)')
            ax3.set_ylabel('时间 (毫秒)')
            ax3.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"基准测试结果已保存到: {save_path}")
        
        return fig
    
    def generate_benchmark_report(self, save_path="benchmark_report.txt"):
        """生成基准测试报告"""
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("黑洞模拟系统性能基准测试报告\n")
            f.write("=" * 60 + "\n\n")
            
            f.write("测试环境:\n")
            f.write(f"  CPU: {psutil.cpu_count()} 核心\n")
            f.write(f"  内存: {psutil.virtual_memory().total / 1024**3:.1f} GB\n")
            f.write(f"  Python版本: {psutil.python_version()}\n")
            f.write(f"  NumPy版本: {np.__version__}\n\n")
            
            f.write("测试结果:\n")
            f.write("-" * 40 + "\n")
            
            for test_name, result in self.results.items():
                f.write(f"{test_name}:\n")
                for key, value in result.items():
                    f.write(f"  {key}: {value}\n")
                f.write("\n")
        
        print(f"基准测试报告已保存到: {save_path}")

# 运行基准测试
if __name__ == "__main__":
    benchmark = PerformanceBenchmark()
    
    # 运行所有基准测试
    benchmark.benchmark_ray_tracing()
    benchmark.benchmark_physics_calculation()
    benchmark.benchmark_rendering()
    
    # 生成报告和图表
    benchmark.plot_benchmark_results()
    benchmark.generate_benchmark_report()
```

## 计算优化

### 矢量化计算

```python
import numpy as np
from numba import jit, vectorize, float64
from numba import cuda

class OptimizedRayTracer:
    """优化的光线追踪器"""
    
    @staticmethod
    @jit(nopython=True)
    def calculate_acceleration_numba(position, mass):
        """使用Numba优化的加速度计算"""
        r = np.sqrt(position[0]**2 + position[1]**2 + position[2]**2)
        if r < 1e-10:  # 避免除零
            return np.array([0.0, 0.0, 0.0])
        
        factor = -mass / (r**3 + 1e-10)
        return np.array([position[0] * factor, 
                        position[1] * factor, 
                        position[2] * factor])
    
    @staticmethod
    @vectorize([float64(float64, float64, float64)])
    def vectorized_physics_calc(mass, radius, charge):
        """矢量化物理计算"""
        # 史瓦西半径
        r_s = 2.0 * mass
        # 光子球
        r_ph = 1.5 * r_s
        # 霍金温度 (简化)
        # T = 1.0 / (mass + 1.0)  # 简化计算
        return r_ph
    
    def trace_rays_vectorized(self, positions, directions, mass):
        """矢量化光线追踪"""
        # 使用NumPy广播进行批量计算
        positions = np.asarray(positions)
        directions = np.asarray(directions)
        
        # 归一化方向
        directions = directions / np.linalg.norm(directions, axis=1, keepdims=True)
        
        # 批量计算加速度
        accelerations = np.zeros_like(positions)
        for i in range(len(positions)):
            accelerations[i] = self.calculate_acceleration_numba(positions[i], mass)
        
        # 矢量化积分步骤
        dt = 0.01
        trajectories = []
        
        for i in range(len(positions)):
            pos = positions[i].copy()
            vel = directions[i].copy()
            trajectory = [pos.copy()]
            
            for step in range(1000):  # 最大步数
                accel = self.calculate_acceleration_numba(pos, mass)
                vel += dt * accel
                vel = vel / np.linalg.norm(vel)
                pos += dt * vel
                
                # 检查边界
                r = np.linalg.norm(pos)
                if r < 1.0 or r > 50.0:  # 进入黑洞或逃逸
                    break
                
                trajectory.append(pos.copy())
            
            trajectories.append(np.array(trajectory))
        
        return trajectories
    
    def trace_rays_batch_optimized(self, ray_configs, batch_size=100):
        """批量光线追踪优化"""
        results = []
        
        for i in range(0, len(ray_configs), batch_size):
            batch = ray_configs[i:i+batch_size]
            
            # 提取位置和方向
            positions = np.array([config['position'] for config in batch])
            directions = np.array([config['direction'] for config in batch])
            
            # 批量处理
            batch_trajectories = self.trace_rays_vectorized(
                positions, directions, batch[0]['mass']
            )
            
            # 处理结果
            for j, trajectory in enumerate(batch_trajectories):
                result = {
                    'positions': trajectory.tolist(),
                    'ray_type': self.classify_trajectory(trajectory),
                    'config': batch[j]
                }
                results.append(result)
        
        return results
    
    def classify_trajectory(self, trajectory):
        """分类轨迹"""
        if len(trajectory) < 2:
            return 'UNKNOWN'
        
        min_radius = min(np.linalg.norm(pos) for pos in trajectory)
        if min_radius < 3.0:  # 进入黑洞
            return 'CAPTURED'
        elif min_radius < 4.5:  # 强偏折
            return 'STRONG_DEFLECTION'
        else:
            return 'WEAK_DEFLECTION'

# 缓存优化
from functools import lru_cache

class CachedPhysics:
    """带缓存的物理计算"""
    
    @staticmethod
    @lru_cache(maxsize=1000)
    def calculate_schwarzschild_radius_cached(mass):
        """缓存史瓦西半径计算"""
        return 2.0 * mass  # 几何单位
    
    @staticmethod
    @lru_cache(maxsize=1000)
    def calculate_photon_sphere_cached(mass):
        """缓存光子球计算"""
        r_s = 2.0 * mass
        return 1.5 * r_s
    
    @staticmethod
    @lru_cache(maxsize=1000)
    def calculate_hawking_temperature_cached(mass):
        """缓存霍金温度计算"""
        # 简化的霍金温度计算
        return 1.0 / (mass + 1.0)
    
    def batch_physics_calculation(self, masses):
        """批量物理计算"""
        results = []
        
        for mass in masses:
            result = {
                'mass': mass,
                'schwarzschild_radius': self.calculate_schwarzschild_radius_cached(mass),
                'photon_sphere': self.calculate_photon_sphere_cached(mass),
                'hawking_temperature': self.calculate_hawking_temperature_cached(mass)
            }
            results.append(result)
        
        return results

# 使用优化版本
if __name__ == "__main__":
    # 创建优化追踪器
    optimized_tracer = OptimizedRayTracer()
    
    # 生成测试数据
    n_rays = 1000
    positions = np.random.uniform(-20, 20, (n_rays, 3))
    directions = np.random.uniform(-1, 1, (n_rays, 3))
    
    # 标准化方向
    directions = directions / np.linalg.norm(directions, axis=1, keepdims=True)
    
    print("开始优化光线追踪...")
    start_time = time.time()
    
    # 运行矢量化追踪
    trajectories = optimized_tracer.trace_rays_vectorized(positions, directions, 1.0)
    
    end_time = time.time()
    print(f"追踪 {n_rays} 条光线用时: {end_time - start_time:.3f} 秒")
    print(f"平均每条光线: {(end_time - start_time) / n_rays * 1000:.3f} 毫秒")
    
    # 测试批量物理计算
    cached_physics = CachedPhysics()
    test_masses = [0.1, 1.0, 10.0, 100.0] * 250  # 1000个质量值
    
    start_time = time.time()
    physics_results = cached_physics.batch_physics_calculation(test_masses)
    end_time = time.time()
    
    print(f"\n批量物理计算 {len(test_masses)} 个结果用时: {end_time - start_time:.3f} 秒")
```

## 内存优化

```python
import gc
import weakref
import sys
from typing import Iterator, Generator

class MemoryEfficientSimulator:
    """内存高效的模拟器"""
    
    def __init__(self, max_memory_mb=1000):
        self.max_memory_mb = max_memory_mb
        self.data_generator = None
    
    def stream_ray_tracing(self, ray_configs) -> Generator[Dict, None, None]:
        """流式光线追踪，避免存储所有结果"""
        for config in ray_configs:
            # 追踪单条光线
            trajectory = self._trace_single_ray(config)
            
            # 只返回摘要信息，而不是完整轨迹
            summary = {
                'ray_type': trajectory['type'],
                'deflection_angle': trajectory['deflection_angle'],
                'impact_parameter': trajectory['impact_parameter'],
                'config': config
            }
            
            yield summary
            
            # 强制垃圾回收
            if sys.getsizeof(trajectory) > 1024 * 1024:  # 1MB
                gc.collect()
    
    def _trace_single_ray(self, config):
        """追踪单条光线"""
        # 实际实现会在这里追踪光线
        return {
            'type': 'WEAK_DEFLECTION',
            'deflection_angle': 0.5,
            'impact_parameter': 10.0
        }
    
    def batch_process_with_memory_control(self, ray_configs, batch_size=100):
        """带内存控制的批处理"""
        for i in range(0, len(ray_configs), batch_size):
            batch = ray_configs[i:i+batch_size]
            
            # 处理当前批次
            batch_results = []
            for config in batch:
                result = self._trace_single_ray(config)
                batch_results.append(result)
            
            # 检查内存使用
            memory_mb = psutil.Process().memory_info().rss / 1024 / 1024
            if memory_mb > self.max_memory_mb:
                print(f"警告: 内存使用 {memory_mb:.1f} MB 超过限制")
                # 保存中间结果
                self._save_batch_results(batch_results, f"batch_{i}.json")
            
            # 清理当前批次结果
            del batch_results
            gc.collect()
    
    def _save_batch_results(self, results, filename):
        """保存批次结果"""
        import json
        with open(filename, 'w') as f:
            json.dump(results, f)
        print(f"批次结果已保存到 {filename}")
    
    def create_data_iterator(self, data_size: int) -> Iterator[np.ndarray]:
        """创建数据迭代器，避免一次性加载所有数据"""
        chunk_size = 1000
        
        for i in range(0, data_size, chunk_size):
            # 生成数据块
            chunk = np.random.random((chunk_size, 3))
            yield chunk
            
            # 立即删除不需要的引用
            del chunk
    
    def process_large_dataset(self, data_size: int):
        """处理大型数据集"""
        processed_count = 0
        
        for data_chunk in self.create_data_iterator(data_size):
            # 处理数据块
            result = self._process_data_chunk(data_chunk)
            processed_count += len(data_chunk)
            
            # 报告进度
            if processed_count % 10000 == 0:
                memory_mb = psutil.Process().memory_info().rss / 1024 / 1024
                print(f"已处理 {processed_count} 条记录, 内存使用: {memory_mb:.1f} MB")
    
    def _process_data_chunk(self, chunk):
        """处理数据块"""
        # 实际的数据处理逻辑
        return np.sum(chunk, axis=1)

# 内存分析器
class MemoryProfiler:
    """内存分析器"""
    
    def __init__(self):
        self.snapshots = []
    
    def take_snapshot(self, label=""):
        """拍摄内存快照"""
        import tracemalloc
        
        # 开始内存追踪
        if not tracemalloc.is_tracing():
            tracemalloc.start()
        
        # 获取当前内存使用
        current, peak = tracemalloc.get_traced_memory()
        
        snapshot = {
            'label': label,
            'current_mb': current / 1024 / 1024,
            'peak_mb': peak / 1024 / 1024,
            'timestamp': time.time()
        }
        
        self.snapshots.append(snapshot)
        return snapshot
    
    def compare_snapshots(self):
        """比较快照"""
        if len(self.snapshots) < 2:
            return
        
        print("内存使用变化:")
        for i in range(1, len(self.snapshots)):
            prev = self.snapshots[i-1]
            curr = self.snapshots[i]
            
            current_diff = curr['current_mb'] - prev['current_mb']
            peak_diff = curr['peak_mb'] - prev['peak_mb']
            
            print(f"{prev['label']} -> {curr['label']}: "
                  f"当前内存变化 {current_diff:+.1f} MB, "
                  f"峰值内存变化 {peak_diff:+.1f} MB")
    
    def generate_memory_report(self, save_path="memory_report.txt"):
        """生成内存报告"""
        with open(save_path, 'w') as f:
            f.write("内存使用报告\n")
            f.write("=" * 40 + "\n\n")
            
            for snapshot in self.snapshots:
                f.write(f"{snapshot['label']}:\n")
                f.write(f"  当前内存: {snapshot['current_mb']:.1f} MB\n")
                f.write(f"  峰值内存: {snapshot['peak_mb']:.1f} MB\n")
                f.write(f"  时间戳: {snapshot['timestamp']}\n\n")
        
        print(f"内存报告已保存到 {save_path}")

# 使用内存优化
if __name__ == "__main__":
    memory_profiler = MemoryProfiler()
    simulator = MemoryEfficientSimulator(max_memory_mb=500)
    
    # 分析内存使用
    memory_profiler.take_snapshot("初始状态")
    
    # 创建大量光线配置
    ray_configs = [{'position': [0, -20, 0], 'direction': [0, 1, 0]}] * 1000
    memory_profiler.take_snapshot("数据准备完成")
    
    # 流式处理
    for i, result in enumerate(simulator.stream_ray_tracing(ray_configs)):
        if i % 100 == 0:  # 每100条记录检查一次内存
            memory_profiler.take_snapshot(f"处理 {i} 条记录")
    
    memory_profiler.take_snapshot("处理完成")
    
    # 生成报告
    memory_profiler.compare_snapshots()
    memory_profiler.generate_memory_report()
```

## GPU加速

```python
# GPU加速实现
try:
    import cupy as cp
    import cupyx.scipy.sparse as cp_sparse
    HAS_GPU = True
except ImportError:
    HAS_GPU = False
    print("CuPy未安装，无法使用GPU加速")

class GPURayTracer:
    """GPU加速的光线追踪器"""
    
    def __init__(self, mass, use_gpu=True):
        self.mass = mass
        self.use_gpu = use_gpu and HAS_GPU
        
        if self.use_gpu:
            print(f"使用GPU加速 (设备: {cp.cuda.get_device_name()})")
            self.setup_gpu_memory_pool()
        else:
            print("使用CPU计算")
    
    def setup_gpu_memory_pool(self):
        """设置GPU内存池"""
        # 创建内存池以减少内存分配开销
        self.memory_pool = cp.get_default_memory_pool()
        self.pinned_memory_pool = cp.get_default_pinned_memory_pool()
    
    def trace_rays_gpu_batch(self, positions, directions, batch_size=1000):
        """GPU批量光线追踪"""
        if not self.use_gpu:
            return self.trace_rays_cpu_batch(positions, directions, batch_size)
        
        # 转换到GPU
        pos_gpu = cp.asarray(positions)
        dir_gpu = cp.asarray(directions)
        
        # 归一化方向
        dir_gpu = dir_gpu / cp.linalg.norm(dir_gpu, axis=1, keepdims=True)
        
        # 分批处理以避免内存溢出
        results = []
        for i in range(0, len(positions), batch_size):
            batch_pos = pos_gpu[i:i+batch_size]
            batch_dir = dir_gpu[i:i+batch_size]
            
            # 在GPU上计算
            batch_results = self._gpu_batch_computation(batch_pos, batch_dir)
            results.extend(batch_results.get())
            
            # 清理GPU内存
            del batch_pos, batch_dir
            cp.cuda.runtime.deviceSynchronize()
        
        # 转换回CPU
        return results
    
    def _gpu_batch_computation(self, positions, directions):
        """GPU批量计算"""
        batch_size = len(positions)
        
        # 初始化轨迹数组
        max_steps = 1000
        dt = 0.01
        
        # 位置数组 (batch_size, max_steps, 3)
        positions_gpu = cp.zeros((batch_size, max_steps, 3), dtype=cp.float64)
        velocities_gpu = cp.zeros((batch_size, max_steps, 3), dtype=cp.float64)
        
        # 设置初始值
        positions_gpu[:, 0] = positions
        velocities_gpu[:, 0] = directions
        
        # GPU并行计算循环
        for step in range(1, max_steps):
            # 计算加速度 (向量化)
            current_pos = positions_gpu[:, step-1]
            r = cp.linalg.norm(current_pos, axis=1, keepdims=True)
            
            # 避免除零
            r = cp.maximum(r, 1e-10)
            
            # 计算加速度
            accel = -self.mass * current_pos / (r**3)
            
            # 更新速度
            velocities_gpu[:, step] = velocities_gpu[:, step-1] + dt * accel
            
            # 归一化速度
            vel_norm = cp.linalg.norm(velocities_gpu[:, step], axis=1, keepdims=True)
            velocities_gpu[:, step] = velocities_gpu[:, step] / vel_norm
            
            # 更新位置
            positions_gpu[:, step] = (positions_gpu[:, step-1] + 
                                    dt * velocities_gpu[:, step])
            
            # 检查终止条件
            r_new = cp.linalg.norm(positions_gpu[:, step], axis=1)
            
            # 条件索引 (使用CuPy的高级索引)
            mask_escape = r_new > 50.0
            mask_captured = r_new < 3.0
            
            # 可以在这里添加终止逻辑
            # (需要额外的掩码数组来跟踪哪些轨迹已终止)
        
        # 转换结果
        results = []
        for i in range(batch_size):
            # 找到有效轨迹点
            valid_steps = self._find_valid_steps(positions_gpu[i])
            
            trajectory = {
                'positions': positions_gpu[i, :valid_steps].get().tolist(),
                'velocities': velocities_gpu[i, :valid_steps].get().tolist(),
                'ray_type': self._classify_trajectory_gpu(positions_gpu[i, :valid_steps])
            }
            results.append(trajectory)
        
        return cp.asarray(results)
    
    def _find_valid_steps(self, positions):
        """找到有效轨迹点"""
        r = cp.linalg.norm(positions, axis=1)
        
        # 找到超出边界的位置
        mask_escape = r > 50.0
        mask_captured = r < 3.0
        
        # 找到第一个终止点
        termination_mask = mask_escape | mask_captured
        
        if cp.any(termination_mask):
            first_termination = cp.argmax(termination_mask)
            return int(first_termination + 1)
        else:
            return len(positions)
    
    def _classify_trajectory_gpu(self, positions):
        """在GPU上分类轨迹"""
        r = cp.linalg.norm(positions, axis=1)
        min_radius = cp.min(r)
        
        if min_radius < 3.0:
            return "CAPTURED"
        elif min_radius < 4.5:
            return "STRONG_DEFLECTION"
        else:
            return "WEAK_DEFLECTION"
    
    def trace_rays_cpu_batch(self, positions, directions, batch_size=100):
        """CPU批量追踪 (回退方案)"""
        # 使用原始的Python实现作为回退
        from light_ray_tracer import LightRayTracer
        
        tracer = LightRayTracer(mass=self.mass)
        results = []
        
        for i in range(0, len(positions), batch_size):
            batch = list(zip(positions[i:i+batch_size], 
                           directions[i:i+batch_size]))
            
            batch_results = []
            for pos, direction in batch:
                trajectory = tracer.trace_ray(pos, direction)
                batch_results.append({
                    'positions': trajectory.get('positions', []),
                    'velocities': trajectory.get('directions', []),
                    'ray_type': trajectory.get('ray_type', 'UNKNOWN')
                })
            
            results.extend(batch_results)
        
        return results
    
    def cleanup_gpu_memory(self):
        """清理GPU内存"""
        if self.use_gpu:
            self.memory_pool.free_all_blocks()
            self.pinned_memory_pool.free_all_blocks()
            cp.cuda.runtime.deviceReset()

# 使用GPU加速
if __name__ == "__main__":
    if HAS_GPU:
        # 创建GPU加速追踪器
        gpu_tracer = GPURayTracer(mass=1.0, use_gpu=True)
        
        # 生成大量测试数据
        n_rays = 5000
        positions = np.random.uniform(-20, 20, (n_rays, 3))
        directions = np.random.uniform(-1, 1, (n_rays, 3))
        
        print(f"开始GPU追踪 {n_rays} 条光线...")
        
        # GPU追踪
        start_time = time.time()
        gpu_results = gpu_tracer.trace_rays_gpu_batch(positions, directions, batch_size=500)
        gpu_time = time.time() - start_time
        
        print(f"GPU追踪用时: {gpu_time:.3f} 秒")
        print(f"平均每条光线: {gpu_time / n_rays * 1000:.3f} 毫秒")
        
        # 统计结果
        ray_types = [result['ray_type'] for result in gpu_results]
        captured = ray_types.count('CAPTURED')
        strong = ray_types.count('STRONG_DEFLECTION')
        weak = ray_types.count('WEAK_DEFLECTION')
        
        print(f"结果统计: 捕获={captured}, 强偏折={strong}, 弱偏折={weak}")
        
        # 清理GPU内存
        gpu_tracer.cleanup_gpu_memory()
        
    else:
        print("GPU加速不可用，使用CPU计算")
```

## 实际案例

```python
# 大规模模拟案例
class LargeScaleSimulation:
    """大规模模拟案例"""
    
    def __init__(self, config):
        self.config = config
        self.analyzer = PerformanceAnalyzer()
    
    def run_massive_simulation(self, num_scenarios=100, rays_per_scenario=1000):
        """运行大规模模拟"""
        print(f"开始大规模模拟: {num_scenarios} 个场景, 每个 {rays_per_scenario} 条光线")
        
        self.analyzer.start_profiling()
        self.analyzer.start_monitoring()
        
        try:
            # 使用优化的追踪器
            if self.config.get('use_gpu', False) and HAS_GPU:
                tracer = GPURayTracer(mass=1.0)
            else:
                tracer = OptimizedRayTracer()
            
            # 模拟参数范围
            masses = np.logspace(-1, 8, num_scenarios)  # 0.1到1e8太阳质量
            
            all_results = []
            
            for i, mass in enumerate(masses):
                print(f"场景 {i+1}/{num_scenarios}: 质量 {mass:.2e} M☉")
                
                # 生成光线配置
                ray_configs = self._generate_ray_configs(mass, rays_per_scenario)
                
                # 追踪光线
                if hasattr(tracer, 'trace_rays_batch_optimized'):
                    # 使用优化版本
                    results = tracer.trace_rays_batch_optimized(ray_configs)
                else:
                    # 使用普通版本
                    results = []
                    for config in ray_configs:
                        trajectory = tracer.trace_single_ray(config)
                        results.append(trajectory)
                
                # 分析结果
                scenario_result = {
                    'mass': mass,
                    'num_rays': len(results),
                    'captured': sum(1 for r in results if r.get('ray_type') == 'CAPTURED'),
                    'strong_deflection': sum(1 for r in results if r.get('ray_type') == 'STRONG_DEFLECTION'),
                    'weak_deflection': sum(1 for r in results if r.get('ray_type') == 'WEAK_DEFLECTION')
                }
                
                all_results.append(scenario_result)
                
                # 定期保存中间结果
                if (i + 1) % 10 == 0:
                    self._save_intermediate_results(all_results, f"simulation_checkpoint_{i+1}.json")
                
                # 内存管理
                if i % 20 == 0:
                    gc.collect()
        
        finally:
            self.analyzer.stop_profiling()
            self.analyzer.stop_monitoring()
        
        # 生成最终报告
        self._generate_simulation_report(all_results)
        
        return all_results
    
    def _generate_ray_configs(self, mass, num_rays):
        """生成光线配置"""
        # 根据黑洞大小调整光线分布
        horizon_radius = 2.0 * mass  # 几何单位
        
        configs = []
        for i in range(num_rays):
            # 分布在不同半径
            radius = horizon_radius * (2.0 + 3.0 * np.random.random())
            angle = 2 * np.pi * np.random.random()
            
            position = [radius * np.cos(angle), -10.0, radius * np.sin(angle)]
            direction = [0, 1, 0]  # 指向黑洞
            
            config = {
                'position': np.array(position),
                'direction': np.array(direction),
                'mass': mass
            }
            configs.append(config)
        
        return configs
    
    def _save_intermediate_results(self, results, filename):
        """保存中间结果"""
        import json
        
        # 转换numpy数组为列表
        serializable_results = []
        for result in results:
            serializable_result = {}
            for key, value in result.items():
                if isinstance(value, (np.integer, np.floating)):
                    serializable_result[key] = float(value)
                else:
                    serializable_result[key] = value
            serializable_results.append(serializable_result)
        
        with open(filename, 'w') as f:
            json.dump(serializable_results, f)
        
        print(f"中间结果已保存到 {filename}")
    
    def _generate_simulation_report(self, results):
        """生成模拟报告"""
        # 分析数据
        masses = [r['mass'] for r in results]
        captured_rates = [r['captured'] / r['num_rays'] for r in results]
        strong_rates = [r['strong_deflection'] / r['num_rays'] for r in results]
        
        # 生成图表
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # 质量分布
        ax1.loglog(masses, captured_rates, 'o-', label='捕获率')
        ax1.set_xlabel('质量 (M☉)')
        ax1.set_ylabel('捕获率')
        ax1.set_title('黑洞质量与光线捕获率关系')
        ax1.grid(True, alpha=0.3)
        
        # 强偏折率
        ax2.loglog(masses, strong_rates, 's-', color='orange', label='强偏折率')
        ax2.set_xlabel('质量 (M☉)')
        ax2.set_ylabel('强偏折率')
        ax2.set_title('黑洞质量与强偏折率关系')
        ax2.grid(True, alpha=0.3)
        
        # 总偏折率
        total_rates = [cr + sr for cr, sr in zip(captured_rates, strong_rates)]
        ax3.loglog(masses, total_rates, '^-', color='red', label='总偏折率')
        ax3.set_xlabel('质量 (M☉)')
        ax3.set_ylabel('总偏折率')
        ax3.set_title('黑洞质量与总偏折率关系')
        ax3.grid(True, alpha=0.3)
        
        # 性能分析
        self.analyzer.plot_performance("large_scale_performance.png")
        
        plt.tight_layout()
        plt.savefig('large_scale_simulation_results.png', dpi=300, bbox_inches='tight')
        
        # 生成详细报告
        with open('large_scale_simulation_report.txt', 'w') as f:
            f.write("大规模黑洞模拟报告\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"模拟参数:\n")
            f.write(f"  场景数量: {len(results)}\n")
            f.write(f"  质量范围: {min(masses):.2e} - {max(masses):.2e} M☉\n")
            f.write(f"  总光线数: {sum(r['num_rays'] for r in results)}\n\n")
            
            f.write("性能统计:\n")
            performance_report = self.analyzer.get_profile_results()
            f.write(performance_report)
        
        print("大规模模拟完成！")
        print("结果文件:")
        print("  - large_scale_simulation_results.png")
        print("  - large_scale_performance.png")
        print("  - large_scale_simulation_report.txt")

# 使用大规模模拟
if __name__ == "__main__":
    config = {
        'use_gpu': HAS_GPU,
        'batch_size': 500,
        'memory_limit_mb': 2000
    }
    
    simulator = LargeScaleSimulation(config)
    
    # 运行大规模模拟
    results = simulator.run_massive_simulation(
        num_scenarios=20,  # 减少场景数量以便快速测试
        rays_per_scenario=500
    )
```

---

*性能优化指南最后更新: 2025年10月30日*