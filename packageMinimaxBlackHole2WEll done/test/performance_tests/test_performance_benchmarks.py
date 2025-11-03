#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
性能基准测试和内存泄漏检测
测试黑洞模拟系统的性能和内存使用情况
"""

import unittest
import time
import psutil
import gc
import sys
import os
import tracemalloc
from memory_profiler import profile
import subprocess
import json
from typing import Dict, List, Tuple

# 添加代码路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../../code/python'))

from black_hole_physics import BlackHolePhysics
from core import BlackHoleSimulation
from blackhole_3d_renderer import BlackHole3DRenderer

class PerformanceBenchmark(unittest.TestCase):
    """性能基准测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.process = psutil.Process()
        
        # 清理内存
        gc.collect()
        
        # 记录初始内存使用
        self.initial_memory = self.process.memory_info().rss / 1024 / 1024  # MB
        
    def test_physics_calculation_performance(self):
        """测试物理计算性能"""
        print("\n=== 物理计算性能测试 ===")
        
        # 测试不同质量的计算性能
        test_masses = [
            1.0,        # 1 M☉
            10.0,       # 10 M☉
            100.0,      # 100 M☉
            1000.0,     # 1000 M☉
            1e6,        # 10^6 M☉
            1e9,        # 10^9 M☉
        ]
        
        iterations = 10000  # 每次测试的迭代次数
        
        performance_results = {}
        
        for mass_msun in test_masses:
            mass_kg = mass_msun * self.physics.M_sun
            
            # 测试史瓦西半径计算
            start_time = time.perf_counter()
            for _ in range(iterations):
                _ = self.physics.mass_to_schwarzschild_radius(mass_kg)
            end_time = time.perf_counter()
            
            schwarzschild_time = end_time - start_time
            
            # 测试光子球半径计算
            start_time = time.perf_counter()
            for _ in range(iterations):
                _ = self.physics.photon_sphere_radius(mass_kg)
            end_time = time.perf_counter()
            
            photon_sphere_time = end_time - start_time
            
            # 测试ISCO计算
            start_time = time.perf_counter()
            for _ in range(iterations):
                _ = self.physics.innermost_stable_circular_orbit(mass_kg)
            end_time = time.perf_counter()
            
            isco_time = end_time - start_time
            
            # 测试光线偏折角计算
            impact_param = 10 * self.physics.mass_to_schwarzschild_radius(mass_kg)
            start_time = time.perf_counter()
            for _ in range(iterations):
                _ = self.physics.light_deflection_angle(mass_kg, impact_param)
            end_time = time.perf_counter()
            
            deflection_time = end_time - start_time
            
            # 记录结果
            performance_results[mass_msun] = {
                'schwarzschild_time_ms': schwarzschild_time * 1000 / iterations,
                'photon_sphere_time_ms': photon_sphere_time * 1000 / iterations,
                'isco_time_ms': isco_time * 1000 / iterations,
                'deflection_time_ms': deflection_time * 1000 / iterations,
            }
            
            print(f"质量: {mass_msun:.2e} M☉")
            print(f"  史瓦西半径: {schwarzschild_time * 1000 / iterations:.4f} ms/计算")
            print(f"  光子球: {photon_sphere_time * 1000 / iterations:.4f} ms/计算")
            print(f"  ISCO: {isco_time * 1000 / iterations:.4f} ms/计算")
            print(f"  光线偏折: {deflection_time * 1000 / iterations:.4f} ms/计算")
        
        # 保存性能基准数据
        with open('/workspace/test/performance_tests/physics_performance.json', 'w') as f:
            json.dump(performance_results, f, indent=2)
        
        # 验证性能在合理范围内（每个计算 < 1ms）
        for mass_results in performance_results.values():
            for test_name, time_ms in mass_results.items():
                self.assertLess(time_ms, 1.0, f"{test_name} 性能测试失败: {time_ms:.4f} ms")
    
    def test_simulation_performance(self):
        """测试模拟性能"""
        print("\n=== 模拟性能测试 ===")
        
        try:
            # 创建模拟对象
            simulation = BlackHoleSimulation()
            simulation.set_black_hole_mass(1.989e30)  # 太阳质量
            simulation.set_test_particle_mass(1.0)    # 1 kg
            
            # 测试不同步长的性能
            step_sizes = [0.1, 0.01, 0.001, 0.0001]
            simulation_steps = 1000
            
            performance_results = {}
            
            for step_size in step_sizes:
                simulation.set_time_step(step_size)
                
                # 性能测试
                start_time = time.perf_counter()
                simulation.run_simulation(simulation_steps)
                end_time = time.perf_counter()
                
                simulation_time = end_time - start_time
                memory_usage = self.process.memory_info().rss / 1024 / 1024  # MB
                
                performance_results[step_size] = {
                    'total_time_ms': simulation_time * 1000,
                    'time_per_step_ms': simulation_time * 1000 / simulation_steps,
                    'memory_usage_mb': memory_usage,
                    'memory_increase_mb': memory_usage - self.initial_memory,
                }
                
                print(f"步长: {step_size}")
                print(f"  总时间: {simulation_time * 1000:.2f} ms")
                print(f"  每步时间: {simulation_time * 1000 / simulation_steps:.4f} ms")
                print(f"  内存使用: {memory_usage:.2f} MB")
            
            # 保存性能数据
            with open('/workspace/test/performance_tests/simulation_performance.json', 'w') as f:
                json.dump(performance_results, f, indent=2)
                
        except ImportError:
            print("跳过模拟性能测试 - 模拟模块不可用")
    
    def test_rendering_performance(self):
        """测试渲染性能"""
        print("\n=== 渲染性能测试 ===")
        
        try:
            renderer = BlackHole3DRenderer()
            
            # 测试不同分辨率的渲染性能
            resolutions = [
                (100, 100),
                (200, 200),
                (500, 500),
                (1000, 1000),
            ]
            
            # 设置黑洞参数
            renderer.set_black_hole_radius(100.0)
            renderer.set_camera_distance(500.0)
            
            performance_results = {}
            
            for width, height in resolutions:
                renderer.set_canvas_size(width, height)
                
                # 渲染测试
                start_time = time.perf_counter()
                image = renderer.render_frame()
                end_time = time.perf_counter()
                
                render_time = end_time - start_time
                memory_usage = self.process.memory_info().rss / 1024 / 1024  # MB
                
                performance_results[f"{width}x{height}"] = {
                    'render_time_ms': render_time * 1000,
                    'memory_usage_mb': memory_usage,
                    'pixels_per_ms': (width * height) / (render_time * 1000),
                }
                
                print(f"分辨率: {width}x{height}")
                print(f"  渲染时间: {render_time * 1000:.2f} ms")
                print(f"  像素/毫秒: {(width * height) / (render_time * 1000):.2f}")
            
            # 保存渲染性能数据
            with open('/workspace/test/performance_tests/rendering_performance.json', 'w') as f:
                json.dump(performance_results, f, indent=2)
                
        except ImportError:
            print("跳过渲染性能测试 - 渲染模块不可用")
    
    def test_memory_usage_stability(self):
        """测试内存使用稳定性"""
        print("\n=== 内存使用稳定性测试 ===")
        
        # 内存监控
        memory_samples = []
        
        # 执行大量计算
        for i in range(100):
            # 物理计算
            mass = (i + 1) * self.physics.M_sun
            rs = self.physics.mass_to_schwarzschild_radius(mass)
            photon_sphere = self.physics.photon_sphere_radius(mass)
            isco = self.physics.innermost_stable_circular_orbit(mass)
            
            # 记录内存使用
            current_memory = self.process.memory_info().rss / 1024 / 1024
            memory_samples.append(current_memory)
            
            # 每10次迭代清理一次垃圾回收
            if i % 10 == 0:
                gc.collect()
        
        # 分析内存使用趋势
        memory_trend = []
        for i in range(1, len(memory_samples)):
            trend = memory_samples[i] - memory_samples[i-1]
            memory_trend.append(trend)
        
        avg_memory_change = sum(memory_trend) / len(memory_trend)
        max_memory_increase = max(memory_trend)
        
        print(f"平均内存变化: {avg_memory_change:.2f} MB")
        print(f"最大内存增长: {max_memory_increase:.2f} MB")
        print(f"最终内存使用: {memory_samples[-1]:.2f} MB")
        
        # 验证内存使用没有持续增长
        self.assertLess(abs(avg_memory_change), 0.1, "内存使用不稳定")
        
        # 保存内存使用数据
        memory_data = {
            'samples': memory_samples,
            'trend': memory_trend,
            'average_change': avg_memory_change,
            'max_increase': max_memory_increase,
        }
        
        with open('/workspace/test/performance_tests/memory_stability.json', 'w') as f:
            json.dump(memory_data, f, indent=2)

