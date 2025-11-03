#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python可视化和集成测试
测试Python端的可视化和模块集成功能
"""

import unittest
import numpy as np
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt
import os
import sys
import tempfile
from unittest.mock import Mock, patch, MagicMock

# 添加代码路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../../code/python'))

from black_hole_physics import BlackHolePhysics
from blackhole_visualization import BlackHoleVisualization
from blackhole_3d_renderer import BlackHole3DRenderer
from animation_renderer import AnimationRenderer
from export_manager import ExportManager
from config import Config
from error_handler import ErrorHandler

class TestBlackHoleVisualization(unittest.TestCase):
    """黑洞可视化测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.temp_dir = tempfile.mkdtemp()
        self.visualization = BlackHoleVisualization()
        
    def test_visualization_initialization(self):
        """测试可视化初始化"""
        print("\n=== 可视化初始化测试 ===")
        
        # 测试默认配置
        viz = BlackHoleVisualization()
        self.assertIsNotNone(viz.fig)
        self.assertIsNotNone(viz.ax)
        
        # 测试自定义配置
        custom_config = {
            'figure_size': (10, 8),
            'dpi': 150,
            'color_map': 'viridis'
        }
        
        viz_custom = BlackHoleVisualization(config=custom_config)
        self.assertEqual(viz_custom.fig.get_figwidth(), 10)
        self.assertEqual(viz_custom.fig.get_figheight(), 8)
        
    def test_schwarzschild_radius_plot(self):
        """测试史瓦西半径绘图"""
        print("\n=== 史瓦西半径绘图测试 ===")
        
        # 生成测试数据
        masses = np.logspace(0, 9, 100) * self.physics.M_sun
        radii = [self.physics.mass_to_schwarzschild_radius(m) for m in masses]
        radii_km = [r / 1000 for r in radii]
        
        # 执行绘图
        fig, ax = self.visualization.plot_schwarzschild_radius(masses, radii_km)
        
        # 验证图形对象
        self.assertIsNotNone(fig)
        self.assertIsNotNone(ax)
        self.assertEqual(len(ax.lines), 1)  # 应该有一条线
        self.assertEqual(len(ax.collections), 1)  # 应该有数据点集合
        
        # 验证数据正确性
        line = ax.lines[0]
        x_data = line.get_xdata()
        y_data = line.get_ydata()
        
        self.assertEqual(len(x_data), len(masses))
        self.assertEqual(len(y_data), len(radii_km))
        
        # 验证图形属性
        self.assertEqual(ax.get_xlabel(), '质量 (M☉)')
        self.assertEqual(ax.get_ylabel(), '史瓦西半径 (km)')
        
        # 保存测试图片
        output_path = os.path.join(self.temp_dir, 'schwarzschild_radius_test.png')
        fig.savefig(output_path, dpi=100, bbox_inches='tight')
        self.assertTrue(os.path.exists(output_path))
        
    def test_photon_sphere_analysis(self):
        """测试光子球分析绘图"""
        print("\n=== 光子球分析测试 ===")
        
        # 生成测试数据
        mass = self.physics.M_sun
        rs = self.physics.mass_to_schwarzschild_radius(mass)
        
        # 测试不同碰撞参数下的光线偏折
        impact_params = np.linspace(0.5 * rs, 10 * rs, 50)
        deflection_angles = [self.physics.light_deflection_angle(mass, b) for b in impact_params]
        
        # 执行绘图
        fig, ax = self.visualization.plot_photon_sphere_analysis(impact_params, deflection_angles, rs)
        
        self.assertIsNotNone(fig)
        self.assertIsNotNone(ax)
        
        # 验证光子球位置标记
        self.assertEqual(len(ax.lines), 1)  # 主曲线
        self.assertTrue(len(ax.axvline_calls) > 0)  # 应该有垂直线标记光子球
        
        # 保存测试图片
        output_path = os.path.join(self.temp_dir, 'photon_sphere_test.png')
        fig.savefig(output_path, dpi=100, bbox_inches='tight')
        self.assertTrue(os.path.exists(output_path))
        
    def test_3d_visualization(self):
        """测试3D可视化"""
        print("\n=== 3D可视化测试 ===")
        
        try:
            renderer = BlackHole3DRenderer()
            
            # 设置渲染参数
            renderer.set_canvas_size(200, 200)
            renderer.set_camera_position([0, 0, 500])
            renderer.set_black_hole_radius(100.0)
            
            # 执行渲染
            image = renderer.render_frame()
            
            # 验证输出
            self.assertIsNotNone(image)
            self.assertEqual(len(image.shape), 2)  # 应该是灰度图像
            
            # 验证图像尺寸
            self.assertEqual(image.shape[0], 200)
            self.assertEqual(image.shape[1], 200)
            
            # 验证像素值范围
            self.assertTrue(np.min(image) >= 0.0)
            self.assertTrue(np.max(image) <= 1.0)
            
            # 保存渲染结果
            output_path = os.path.join(self.temp_dir, '3d_render_test.png')
            renderer.save_frame(output_path)
            self.assertTrue(os.path.exists(output_path))
            
        except ImportError as e:
            self.skipTest(f"3D渲染模块不可用: {e}")
    
    def test_gravitational_lensing_simulation(self):
        """测试引力透镜效应模拟"""
        print("\n=== 引力透镜效应模拟测试 ===")
        
        # 设置黑洞参数
        bh_mass = self.physics.M_sun
        rs = self.physics.mass_to_schwarzschild_radius(bh_mass)
        
        # 模拟射线追踪
        source_x = -1000 * rs
        impact_params = np.linspace(-100 * rs, 100 * rs, 20)
        deflection_angles = []
        
        for b in impact_params:
            angle = self.physics.light_deflection_angle(bh_mass, abs(b))
            deflection_angles.append(angle)
        
        # 执行透镜效应绘图
        fig, ax = self.visualization.plot_gravitational_lensing(
            source_x, impact_params, deflection_angles, bh_mass
        )
        
        self.assertIsNotNone(fig)
        self.assertIsNotNone(ax)
        
        # 验证图形元素
        self.assertGreater(len(ax.lines), 0)  # 应该有射线线条
        
        # 保存测试图片
        output_path = os.path.join(self.temp_dir, 'lensing_test.png')
        fig.savefig(output_path, dpi=100, bbox_inches='tight')
        self.assertTrue(os.path.exists(output_path))

