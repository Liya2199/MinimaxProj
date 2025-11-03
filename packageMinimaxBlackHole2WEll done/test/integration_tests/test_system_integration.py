#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统集成测试
测试黑洞模拟系统的完整工作流程和各模块间的协作
"""

import unittest
import numpy as np
import os
import sys
import subprocess
import tempfile
import shutil
from typing import Dict, List, Tuple, Optional

# 添加代码路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../../code/python'))

from black_hole_physics import BlackHolePhysics
from core import BlackHoleSimulation
from blackhole_3d_renderer import BlackHole3DRenderer
from animation_renderer import AnimationRenderer
from export_manager import ExportManager
from data_converter import DataConverter
from config import Config
from error_handler import ErrorHandler

class TestSystemIntegration(unittest.TestCase):
    """系统集成测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.temp_dir = tempfile.mkdtemp()
        self.config = Config()
        
    def tearDown(self):
        """清理测试环境"""
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
    
    def test_complete_simulation_workflow(self):
        """测试完整的模拟工作流程"""
        print("\n=== 完整模拟工作流程测试 ===")
        
        try:
            # 1. 物理参数计算
            print("步骤 1: 计算物理参数...")
            bh_mass = 4.3e6 * self.physics.M_sun  # 人马座A*
            rs = self.physics.mass_to_schwarzschild_radius(bh_mass)
            photon_sphere = self.physics.photon_sphere_radius(bh_mass)
            isco = self.physics.innermost_stable_circular_orbit(bh_mass)
            
            print(f"  黑洞质量: {bh_mass:.2e} kg")
            print(f"  史瓦西半径: {rs:.2e} m")
            print(f"  光子球半径: {photon_sphere:.2e} m")
            print(f"  ISCO半径: {isco:.2e} m")
            
            # 验证物理参数的一致性
            self.assertAlmostEqual(photon_sphere, 1.5 * rs, places=6)
            self.assertAlmostEqual(isco, 3.0 * rs, places=6)
            
            # 2. 模拟设置和运行
            print("步骤 2: 设置和运行模拟...")
            simulation = BlackHoleSimulation()
            simulation.set_black_hole_mass(bh_mass)
            simulation.set_time_step(0.01)
            simulation.set_simulation_time(10.0)
            
            # 添加测试粒子
            simulation.add_test_particle(
                initial_position=[10 * rs, 0, 0],
                initial_velocity=[0, 0.01, 0],
                mass=1.0
            )
            
            # 运行模拟
            simulation_results = simulation.run_simulation(100)
            self.assertIsNotNone(simulation_results)
            self.assertIn('positions', simulation_results)
            self.assertIn('times', simulation_results)
            
            print(f"  模拟步数: {len(simulation_results['times'])}")
            print(f"  最终位置: {simulation_results['positions'][-1]}")
            
            # 3. 数据转换和导出
            print("步骤 3: 数据转换和导出...")
            converter = DataConverter()
            export_manager = ExportManager()
            
            # 转换模拟数据
            exported_data = converter.convert_simulation_results(simulation_results)
            
            # 导出为不同格式
            csv_path = os.path.join(self.temp_dir, 'simulation_results.csv')
            json_path = os.path.join(self.temp_dir, 'simulation_results.json')
            
            self.assertTrue(export_manager.export_data_as_csv(exported_data, csv_path))
            self.assertTrue(export_manager.export_data(exported_data, json_path))
            
            self.assertTrue(os.path.exists(csv_path))
            self.assertTrue(os.path.exists(json_path))
            
            # 4. 可视化生成
            print("步骤 4: 生成可视化...")
            try:
                from blackhole_visualization import BlackHoleVisualization
                viz = BlackHoleVisualization()
                
                # 生成轨道图
                orbit_path = os.path.join(self.temp_dir, 'orbit_visualization.png')
                fig = viz.plot_orbit_trajectory(
                    simulation_results['positions'],
                    bh_mass
                )
                fig.savefig(orbit_path, dpi=150, bbox_inches='tight')
                
                self.assertTrue(os.path.exists(orbit_path))
                print(f"  轨道图保存至: {orbit_path}")
                
            except ImportError:
                print("  跳过可视化步骤 - 模块不可用")
            
            print("✅ 完整工作流程测试成功")
            
        except ImportError as e:
            self.skipTest(f"某些模块不可用: {e}")
    
    def test_python_cpp_integration(self):
        """测试Python-C++集成"""
        print("\n=== Python-C++集成测试 ===")
        
        # 检查C++扩展是否可用
        try:
            import ctypes
            cpp_lib_path = os.path.join(
                os.path.dirname(__file__), 
                '../../code/cpp/blackhole/build/libblackhole.so'
            )
            
            if os.path.exists(cpp_lib_path):
                lib = ctypes.CDLL(cpp_lib_path)
                
                # 测试C++函数调用
                mass = ctypes.c_double(1.989e30)
                rs_ptr = ctypes.c_double()
                
                # 这里需要根据实际的C++ API调整
                # lib.calculate_schwarzschild_radius.restype = ctypes.c_double
                # rs = lib.calculate_schwarzschild_radius(mass)
                
                print("  C++库加载成功")
                # self.assertGreater(rs, 0.0)
                
            else:
                print("  C++库不存在，跳过集成测试")
                self.skipTest("C++库不存在")
                
        except OSError as e:
            self.skipTest(f"C++库加载失败: {e}")
        except ImportError:
            self.skipTest("ctypes模块不可用")
    
    def test_multi_black_hole_simulation(self):
        """测试多黑洞系统模拟"""
        print("\n=== 多黑洞系统模拟测试 ===")
        
        try:
            simulation = BlackHoleSimulation()
            
            # 设置两个黑洞
            bh1_mass = 1.989e30  # 太阳质量
            bh2_mass = 1.0e30   # 0.5太阳质量
            
            simulation.set_black_hole_mass(bh1_mass)
            simulation.add_second_black_hole(bh2_mass, [1000 * self.physics.mass_to_schwarzschild_radius(bh1_mass), 0, 0])
            
            # 添加测试粒子
            simulation.add_test_particle(
                initial_position=[500 * self.physics.mass_to_schwarzschild_radius(bh1_mass), 0, 0],
                initial_velocity=[0, 0.005, 0],
                mass=1.0
            )
            
            # 运行模拟
            results = simulation.run_simulation(50)
            
            # 验证结果
            self.assertIsNotNone(results)
            self.assertGreater(len(results['positions']), 0)
            
            # 验证粒子没有进入任一黑洞的事件视界
            bh1_rs = self.physics.mass_to_schwarzschild_radius(bh1_mass)
            bh2_rs = self.physics.mass_to_schwarzschild_radius(bh2_mass)
            
            for pos in results['positions']:
                # 检查距离黑洞1的距离
                dist_bh1 = np.linalg.norm(pos[:3])
                dist_bh2 = np.linalg.norm(pos[:3] - np.array([1000 * bh1_rs, 0, 0]))
                
                self.assertGreater(dist_bh1, 1.1 * bh1_rs, "粒子进入黑洞1的事件视界")
                self.assertGreater(dist_bh2, 1.1 * bh2_rs, "粒子进入黑洞2的事件视界")
            
            print("  多黑洞模拟成功完成")
            
        except ImportError:
            self.skipTest("模拟模块不可用")
    
    def test_data_consistency_across_modules(self):
        """测试模块间数据一致性"""
        print("\n=== 模块间数据一致性测试 ===")
        
        # 定义相同的黑洞参数
        test_mass = 1.0 * self.physics.M_sun
        rs_expected = 2 * self.physics.G * test_mass / (self.physics.c ** 2)
        
        # 1. Python物理模块计算
        rs_python = self.physics.mass_to_schwarzschild_radius(test_mass)
        
        # 2. 尝试C++模块计算（如果可用）
        rs_cpp = None
        try:
            # 这里可以添加C++模块的计算
            pass
        except:
            pass
        
        # 3. 验证一致性
        if rs_cpp is not None:
            relative_error = abs(rs_python - rs_cpp) / rs_expected
            self.assertLess(relative_error, 1e-6, "Python和C++计算结果不一致")
        else:
            # 仅与理论值比较
            relative_error = abs(rs_python - rs_expected) / rs_expected
            self.assertLess(relative_error, 1e-6, "Python计算结果与理论值不一致")
        
        print(f"  史瓦西半径 - 理论值: {rs_expected:.6e}")
        print(f"  史瓦西半径 - Python: {rs_python:.6e}")
        if rs_cpp:
            print(f"  史瓦西半径 - C++: {rs_cpp:.6e}")
    
    def test_error_propagation_and_handling(self):
        """测试错误传播和处理"""
        print("\n=== 错误传播和处理测试 ===")
        
        error_handler = ErrorHandler()
        
        # 测试无效输入处理
        test_cases = [
            (-1.0, "负质量"),
            (0.0, "零质量"),
            (float('inf'), "无穷大质量"),
        ]
        
        for invalid_mass, description in test_cases:
            with self.assertRaises((ValueError, ZeroDivisionError)):
                self.physics.mass_to_schwarzschild_radius(invalid_mass)
            print(f"  {description}正确触发错误")
        
        # 测试模拟模块的错误处理
        try:
            simulation = BlackHoleSimulation()
            simulation.set_black_hole_mass(-1.0)  # 无效质量
            
            with self.assertRaises(ValueError):
                simulation.run_simulation(1)
            
            print("  模拟模块错误处理正常")
            
        except ImportError:
            print("  跳过模拟错误处理测试")
    
    def test_performance_under_load(self):
        """测试负载下的性能"""
        print("\n=== 负载性能测试 ===")
        
        import time
        
        # 测试大量物理计算的性能
        start_time = time.perf_counter()
        
        masses = [i * self.physics.M_sun for i in range(1, 1001)]  # 1000个质量值
        
        for mass in masses:
            rs = self.physics.mass_to_schwarzschild_radius(mass)
            photon_sphere = self.physics.photon_sphere_radius(mass)
            isco = self.physics.innermost_stable_circular_orbit(mass)
        
        end_time = time.perf_counter()
        total_time = end_time - start_time
        
        print(f"  1000次物理计算耗时: {total_time:.2f} 秒")
        print(f"  平均每次计算耗时: {total_time/3000:.4f} 秒")
        
        # 性能应该满足要求
        self.assertLess(total_time, 5.0, "物理计算性能不满足要求")  # 5秒内完成
    
    def test_concurrent_operations(self):
        """测试并发操作"""
        print("\n=== 并发操作测试 ===")
        
        import threading
        import queue
        
        results_queue = queue.Queue()
        
        def physics_worker(worker_id, masses, queue):
            """物理计算工作线程"""
            worker_results = []
            for mass in masses:
                rs = self.physics.mass_to_schwarzschild_radius(mass)
                worker_results.append((mass, rs))
            queue.put((worker_id, worker_results))
        
        # 创建4个工作线程
        masses_per_worker = 100
        masses = [i * self.physics.M_sun for i in range(1, masses_per_worker * 4 + 1)]
        
        threads = []
        for i in range(4):
            start_idx = i * masses_per_worker
            end_idx = (i + 1) * masses_per_worker
            worker_masses = masses[start_idx:end_idx]
            
            thread = threading.Thread(target=physics_worker, args=(i, worker_masses, results_queue))
            threads.append(thread)
            thread.start()
        
        # 等待所有线程完成
        for thread in threads:
            thread.join()
        
        # 收集结果
        all_results = []
        while not results_queue.empty():
            worker_id, worker_results = results_queue.get()
            all_results.extend(worker_results)
        
        # 验证结果
        self.assertEqual(len(all_results), len(masses))
        
        # 验证结果的正确性
        for mass, rs in all_results:
            expected_rs = 2 * self.physics.G * mass / (self.physics.c ** 2)
            self.assertAlmostEqual(rs, expected_rs, places=6)
        
        print(f"  并发处理 {len(masses)} 个计算，成功完成")

