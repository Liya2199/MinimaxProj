#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞3D可视化模块快速测试
测试所有核心功能是否正常工作
"""

import sys
import os
import traceback

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """测试模块导入"""
    print("=== 测试模块导入 ===")
    
    try:
        from blackhole_3d_renderer import BlackHole3DRenderer
        print("✓ BlackHole3DRenderer 导入成功")
        
        from light_ray_tracer import LightRayTracer
        print("✓ LightRayTracer 导入成功")
        
        from black_hole_physics import BlackHolePhysics
        print("✓ BlackHolePhysics 导入成功")
        
        from interactive_controller import InteractiveController
        print("✓ InteractiveController 导入成功")
        
        from export_manager import ExportManager
        print("✓ ExportManager 导入成功")
        
        from main import BlackHoleVisualizationSuite
        print("✓ BlackHoleVisualizationSuite 导入成功")
        
        return True
        
    except Exception as e:
        print(f"✗ 模块导入失败: {e}")
        traceback.print_exc()
        return False

def test_basic_functionality():
    """测试基础功能"""
    print("\n=== 测试基础功能 ===")
    
    try:
        # 测试物理计算
        from black_hole_physics import BlackHolePhysics
        physics = BlackHolePhysics()
        
        # 史瓦西半径计算
        mass_kg = 1.0 * physics.M_sun
        r_s = physics.mass_to_schwarzschild_radius(mass_kg)
        print(f"✓ 史瓦西半径计算: {physics.format_scientific_number(r_s)} m")
        
        # 光子球半径
        r_ph = physics.photon_sphere_radius(mass_kg)
        print(f"✓ 光子球半径: {physics.format_scientific_number(r_ph)} m")
        
        # 霍金温度
        t_hawking = physics.hawking_temperature(mass_kg)
        print(f"✓ 霍金温度: {physics.format_scientific_number(t_hawking)} K")
        
        return True
        
    except Exception as e:
        print(f"✗ 基础功能测试失败: {e}")
        traceback.print_exc()
        return False

def test_renderer_creation():
    """测试渲染器创建"""
    print("\n=== 测试渲染器创建 ===")
    
    try:
        from blackhole_3d_renderer import BlackHole3DRenderer
        import matplotlib
        matplotlib.use('Agg')  # 使用非交互式后端
        
        renderer = BlackHole3DRenderer(figsize=(10, 8))
        print("✓ 渲染器创建成功")
        
        # 设置参数
        renderer.current_params.update({
            'mass': 1.0,
            'ray_count': 20,
            'time_steps': 50
        })
        print("✓ 参数设置成功")
        
        # 尝试渲染
        renderer.render_black_hole()
        print("✓ 渲染功能正常")
        
        # 保存测试图像
        import matplotlib.pyplot as plt
        renderer.fig.savefig('test_renderer.png', dpi=150, bbox_inches='tight')
        print("✓ 图像保存成功: test_renderer.png")
        
        plt.close(renderer.fig)
        
        return True
        
    except Exception as e:
        print(f"✗ 渲染器测试失败: {e}")
        traceback.print_exc()
        return False

def test_light_tracing():
    """测试光线追踪"""
    print("\n=== 测试光线追踪 ===")
    
    try:
        from light_ray_tracer import LightRayTracer
        import matplotlib
        matplotlib.use('Agg')
        
        tracer = LightRayTracer(mass=1.0)
        print("✓ 光线追踪器创建成功")
        
        # 测试单条光线
        result = tracer.trace_ray(
            initial_position=[3.0, 0.0, 0.0],
            initial_velocity=[0.0, 0.0, 1.0],
            t_span=(0, 10)
        )
        
        if result['success']:
            print("✓ 单条光线追踪成功")
            print(f"  轨迹长度: {len(result['trajectory'])}")
            print(f"  被捕获: {result['captured']}")
        else:
            print(f"✗ 光线追踪失败: {result.get('error', '未知错误')}")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ 光线追踪测试失败: {e}")
        traceback.print_exc()
        return False

def test_export_functionality():
    """测试导出功能"""
    print("\n=== 测试导出功能 ===")
    
    try:
        from blackhole_3d_renderer import BlackHole3DRenderer
        from export_manager import ExportManager
        import matplotlib
        matplotlib.use('Agg')
        
        # 创建测试渲染器
        renderer = BlackHole3DRenderer(figsize=(8, 6))
        renderer.render_black_hole()
        
        # 创建导出管理器
        exporter = ExportManager(renderer, output_dir="test_exports")
        print("✓ 导出管理器创建成功")
        
        # 测试图像导出
        img_file = exporter.export_image("test_export", format='png', dpi=100)
        print("✓ 图像导出成功")
        
        # 测试数据导出
        data_file = exporter.export_data("test_data", format='json', include_trajectories=False)
        print("✓ 数据导出成功")
        
        # 清理
        import shutil
        if os.path.exists("test_exports"):
            shutil.rmtree("test_exports")
        
        return True
        
    except Exception as e:
        print(f"✗ 导出功能测试失败: {e}")
        traceback.print_exc()
        return False

def test_suite_integration():
    """测试套件集成"""
    print("\n=== 测试套件集成 ===")
    
    try:
        from main import BlackHoleVisualizationSuite
        
        suite = BlackHoleVisualizationSuite()
        print("✓ 可视化套件创建成功")
        
        # 测试物理计算比较
        comparison = suite.create_physics_comparison()
        print("✓ 物理参数比较完成")
        print(f"  比较项目数: {len(comparison)}")
        
        return True
        
    except Exception as e:
        print(f"✗ 套件集成测试失败: {e}")
        traceback.print_exc()
        return False

def run_comprehensive_test():
    """运行综合测试"""
    print("开始黑洞3D可视化模块综合测试")
    print("=" * 50)
    
    tests = [
        ("模块导入", test_imports),
        ("基础功能", test_basic_functionality),
        ("渲染器创建", test_renderer_creation),
        ("光线追踪", test_light_tracing),
        ("导出功能", test_export_functionality),
        ("套件集成", test_suite_integration)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"✗ {test_name} 测试异常: {e}")
            results[test_name] = False
    
    # 测试总结
    print("\n" + "=" * 50)
    print("测试总结:")
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {test_name}: {status}")
    
    print(f"\n测试结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 所有测试通过！黑洞3D可视化模块工作正常。")
        print("\n推荐使用方式:")
        print("1. 运行完整示例: python examples.py")
        print("2. 交互式模式: python main.py --mode interactive")
        print("3. 综合演示: python main.py --mode demo")
    else:
        print("⚠️ 部分测试失败，请检查依赖和环境配置。")
        print("建议运行: pip install -r requirements.txt")
    
    return passed == total

if __name__ == "__main__":
    success = run_comprehensive_test()
    
    # 清理测试文件
    try:
        if os.path.exists('test_renderer.png'):
            os.remove('test_renderer.png')
        if os.path.exists('test_exports'):
            import shutil
            shutil.rmtree('test_exports')
    except:
        pass
    
    sys.exit(0 if success else 1)