class MemoryLeakDetection(unittest.TestCase):
    """内存泄漏检测测试"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        gc.collect()  # 强制垃圾回收
        
    def test_memory_leak_basic(self):
        """基础内存泄漏测试"""
        print("\n=== 基础内存泄漏测试 ===")
        
        # 记录初始内存状态
        tracemalloc.start()
        initial_snapshot = tracemalloc.take_snapshot()
        
        # 执行大量计算
        for i in range(1000):
            mass = (i + 1) * 1e6 * self.physics.M_sun
            
            # 各种物理计算
            rs = self.physics.mass_to_schwarzschild_radius(mass)
            photon_sphere = self.physics.photon_sphere_radius(mass)
            isco = self.physics.innermost_stable_circular_orbit(mass)
            redshift = self.physics.gravitational_redshift(mass, 10 * rs)
            deflection = self.physics.light_deflection_angle(mass, 5 * rs)
            
            # 清理中间变量
            del rs, photon_sphere, isco, redshift, deflection
        
        # 强制垃圾回收
        gc.collect()
        
        # 记录最终内存状态
        final_snapshot = tracemalloc.take_snapshot()
        top_stats = final_snapshot.compare_to(initial_snapshot, 'lineno')
        
        # 分析内存泄漏
        total_memory_diff = 0
        for stat in top_stats:
            total_memory_diff += stat.size_diff
        
        print(f"总内存变化: {total_memory_diff / 1024:.2f} KB")
        
        # 内存增长应该小于5MB
        self.assertLess(total_memory_diff / 1024 / 1024, 5.0, 
                       "可能存在内存泄漏")
        
        tracemalloc.stop()
    
    def test_object_creation_cleanup(self):
        """测试对象创建和清理"""
        print("\n=== 对象创建清理测试 ===")
        
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # 大量创建和销毁对象
        for i in range(100):
            # 创建物理计算对象
            physics_instances = [BlackHolePhysics() for _ in range(10)]
            
            # 执行计算
            for physics in physics_instances:
                mass = self.physics.M_sun
                _ = physics.mass_to_schwarzschild_radius(mass)
                _ = physics.photon_sphere_radius(mass)
            
            # 清理对象
            del physics_instances
        
        gc.collect()
        final_objects = len(gc.get_objects())
        object_diff = final_objects - initial_objects
        
        print(f"对象数量变化: {object_diff}")
        
        # 对象数量应该基本保持稳定
        self.assertLess(abs(object_diff), 100, "可能存在内存泄漏")

class IntegrationPerformanceTest(unittest.TestCase):
    """集成性能测试"""
    
    def test_end_to_end_performance(self):
        """端到端性能测试"""
        print("\n=== 端到端性能测试 ===")
        
        # 模拟完整的黑洞模拟流程
        start_time = time.perf_counter()
        
        # 1. 物理参数计算
        physics = BlackHolePhysics()
        bh_mass = 4.3e6 * physics.M_sun  # 人马座A*
        
        rs = physics.mass_to_schwarzschild_radius(bh_mass)
        photon_sphere = physics.photon_sphere_radius(bh_mass)
        isco = physics.innermost_stable_circular_orbit(bh_mass)
        
        # 2. 模拟运行
        try:
            simulation = BlackHoleSimulation()
            simulation.set_black_hole_mass(bh_mass)
            simulation.set_time_step(0.01)
            simulation.run_simulation(100)
        except ImportError:
            print("跳过模拟步骤")
        
        # 3. 渲染测试
        try:
            renderer = BlackHole3DRenderer()
            renderer.set_canvas_size(200, 200)
            renderer.set_black_hole_radius(rs)
            _ = renderer.render_frame()
        except ImportError:
            print("跳过渲染步骤")
        
        end_time = time.perf_counter()
        total_time = end_time - start_time
        
        print(f"端到端执行时间: {total_time * 1000:.2f} ms")
        
        # 端到端执行时间应该小于1秒
        self.assertLess(total_time, 1.0, "端到端性能测试失败")
        
        # 保存性能报告
        performance_report = {
            'total_time_ms': total_time * 1000,
            'physics_calculations': 3,  # rs, photon_sphere, isco
            'simulation_steps': 100,
            'rendering': True,
        }
        
        with open('/workspace/test/performance_tests/end_to_end_performance.json', 'w') as f:
            json.dump(performance_report, f, indent=2)

def run_performance_benchmarks():
    """运行所有性能基准测试"""
    print("开始性能基准测试...")
    
    # 创建测试套件
    suite = unittest.TestSuite()
    
    # 添加测试
    suite.addTest(PerformanceBenchmark('test_physics_calculation_performance'))
    suite.addTest(PerformanceBenchmark('test_simulation_performance'))
    suite.addTest(PerformanceBenchmark('test_rendering_performance'))
    suite.addTest(PerformanceBenchmark('test_memory_usage_stability'))
    
    suite.addTest(MemoryLeakDetection('test_memory_leak_basic'))
    suite.addTest(MemoryLeakDetection('test_object_creation_cleanup'))
    
    suite.addTest(IntegrationPerformanceTest('test_end_to_end_performance'))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 生成性能报告
    generate_performance_report(result)
    
    return result.wasSuccessful()

def generate_performance_report(test_result):
    """生成性能测试报告"""
    print("\n" + "="*60)
    print("性能基准测试报告")
    print("="*60)
    
    if test_result.wasSuccessful():
        print("✅ 所有性能测试通过")
    else:
        print("❌ 存在性能测试失败")
    
    print(f"总测试数: {test_result.testsRun}")
    print(f"成功测试数: {test_result.testsRun - len(test_result.failures) - len(test_result.errors)}")
    print(f"失败测试数: {len(test_result.failures)}")
    print(f"错误测试数: {len(test_result.errors)}")
    
    # 检查性能数据文件
    performance_files = [
        'physics_performance.json',
        'simulation_performance.json', 
        'rendering_performance.json',
        'memory_stability.json',
        'end_to_end_performance.json'
    ]
    
    print("\n性能数据文件:")
    for filename in performance_files:
        filepath = f'/workspace/test/performance_tests/{filename}'
        if os.path.exists(filepath):
            print(f"  ✅ {filename}")
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    print(f"    数据条数: {len(data) if isinstance(data, dict) else 'N/A'}")
            except:
                print(f"    数据读取错误")
        else:
            print(f"  ❌ {filename}")

if __name__ == '__main__':
    success = run_performance_benchmarks()
    exit(0 if success else 1)