class TestAnimationSystem(unittest.TestCase):
    """动画系统测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.temp_dir = tempfile.mkdtemp()
        
    def test_animation_renderer_initialization(self):
        """测试动画渲染器初始化"""
        print("\n=== 动画渲染器初始化测试 ===")
        
        try:
            renderer = AnimationRenderer()
            
            # 测试基本设置
            renderer.set_frame_count(10)
            renderer.set_fps(24)
            renderer.set_output_directory(self.temp_dir)
            
            self.assertEqual(renderer.get_frame_count(), 10)
            self.assertEqual(renderer.get_fps(), 24)
            self.assertEqual(renderer.get_output_directory(), self.temp_dir)
            
        except ImportError as e:
            self.skipTest(f"动画渲染模块不可用: {e}")
    
    def test_orbit_animation_generation(self):
        """测试轨道动画生成"""
        print("\n=== 轨道动画生成测试 ===")
        
        try:
            renderer = AnimationRenderer()
            renderer.set_output_directory(self.temp_dir)
            renderer.set_frame_count(5)  # 少量帧用于测试
            
            # 设置黑洞参数
            bh_mass = self.physics.M_sun
            rs = self.physics.mass_to_schwarzschild_radius(bh_mass)
            
            # 设置轨道参数
            orbit_radius = 10 * rs
            orbit_period = 100.0  # 单位时间
            
            # 生成轨道动画
            frames = renderer.generate_orbit_animation(
                bh_mass, orbit_radius, orbit_period
            )
            
            # 验证帧生成
            self.assertIsNotNone(frames)
            self.assertEqual(len(frames), 5)
            
            # 验证每一帧
            for i, frame in enumerate(frames):
                self.assertIsNotNone(frame)
                self.assertEqual(len(frame.shape), 2)
                
                # 保存帧作为测试
                frame_path = os.path.join(self.temp_dir, f'orbit_frame_{i:03d}.png')
                plt.figure(figsize=(8, 6))
                plt.imshow(frame, cmap='viridis')
                plt.title(f'Orbit Frame {i}')
                plt.savefig(frame_path)
                plt.close()
                self.assertTrue(os.path.exists(frame_path))
            
        except ImportError as e:
            self.skipTest(f"动画模块不可用: {e}")
    
    def test_animation_export(self):
        """测试动画导出功能"""
        print("\n=== 动画导出测试 ===")
        
        try:
            renderer = AnimationRenderer()
            renderer.set_output_directory(self.temp_dir)
            
            # 创建测试帧
            test_frames = []
            for i in range(5):
                frame = np.random.rand(100, 100)
                test_frames.append(frame)
            
            # 导出为GIF
            gif_path = os.path.join(self.temp_dir, 'test_animation.gif')
            success = renderer.export_animation(test_frames, gif_path, 'gif')
            
            if success:
                self.assertTrue(os.path.exists(gif_path))
                self.assertGreater(os.path.getsize(gif_path), 1000)  # 文件应该有一定大小
            
        except ImportError as e:
            self.skipTest(f"动画模块不可用: {e}")

class TestExportSystem(unittest.TestCase):
    """导出系统测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.temp_dir = tempfile.mkdtemp()
        self.export_manager = ExportManager()
        
    def test_export_manager_initialization(self):
        """测试导出管理器初始化"""
        print("\n=== 导出管理器初始化测试 ===")
        
        manager = ExportManager()
        self.assertIsNotNone(manager.output_dir)
        self.assertIsNotNone(manager.supported_formats)
        
        # 验证支持的格式
        expected_formats = ['png', 'jpg', 'pdf', 'svg', 'mp4', 'gif']
        for fmt in expected_formats:
            self.assertIn(fmt, manager.supported_formats)
    
    def test_image_export(self):
        """测试图像导出"""
        print("\n=== 图像导出测试 ===")
        
        # 创建测试图像
        fig, ax = plt.subplots(figsize=(8, 6))
        x = np.linspace(0, 10, 100)
        y = np.sin(x)
        ax.plot(x, y)
        ax.set_title('Test Plot')
        
        # 测试不同格式导出
        formats = ['png', 'jpg', 'pdf']
        for fmt in formats:
            output_path = os.path.join(self.temp_dir, f'test_export.{fmt}')
            success = self.export_manager.export_figure(fig, output_path)
            
            self.assertTrue(success, f"导出{format}格式失败")
            self.assertTrue(os.path.exists(output_path))
            
            # 验证文件大小
            file_size = os.path.getsize(output_path)
            self.assertGreater(file_size, 1000, f"{fmt}文件太小")
        
        plt.close(fig)
    
    def test_data_export(self):
        """测试数据导出"""
        print("\n=== 数据导出测试 ===")
        
        # 创建测试数据
        test_data = {
            'masses': np.logspace(0, 9, 100) * self.physics.M_sun,
            'radii': [self.physics.mass_to_schwarzschild_radius(m) for m in np.logspace(0, 9, 100) * self.physics.M_sun],
            'constants': {
                'G': self.physics.G,
                'c': self.physics.c,
                'M_sun': self.physics.M_sun,
            }
        }
        
        # 测试JSON导出
        json_path = os.path.join(self.temp_dir, 'test_data.json')
        success = self.export_manager.export_data(test_data, json_path)
        self.assertTrue(success)
        self.assertTrue(os.path.exists(json_path))
        
        # 测试CSV导出
        csv_path = os.path.join(self.temp_dir, 'test_data.csv')
        success = self.export_manager.export_data_as_csv(test_data, csv_path)
        self.assertTrue(success)
        self.assertTrue(os.path.exists(csv_path))

