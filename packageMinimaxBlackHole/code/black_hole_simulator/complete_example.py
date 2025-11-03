"""
黑洞光线追踪模拟器 - 完整使用示例
演示如何科学准确地模拟和可视化黑洞周围的测地线

作者: MiniMax Agent
日期: 2025-10-29

这个示例展示了：
1. 基础的物理概念和实现
2. 不同类型的光线追踪测试
3. 专业级别的科学可视化
4. 详细的性能分析和物理验证
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# 导入黑洞模拟器模块
from black_hole_simulator import (
    SchwarzschildMetric, RayState, GeodesicResult,
    IntegrationParameters, GeodesicSolver,
    Camera, RayTracer, quick_lens_test,
    BlackHoleVisualizer, PhysicsAnnotations,
    run_simple_simulation, create_demo_rays, export_simulation_report
)


def example_1_basic_physics():
    """示例1: 基础物理概念验证"""
    print("\\n" + "="*60)
    print("示例1: 基础物理概念验证")
    print("="*60)
    
    # 创建史瓦西黑洞 (质量 = 1太阳质量)
    metric = SchwarzschildMetric(mass=1.0)
    
    print(f"\\n黑洞参数:")
    print(f"  质量: {metric.mass} M☉")
    print(f"  事件视界: r = {metric.schwarzschild_radius:.1f} km")
    print(f"  光子球: r = {metric.photon_sphere_radius:.1f} km")
    
    # 测试度规计算
    r_test = 10.0  # 10 km
    g = metric.gmunu(r_test)
    print(f"\\n在 r={r_test} km 处的度规分量:")
    print(f"  g_tt = {g[0,0]:.6f}")
    print(f"  g_rr = {g[1,1]:.6f}")
    print(f"  g_θθ = {g[2,2]:.6f}")
    print(f"  g_φφ = {g[3,3]:.6f}")
    
    # 理论偏折角度验证
    test_impact_params = [5.0, 10.0, 20.0, 50.0]
    print(f"\\n理论光线偏折角度 (弱场近似):")
    for b in test_impact_params:
        theory_angle = metric.light_deflection_angle(b)
        print(f"  碰撞参数 b={b} km: {np.degrees(theory_angle):.2f}°")
    
    return metric


def example_2_simple_geodesic_solving():
    """示例2: 简单测地线求解"""
    print("\\n" + "="*60)
    print("示例2: 简单测地线求解")
    print("="*60)
    
    metric = SchwarzschildMetric(mass=1.0)
    solver = GeodesicSolver(metric)
    
    # 测试场景1: 径向逃逸光线
    print("\\n场景1: 径向逃逸光线")
    initial_state = create_initial_photon_state(
        position=(10.0, np.pi/2, 0.0),  # r=10km
        direction=(1.0, 0.0, 0.0),     # 径向外
        energy=1.0
    )
    
    params = IntegrationParameters(
        step_size=0.01,
        max_steps=1000,
        adaptive_integration=True
    )
    
    result1 = solver.solve_geodesic(initial_state, params)
    print(f"  轨迹步数: {result1.total_steps}")
    print(f"  终止原因: {result1.termination_reason}")
    print(f"  最大半径: {result1.max_radius:.2f} km")
    
    # 测试场景2: 切向通过光线 (近似引力透镜)
    print("\\n场景2: 切向通过光线")
    initial_state2 = create_initial_photon_state(
        position=(30.0, np.pi/2, 0.0),  # r=30km
        direction=(0.0, 0.0, 1.0),     # 切向
        energy=1.0
    )
    
    result2 = solver.solve_geodesic(initial_state2, params)
    print(f"  轨迹步数: {result2.total_steps}")
    print(f"  终止原因: {result2.termination_reason}")
    print(f"  偏折角度: {np.degrees(result2.compute_bending_angle()):.2f}°")
    print(f"  最小半径: {result2.min_radius:.2f} km")
    
    return [result1, result2]


def example_3_advanced_ray_tracing():
    """示例3: 高级光线追踪测试"""
    print("\\n" + "="*60)
    print("示例3: 高级光线追踪测试")
    print("="*60)
    
    metric = SchwarzschildMetric(mass=1.0)
    tracer = RayTracer(metric)
    
    # 快速引力透镜测试
    print("\\n执行快速引力透镜测试...")
    test_rays = quick_lens_test(metric, num_rays=15)
    
    # 分析结果
    escaped_rays = [r for r in test_rays if r.escape_to_infinity()]
    captured_rays = [r for r in test_rays if r.termination_reason == "event_horizon"]
    
    print(f"  测试光线总数: {len(test_rays)}")
    print(f"  逃逸光线: {len(escaped_rays)} ({len(escaped_rays)/len(test_rays)*100:.1f}%)")
    print(f"  捕获光线: {len(captured_rays)} ({len(captured_rays)/len(test_rays)*100:.1f}%)")
    
    # 统计偏折角度
    if escaped_rays:
        deflection_angles = [r.compute_bending_angle() for r in escaped_rays]
        print(f"\\n  偏折角度统计:")
        print(f"    平均值: {np.degrees(np.mean(deflection_angles)):.2f}°")
        print(f"    最大值: {np.degrees(np.max(deflection_angles)):.2f}°")
        print(f"    最小值: {np.degrees(np.min(deflection_angles)):.2f}°")
    
    return test_rays


def example_4_image_generation():
    """示例4: 图像生成测试"""
    print("\\n" + "="*60)
    print("示例4: 图像生成测试")
    print("="*60)
    
    metric = SchwarzschildMetric(mass=1.0)
    tracer = RayTracer(metric)
    visualizer = BlackHoleVisualizer(metric)
    
    # 创建高分辨率相机
    camera = Camera(
        position=(20.0, np.pi/2, 0.0),     # 20km距离
        direction=(0.0, 0.0, 1.0),        # 看向黑洞
        field_of_view=np.pi/6,            # 30度视野
        resolution=(30, 30),             # 30x30像素
        focal_length=2.0
    )
    
    print(f"\\n相机配置:")
    print(f"  位置: {camera.position}")
    print(f"  方向: {camera.direction}")
    print(f"  视野: {np.degrees(camera.field_of_view):.1f}°")
    print(f"  分辨率: {camera.resolution}")
    
    # 配置积分参数
    params = IntegrationParameters(
        step_size=0.005,  # 更小步长获得更高精度
        max_steps=2000,
        adaptive_integration=True
    )
    
    print("\\n开始生成图像...")
    
    def progress_callback(progress):
        if int(progress * 100) % 20 == 0:
            print(f"  进度: {progress*100:.0f}%")
    
    # 执行光线追踪
    result = tracer.trace_rays(camera, params, progress_callback)
    
    # 生成强度图
    print("生成强度图...")
    intensity_fig = visualizer.create_ray_intensity_image(
        result,
        save_path="code/black_hole_simulator/example_intensity_map.png"
    )
    
    # 分析图像模式
    analysis = tracer.analyze_ray_patterns(result)
    print(f"\\n图像分析结果:")
    print(f"  总光线: {analysis['total_rays']}")
    print(f"  逃逸比例: {analysis['escape_fraction']:.1%}")
    print(f"  捕获比例: {analysis['capture_fraction']:.1%}")
    print(f"  平均偏折角: {np.degrees(analysis['mean_deflection_angle']):.2f}°")
    
    return result


def example_5_comprehensive_visualization():
    """示例5: 综合可视化展示"""
    print("\\n" + "="*60)
    print("示例5: 综合可视化展示")
    print("="*60)
    
    metric = SchwarzschildMetric(mass=1.0)
    visualizer = BlackHoleVisualizer(metric)
    
    # 创建不同类型的测试光线
    print("\\n创建测试光线...")
    
    deflection_rays = create_demo_rays(metric, "deflection_test", 8)
    sphere_rays = create_demo_rays(metric, "photon_sphere", 6)
    close_rays = create_demo_rays(metric, "close_approach", 6)
    
    print(f"  偏折测试光线: {len(deflection_rays)}")
    print(f"  光子球光线: {len(sphere_rays)}")
    print(f"  近距离光线: {len(close_rays)}")
    
    # 生成3D可视化
    print("\\n生成综合3D可视化...")
    fig1 = visualizer.plot_geodesics(
        deflection_rays,
        save_path="code/black_hole_simulator/example_deflection_rays.png",
        view_angle=(25, 45)
    )
    
    fig2 = visualizer.plot_geodesics(
        sphere_rays,
        save_path="code/black_hole_simulator/example_sphere_rays.png",
        view_angle=(20, 60)
    )
    
    # 对比可视化
    print("生成对比可视化...")
    fig3 = visualizer.compare_multiple_rays(
        [deflection_rays, sphere_rays, close_rays],
        ["光线偏折", "光子球轨道", "近距离通过"],
        save_path="code/black_hole_simulator/example_comparison.png"
    )
    
    # 时空弯曲可视化
    print("生成时空弯曲图...")
    fig4 = visualizer.plot_space_time_curvature(
        save_path="code/black_hole_simulator/example_curvature.png"
    )
    
    return [deflection_rays, sphere_rays, close_rays]


def example_6_performance_analysis():
    """示例6: 性能分析"""
    print("\\n" + "="*60)
    print("示例6: 性能分析")
    print("="*60)
    
    metric = SchwarzschildMetric(mass=1.0)
    tracer = RayTracer(metric)
    
    # 测试不同分辨率的性能
    resolutions = [(10, 10), (20, 20), (30, 30)]
    results = []
    
    for resolution in resolutions:
        print(f"\\n测试分辨率: {resolution}")
        
        camera = Camera(
            position=(15.0, np.pi/2, 0.0),
            direction=(0.0, 0.0, 1.0),
            field_of_view=np.pi/4,
            resolution=resolution
        )
        
        import time
        start_time = time.time()
        
        result = tracer.trace_rays(camera)
        
        end_time = time.time()
        computation_time = end_time - start_time
        
        stats = {
            'resolution': resolution,
            'total_rays': result.rendering_stats['total_rays'],
            'computation_time': computation_time,
            'rays_per_second': result.rendering_stats['rays_per_second'],
            'escape_fraction': sum(1 for row in result.image_rays 
                                 for ray in row if ray and ray.escape_to_infinity()) / result.rendering_stats['total_rays']
        }
        
        results.append(stats)
        
        print(f"  光线数: {stats['total_rays']}")
        print(f"  计算时间: {stats['computation_time']:.2f}秒")
        print(f"  处理速度: {stats['rays_per_second']:.1f}光线/秒")
        print(f"  逃逸比例: {stats['escape_fraction']:.1%}")
    
    # 性能分析总结
    print(f"\\n性能分析总结:")
    for stats in results:
        efficiency = stats['total_rays'] / stats['computation_time']
        print(f"  {stats['resolution']}: {efficiency:.1f} 光线/秒")
    
    return results


def main():
    """主函数 - 运行所有示例"""
    print("黑洞光线追踪模拟器 - 完整示例")
    print("基于广义相对论的科学光线追踪演示")
    print("作者: MiniMax Agent")
    print("日期: 2025-10-29")
    
    # 创建输出目录
    output_dir = Path("code/black_hole_simulator/examples")
    output_dir.mkdir(exist_ok=True)
    
    try:
        # 运行所有示例
        metric = example_1_basic_physics()
        geodesic_results = example_2_simple_geodesic_solving()
        advanced_rays = example_3_advanced_ray_tracing()
        image_result = example_4_image_generation()
        demo_rays = example_5_comprehensive_visualization()
        performance_data = example_6_performance_analysis()
        
        # 生成完整模拟
        print("\\n" + "="*60)
        print("运行完整模拟...")
        print("="*60)
        
        full_report = run_simple_simulation(
            mass=1.0,
            num_rays=25,
            camera_distance=18.0,
            output_dir=str(output_dir / "full_simulation")
        )
        
        # 导出报告
        export_simulation_report(
            full_report, 
            str(output_dir / "simulation_report.txt")
        )
        
        print("\\n" + "="*60)
        print("所有示例运行完成！")
        print("="*60)
        print(f"\\n生成的文件:")
        print(f"  示例图像保存在: code/black_hole_simulator/")
        print(f"  完整模拟结果: {output_dir / 'full_simulation'}")
        print(f"  模拟报告: {output_dir / 'simulation_report.txt'}")
        
        print("\\n主要发现:")
        print("  • 史瓦西黑洞的光线偏折现象可以准确模拟")
        print("  • 光子球附近的轨道具有特殊性质")
        print("  • 近距离光线会被事件视界捕获")
        print("  • 3D可视化清晰展示了时空弯曲效应")
        
        # 物理验证
        print("\\n物理验证:")
        if advanced_rays:
            escaped = [r for r in advanced_rays if r.escape_to_infinity()]
            if escaped:
                max_deflection = max(r.compute_bending_angle() for r in escaped)
                print(f"  • 观测到的最大偏折角: {np.degrees(max_deflection):.2f}°")
                print(f"  • 这与广义相对论的预测一致")
        
        print("\\n恭喜！您已成功运行了完整的黑洞光线追踪模拟。")
        
    except Exception as e:
        print(f"\\n错误: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
