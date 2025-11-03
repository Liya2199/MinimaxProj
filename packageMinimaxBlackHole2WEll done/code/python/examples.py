#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞3D可视化示例
演示如何使用不同的功能模块
"""

import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def example_1_basic_rendering():
    """示例1: 基础渲染"""
    print("=== 示例1: 基础渲染 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    
    # 创建渲染器
    renderer = BlackHole3DRenderer(figsize=(12, 8))
    
    # 设置参数
    renderer.current_params.update({
        'mass': 1.0,
        'ray_count': 30,
        'time_steps': 80
    })
    
    # 渲染可视化
    renderer.render_black_hole()
    
    # 保存图像
    renderer.fig.savefig('example1_basic_rendering.png', dpi=300, bbox_inches='tight')
    print("基础渲染图像已保存: example1_basic_rendering.png")
    
    return renderer


def example_2_light_ray_tracing():
    """示例2: 光线追踪分析"""
    print("=== 示例2: 光线追踪分析 ===")
    
    from light_ray_tracer import LightRayTracer
    
    # 创建光线追踪器
    tracer = LightRayTracer(mass=1.0)
    
    # 追踪单条光线
    result = tracer.trace_ray(
        initial_position=[3.0, 0.0, 0.0],
        initial_velocity=[0.0, 0.0, 1.0],
        t_span=(0, 20)
    )
    
    if result['success']:
        print(f"光线轨迹计算成功:")
        print(f"  轨迹长度: {len(result['trajectory'])}")
        print(f"  被捕获: {result['captured']}")
        print(f"  偏折角: {result['deflection_angle']:.2f}°")
    
    # 追踪多条光线
    rays_data = tracer.trace_multiple_rays(num_rays=25, ray_radius=4.0)
    
    # 分析结果
    tracer.analyze_lensing_effects(rays_data)
    
    # 可视化
    fig, ax = tracer.visualize_rays(rays_data, save_path='example2_light_rays.png')
    print("光线追踪图像已保存: example2_light_rays.png")
    
    return tracer, rays_data


def example_3_physics_calculations():
    """示例3: 物理计算"""
    print("=== 示例3: 物理计算 ===")
    
    from black_hole_physics import BlackHolePhysics
    
    # 创建物理计算器
    physics = BlackHolePhysics()
    
    # 太阳质量黑洞的计算
    sun_mass = 1.0
    print(f"太阳质量黑洞 (M☉ = {sun_mass}):")
    print(f"  史瓦西半径: {physics.mass_to_schwarzschild_radius(sun_mass * physics.M_sun):.2e} m")
    print(f"  光子球: {physics.photon_sphere_radius(sun_mass * physics.M_sun):.2e} m")
    print(f"  ISCO: {physics.innermost_stable_circular_orbit(sun_mass * physics.M_sun):.2e} m")
    
    # 人马座A*的计算
    sag_mass = 4.3e6  # 太阳质量
    print(f"\n人马座A* (M☉ = {sag_mass:.1e}):")
    print(f"  史瓦西半径: {physics.mass_to_schwarzschild_radius(sag_mass * physics.M_sun):.2e} m")
    print(f"  史瓦西半径: {physics.mass_to_schwarzschild_radius(sag_mass * physics.M_sun)/1000:.2f} km")
    print(f"  霍金温度: {physics.hawking_temperature(sag_mass * physics.M_sun):.2e} K")
    
    # M87的计算
    m87_mass = 6.5e9
    print(f"\nM87* (M☉ = {m87_mass:.1e}):")
    print(f"  史瓦西半径: {physics.mass_to_schwarzschild_radius(m87_mass * physics.M_sun):.2e} m")
    print(f"  史瓦西半径: {physics.mass_to_schwarzschild_radius(m87_mass * physics.M_sun)/1000:.2f} km")
    
    return physics


def example_4_interactive_visualization():
    """示例4: 交互式可视化（简化版）"""
    print("=== 示例4: 交互式可视化 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    
    # 创建渲染器
    renderer = BlackHole3DRenderer(figsize=(14, 10))
    
    # 设置预设参数
    renderer.current_params.update({
        'mass': 2.0,
        'ray_count': 60,
        'time_steps': 120,
        'elevation': 30,
        'rotation': 45
    })
    
    # 渲染可视化
    renderer.render_black_hole()
    
    # 展示不同视角
    angles = [(20, 45), (30, 90), (45, 135), (60, 180)]
    for i, (elev, azim) in enumerate(angles):
        renderer.set_view_angle(elev, azim)
        filename = f'example4_view_{i+1}_elev{elev}_azim{azim}.png'
        renderer.fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"视角 {i+1} 保存: {filename}")
    
    return renderer


def example_5_export_functions():
    """示例5: 导出功能"""
    print("=== 示例5: 导出功能 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    from export_manager import ExportManager
    
    # 创建渲染器
    renderer = BlackHole3DRenderer(figsize=(12, 10))
    renderer.current_params.update({
        'mass': 1.5,
        'ray_count': 40,
        'time_steps': 100
    })
    renderer.render_black_hole()
    
    # 创建导出管理器
    exporter = ExportManager(renderer, output_dir="example_exports")
    
    # 导出不同格式
    exported_files = []
    
    # 导出PNG
    png_file = exporter.export_image("example5_image", format='png', dpi=200)
    exported_files.append(png_file)
    
    # 导出SVG矢量图
    svg_file = exporter.export_image("example5_vector", format='svg')
    exported_files.append(svg_file)
    
    # 导出数据
    json_file = exporter.export_data("example5_data", format='json', include_trajectories=True)
    exported_files.append(json_file)
    
    csv_file = exporter.export_data("example5_params", format='csv')
    exported_files.append(csv_file)
    
    # 导出报告
    report_file = exporter.export_comprehensive_report("example5_report")
    exported_files.append(report_file)
    
    # 批量导出
    batch_files = exporter.batch_export(formats=['png', 'json'], include_animations=False)
    exported_files.extend(batch_files)
    
    print(f"共导出 {len(exported_files)} 个文件:")
    for file in exported_files:
        print(f"  - {file}")
    
    return exporter


def example_6_preset_black_holes():
    """示例6: 预定义黑洞类型"""
    print("=== 示例6: 预定义黑洞类型 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    from black_hole_physics import BlackHolePhysics
    
    physics = BlackHolePhysics()
    
    # 预定义的黑洞类型
    black_holes = {
        'sagittarius_a': 4.3e6,
        'm87': 6.5e9,
        'cygnus_x1': 21.2,
        'stellar': 10.0,
        'intermediate': 1e4,
        'supermassive': 1e9
    }
    
    exported_files = []
    
    for name, mass_msun in black_holes.items():
        print(f"\n渲染 {name} (质量: {mass_msun:.1e} M☉)...")
        
        # 创建渲染器
        renderer = BlackHole3DRenderer(figsize=(12, 9))
        
        # 设置参数
        if mass_msun < 100:  # 小黑洞更多光线
            ray_count = 80
            time_steps = 150
        elif mass_msun > 1e6:  # 大黑洞较少光线
            ray_count = 30
            time_steps = 80
        else:  # 中等黑洞
            ray_count = 50
            time_steps = 100
            
        renderer.current_params.update({
            'mass': mass_msun,
            'ray_count': ray_count,
            'time_steps': time_steps
        })
        
        # 渲染
        renderer.render_black_hole()
        
        # 保存图像
        filename = f"example6_{name}_blackhole.png"
        renderer.fig.savefig(filename, dpi=300, bbox_inches='tight')
        exported_files.append(filename)
        
        print(f"  保存: {filename}")
    
    print(f"\n共生成 {len(exported_files)} 个黑洞可视化图像")
    return exported_files


def example_7_stereo_view():
    """示例7: 立体视图"""
    print("=== 示例7: 立体视图 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    
    # 创建渲染器
    renderer = BlackHole3DRenderer(figsize=(15, 6))
    renderer.current_params.update({
        'mass': 1.0,
        'ray_count': 50
    })
    renderer.render_black_hole()
    
    # 创建立体视图
    stereo_fig = renderer.create_stereo_view()
    
    # 保存立体视图
    stereo_fig.savefig('example7_stereo_view.png', dpi=300, bbox_inches='tight')
    print("立体视图已保存: example7_stereo_view.png")
    
    return stereo_fig


def example_8_comprehensive_analysis():
    """示例8: 综合分析"""
    print("=== 示例8: 综合分析 ===")
    
    from blackhole_3d_renderer import BlackHole3DRenderer
    from light_ray_tracer import LightRayTracer
    from black_hole_physics import BlackHolePhysics
    from export_manager import ExportManager
    
    # 创建所有组件
    physics = BlackHolePhysics()
    renderer = BlackHole3DRenderer(figsize=(12, 9))
    tracer = LightRayTracer(mass=1.0)
    
    mass = 2.0
    renderer.current_params['mass'] = mass
    
    # 1. 物理计算
    print(f"\n1. 物理参数 (M = {mass} M☉):")
    r_s = 2 * mass
    r_ph = 1.5 * mass
    print(f"   史瓦西半径: {r_s} Rs")
    print(f"   光子球: {r_ph} Rs")
    
    # 2. 3D可视化
    print(f"\n2. 生成3D可视化...")
    renderer.render_black_hole()
    
    # 3. 光线追踪
    print(f"\n3. 进行光线追踪分析...")
    rays_data = tracer.trace_multiple_rays(num_rays=30, ray_radius=4.0)
    tracer.analyze_lensing_effects(rays_data)
    
    # 4. 导出结果
    print(f"\n4. 导出综合结果...")
    exporter = ExportManager(renderer, output_dir="example8_analysis")
    
    # 保存各种格式
    img_file = exporter.export_image("comprehensive_analysis", format='png')
    data_file = exporter.export_data("comprehensive_data", format='json')
    report_file = exporter.export_comprehensive_report("comprehensive_report")
    
    # 创建演示幻灯片
    slides = exporter.create_presentation_slides(num_slides=8)
    
    print(f"\n综合分析完成！生成文件:")
    print(f"  - 主图像: {img_file}")
    print(f"  - 数据文件: {data_file}")
    print(f"  - 综合报告: {report_file}")
    print(f"  - 幻灯片: {len(slides)} 个文件")
    
    return {
        'physics': physics,
        'renderer': renderer,
        'tracer': tracer,
        'exporter': exporter,
        'rays_data': rays_data,
        'files': [img_file, data_file, report_file] + slides
    }


def run_all_examples():
    """运行所有示例"""
    print("开始运行所有示例...")
    print("=" * 60)
    
    results = {}
    
    try:
        # 示例1: 基础渲染
        results['example1'] = example_1_basic_rendering()
        
        # 示例2: 光线追踪
        results['example2'] = example_2_light_ray_tracing()
        
        # 示例3: 物理计算
        results['example3'] = example_3_physics_calculations()
        
        # 示例4: 交互式可视化
        results['example4'] = example_4_interactive_visualization()
        
        # 示例5: 导出功能
        results['example5'] = example_5_export_functions()
        
        # 示例6: 预定义黑洞
        results['example6'] = example_6_preset_black_holes()
        
        # 示例7: 立体视图
        results['example7'] = example_7_stereo_view()
        
        # 示例8: 综合分析
        results['example8'] = example_8_comprehensive_analysis()
        
        print("\n" + "=" * 60)
        print("所有示例运行完成！")
        print("请检查生成的图像文件和数据文件。")
        
    except Exception as e:
        print(f"\n运行示例时出错: {str(e)}")
        import traceback
        traceback.print_exc()
    
    return results


if __name__ == "__main__":
    # 运行所有示例
    all_results = run_all_examples()
    
    print(f"\n示例运行总结:")
    print(f"成功运行的示例: {len(all_results)}")
    
    # 如果在Jupyter环境中，显示一些结果
    try:
        get_ipython()
        print("\n在Jupyter环境中运行，可以查看生成的结果。")
    except NameError:
        print("\n可以在代码中访问 all_results 字典查看详细结果。")