class TestConfigurationSystem(unittest.TestCase):
    """配置系统测试类"""
    
    def test_config_initialization(self):
        """测试配置初始化"""
        print("\n=== 配置系统测试 ===")
        
        # 测试默认配置
        config = Config()
        self.assertIsNotNone(config.physics)
        self.assertIsNotNone(config.visualization)
        self.assertIsNotNone(config.simulation)
        
        # 验证配置加载
        self.assertIn('G', config.physics)
        self.assertIn('c', config.physics)
        self.assertIn('M_sun', config.physics)
    
    def test_config_validation(self):
        """测试配置验证"""
        print("\n=== 配置验证测试 ===")
        
        # 测试无效配置
        invalid_config = {
            'physics': {
                'G': -6.67430e-11,  # 负值应该无效
                'c': 299792458,
            }
        }
        
        config = Config(config_dict=invalid_config)
        validation_result = config.validate()
        self.assertFalse(validation_result)
    
    def test_config_save_load(self):
        """测试配置保存和加载"""
        print("\n=== 配置保存加载测试 ===")
        
        temp_config_file = os.path.join(tempfile.mkdtemp(), 'test_config.json')
        
        # 创建自定义配置
        config = Config()
        config.physics['custom_constant'] = 42.0
        config.visualization['custom_setting'] = 'test'
        
        # 保存配置
        config.save_to_file(temp_config_file)
        self.assertTrue(os.path.exists(temp_config_file))
        
        # 加载配置
        loaded_config = Config(config_file=temp_config_file)
        self.assertEqual(loaded_config.physics['custom_constant'], 42.0)
        self.assertEqual(loaded_config.visualization['custom_setting'], 'test')

