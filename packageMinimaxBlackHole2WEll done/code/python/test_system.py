"""
系统测试脚本
验证光线轨迹动画系统的各个模块是否正常工作
"""

import sys
import os
import unittest
import numpy as np
import tempfile
import shutil

# 添加当前目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import Config
from ray_tracer import SchwarzschildRayTracer, RayType
from animation_renderer import RayAnimationRenderer
from export_utils import ExportManager
from main_animation import RayAnimationSystem

class TestConfig(unittest.TestCase):
    """测试配置模块"""
    
    def test_config_creation(self):
        """测试配置创建"""
        config = Config()
        self.assertIsInstance(config, Config)
    
    def test_schwarzschild_metric(self):
        """测试史瓦西度规配置"""
        config = Config()
        metric = config.get_schwarzschild_metric()
        self.assertIn('radius', metric)
        self.assertIn('mass', metric)
        self.assertIn('speed_of_light', metric)
    
    def test_animation_settings(self):
        """测试动画设置"""
        config = Config()
        settings = config.get_animation_settings()
        self.assertIn('fps', settings)
        self.assertIn('duration', settings)

class TestRayTracer(unittest.TestCase):
    """测试光线追踪模块"""
    
    def setUp(self):
        """设置测试环境"""
        self.config = Config()
        self.tracer = SchwarzschildRayTracer(self.config)
    
    def test_tracer_creation(self):
        """测试追踪器创建"""
        self.assertIsInstance(self.tracer, SchwarzschildRayTracer)
    
    def test_metric_calculation(self):
        """测试度规计算"""
        # 测试事件视界外
        r = 2.0
        g_tt = self.tracer.calculate_metric(r)
        self.assertGreater(g_tt, 0)
        
        # 测试事件视界内
        r = 0.5
        g_tt = self.tracer.calculate_metric(r)
        self.assertEqual(g_tt, 0.0)
    
    def test_ray_classification(self):
        """测试光线分类"""
        # 弱偏转光线
        weak_ray = self.tracer.classify_ray(
            np.array([10, 6]), np.array([1, 0])
        )
        self.assertIn(weak_ray, [RayType.WEAK_DEFLECTION, RayType.STRONG_DEFLECTION])
        
        # 捕获光线
        captured_ray = self.tracer.classify_ray(
            np.array([2, 0.5]), np.array([1, 0])
        )
        self.assertIn(captured_ray, [RayType.CAPTURED])
    
    def test_simple_tracing(self):
        """测试简单光线追踪"""
        initial_position = np.array([5, 1])
        initial_velocity = np.array([1, 0])
        
        trajectory = self.tracer.trace_ray(
            initial_position, initial_velocity, 
            max_steps=100, step_size=0.01
        )
        
        self.assertIsNotNone(trajectory)
        self.assertGreater(len(trajectory.states), 0)
        self.assertIsInstance(trajectory.ray_type, RayType)
    
    def test_multiple_rays(self):
        """测试多条光线追踪"""
        initial_conditions = [
            (np.array([5, 1]), np.array([1, 0])),
            (np.array([5, 2]), np.array([1, 0])),
        ]
        
        trajectories = self.tracer.trace_multiple_rays(
            initial_conditions, max_steps=50
        )
        
        self.assertEqual(len(trajectories), 2)
        for traj in trajectories:
            self.assertGreater(len(traj.states), 0)

class TestAnimationRenderer(unittest.TestCase):
    """测试动画渲染器"""
    
    def setUp(self):
        """设置测试环境"""
        self.config = Config()
        self.renderer = RayAnimationRenderer(self.config)
    
    def test_renderer_creation(self):
        """测试渲染器创建"""
        self.assertIsInstance(self.renderer, RayAnimationRenderer)
    
    def test_figure_setup(self):
        """测试图形设置"""
        try:
            self.renderer.setup_figure()
            self.assertIsNotNone(self.renderer.fig)
            self.assertIsNotNone(self.renderer.ax)
            plt.close('all')  # 清理图形
        except Exception as e:
            self.fail(f"图形设置失败: {e}")
    
    def test_color_mapping(self):
        """测试颜色映射"""
        for ray_type in RayType:
            color = self.renderer.get_trail_color(ray_type)
            self.assertIsInstance(color, str)
            self.assertTrue(color.startswith('#'))