class TestSystemConfiguration(unittest.TestCase):
    """系统配置测试类"""
    
    def test_configuration_loading(self):
        """测试配置加载"""
        print("\n=== 配置加载测试 ===")
        
        # 创建测试配置
        test_config = {
            'physics': {
                'G': 6.67430e-11,
                'c': 299792458.0,
                'M_sun': 1.989e30,
            },
            'simulation': {
                'default_time_step': 0.01,
                'max_steps': 10000,
                'tolerance': 1e-10,
            },
            'visualization': {
                'default_dpi': 150,
                'color_scheme': 'viridis',
                'figure_size': (10, 8),
            }
        }
        
        # 保存配置到临时文件
        temp_config_file = os.path.join(tempfile.mkdtemp(), 'test_config.json')
        import json
        with open(temp_config_file, 'w') as f:
            json.dump(test_config, f, indent=2)
        
        # 加载配置
        loaded_config = Config(config_file=temp_config_file)
        
        # 验证配置
        self.assertEqual(loaded_config.physics['G'], 6.67430e-11)
        self.assertEqual(loaded_config.simulation['default_time_step'], 0.01)
        self.assertEqual(loaded_config.visualization['default_dpi'], 150)
        
        print("  配置加载成功")
    
    def test_configuration_validation(self):
        """测试配置验证"""
        print("\n=== 配置验证测试 ===")
        
        # 无效配置
        invalid_configs = [
            {
                'physics': {'G': -6.67430e-11},  # 负值
                'simulation': {'default_time_step': 0},
                'visualization': {'default_dpi': -100},
            },
            {
                'physics': {'c': -299792458.0},  # 负值
                'simulation': {'max_steps': -1000},
            },
        ]
        
        for i, invalid_config in enumerate(invalid_configs):
            config = Config(config_dict=invalid_config)
            is_valid = config.validate()
            self.assertFalse(is_valid, f"无效配置 {i+1} 未被检测到")
            print(f"  无效配置 {i+1} 正确被拒绝")
    
    def test_environment_compatibility(self):
        """测试环境兼容性"""
        print("\n=== 环境兼容性测试 ===")
        
        # 检查Python版本
        python_version = sys.version_info
        self.assertGreaterEqual(python_version.major, 3)
        self.assertGreaterEqual(python_version.minor, 6)
        
        print(f"  Python版本: {python_version.major}.{python_version.minor}.{python_version.micro}")
        
        # 检查必需的包
        required_packages = ['numpy', 'matplotlib']
        for package in required_packages:
            try:
                __import__(package)
                print(f"  ✅ {package} 可用")
            except ImportError:
                print(f"  ❌ {package} 不可用")
                self.fail(f"必需的包 {package} 不可用")
        
        # 检查可选包
        optional_packages = ['scipy', 'mayavi', 'imageio']
        for package in optional_packages:
            try:
                __import__(package)
                print(f"  ✅ {package} 可用 (可选)")
            except ImportError:
                print(f"  ⚠️  {package} 不可用 (可选)")

def run_system_integration_tests():
    """运行所有系统集成测试"""
    print("开始系统集成测试...")
    
    # 创建测试套件
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestSystemIntegration))
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestSystemConfiguration))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 输出测试结果摘要
    print("\n" + "="*60)
    print("系统集成测试结果摘要")
    print("="*60)
    print(f"总测试数: {result.testsRun}")
    print(f"成功测试数: {result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped)}")
    print(f"失败测试数: {len(result.failures)}")
    print(f"错误测试数: {len(result.errors)}")
    print(f"跳过测试数: {len(result.skipped)}")
    
    # 计算成功率
    success_rate = (result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100
    print(f"成功率: {success_rate:.1f}%")
    
    if result.failures:
        print("\n失败的测试:")
        for test, traceback in result.failures:
            print(f"  - {test}")
    
    if result.errors:
        print("\n错误的测试:")
        for test, traceback in result.errors:
            print(f"  - {test}")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_system_integration_tests()
    exit(0 if success else 1)