class TestErrorHandling(unittest.TestCase):
    """错误处理测试类"""
    
    def test_error_handler_initialization(self):
        """测试错误处理器初始化"""
        print("\n=== 错误处理器测试 ===")
        
        handler = ErrorHandler()
        self.assertIsNotNone(handler.log_file)
        self.assertIsNotNone(handler.error_history)
    
    def test_error_capture(self):
        """测试错误捕获"""
        print("\n=== 错误捕获测试 ===")
        
        handler = ErrorHandler()
        
        # 模拟错误
        try:
            # 故意引发除零错误
            result = 1 / 0
        except ZeroDivisionError as e:
            handler.handle_error(e, "测试除零错误")
            self.assertGreater(len(handler.error_history), 0)
    
    def test_graceful_degradation(self):
        """测试优雅降级"""
        print("\n=== 优雅降级测试 ===")
        
        handler = ErrorHandler()
        
        # 测试模块不可用时的降级处理
        with patch.dict('sys.modules', {'nonexistent_module': None}):
            result = handler.handle_module_unavailable('nonexistent_module')
            self.assertFalse(result)  # 应该返回False表示模块不可用

def run_visualization_integration_tests():
    """运行所有可视化和集成测试"""
    print("开始Python可视化和集成测试...")
    
    # 创建测试套件
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestBlackHoleVisualization))
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestAnimationSystem))
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestExportSystem))
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestConfigurationSystem))
    suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestErrorHandling))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 输出测试结果摘要
    print("\n" + "="*60)
    print("可视化和集成测试结果摘要")
    print("="*60)
    print(f"总测试数: {result.testsRun}")
    print(f"成功测试数: {result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped)}")
    print(f"失败测试数: {len(result.failures)}")
    print(f"错误测试数: {len(result.errors)}")
    print(f"跳过测试数: {len(result.skipped)}")
    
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
    success = run_visualization_integration_tests()
    exit(0 if success else 1)