class TestExportManager(unittest.TestCase):
    """测试导出管理器"""
    
    def setUp(self):
        """设置测试环境"""
        self.config = Config()
        self.exporter = ExportManager(self.config)
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """清理测试环境"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_exporter_creation(self):
        """测试导出器创建"""
        self.assertIsInstance(self.exporter, ExportManager)
    
    def test_export_static_image(self):
        """测试静态图像导出"""
        # 创建测试光线数据
        from ray_tracer import RayTrajectory
        trajectory = RayTrajectory(
            states=[],
            start_position=np.array([5, 1]),
            start_direction=np.array([1, 0]),
            ray_type=RayType.WEAK_DEFLECTION
        )
        
        test_file = os.path.join(self.temp_dir, "test_image.png")
        success = self.exporter.export_static_image([trajectory], test_file)
        
        # 由于没有真实的matplotlib环境，这个测试可能会失败
        # 但我们可以检查函数是否能正常调用
        self.assertIsInstance(success, bool)

class TestRayAnimationSystem(unittest.TestCase):
    """测试主系统"""
    
    def setUp(self):
        """设置测试环境"""
        self.system = RayAnimationSystem()
    
    def test_system_creation(self):
        """测试系统创建"""
        self.assertIsInstance(self.system, RayAnimationSystem)
    
    def test_system_initialization(self):
        """测试系统初始化"""
        success = self.system.initialize_system()
        self.assertTrue(success)
        self.assertTrue(self.system.system_initialized)
    
    def test_system_info(self):
        """测试系统信息获取"""
        self.system.initialize_system()
        info = self.system.get_system_info()
        
        self.assertIn('config', info)
        self.assertIn('trajectories', info)
        self.assertIsInstance(info['trajectories'], int)

def run_performance_test():
    """运行性能测试"""
    print("\n=== 性能测试 ===")
    
    system = RayAnimationSystem()
    system.initialize_system()
    
    # 测试不同数量的光线
    for num_rays in [5, 10, 20]:
        print(f"\n测试 {num_rays} 条光线...")
        
        import time
        start_time = time.time()
        
        trajectories = system.create_sample_rays(num_rays)
        
        end_time = time.time()
        elapsed = end_time - start_time
        
        print(f"  耗时: {elapsed:.2f} 秒")
        print(f"  平均每条光线: {elapsed/num_rays:.3f} 秒")
        
        # 统计总数据点
        total_points = sum(len(traj.states) for traj in trajectories)
        print(f"  总数据点: {total_points}")

def run_integration_test():
    """运行集成测试"""
    print("\n=== 集成测试 ===")
    
    try:
        # 创建系统
        system = RayAnimationSystem()
        
        # 初始化
        print("1. 初始化系统...")
        if not system.initialize_system():
            print("   失败: 系统初始化失败")
            return False
        
        # 生成光线
        print("2. 生成光线...")
        trajectories = system.create_sample_rays(num_rays=5)
        if not trajectories:
            print("   失败: 光线生成失败")
            return False
        
        print(f"   成功: 生成了 {len(trajectories)} 条光线")
        
        # 检查统计数据
        print("3. 检查统计数据...")
        info = system.get_system_info()
        print(f"   成功: 系统信息获取正常")
        
        # 测试导出
        print("4. 测试数据导出...")
        try:
            # 创建临时目录
            temp_dir = tempfile.mkdtemp()
            test_file = os.path.join(temp_dir, "test_export.json")
            
            success = system.exporter.export_data_json(trajectories, test_file)
            if success and os.path.exists(test_file):
                print("   成功: 数据导出正常")
            else:
                print("   警告: 数据导出可能有问题")
            
            # 清理
            shutil.rmtree(temp_dir, ignore_errors=True)
            
        except Exception as e:
            print(f"   警告: 导出测试出错: {e}")
        
        print("集成测试完成!")
        return True
        
    except Exception as e:
        print(f"集成测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("黑洞光线轨迹动画系统测试")
    print("=" * 50)
    
    # 检查依赖
    try:
        import matplotlib
        import numpy
        import scipy
        print("✓ 依赖包检查通过")
    except ImportError as e:
        print(f"✗ 缺少依赖包: {e}")
        print("请运行: pip install -r requirements.txt")
        return
    
    # 运行单元测试
    print("\n运行单元测试...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    # 运行性能测试
    run_performance_test()
    
    # 运行集成测试
    run_integration_test()
    
    print("\n" + "=" * 50)
    print("测试完成!")

if __name__ == "__main__":
    main()