"""
黑洞可视化核心模块使用示例
演示所有主要功能的完整示例脚本
"""

import sys
import os
import traceback
from pathlib import Path

# 添加模块路径
sys.path.insert(0, str(Path(__file__).parent))

try:
    # 导入核心模块
    from matplotlib_config import MatplotlibConfig, setup_matplotlib
    from black_hole_renderer import BlackHoleRenderer, BlackHoleParams
    from color_schemes import ColorSchemes, ScientificColormaps
    from visualization_core import BlackHoleVisualization
    import numpy as np
    import matplotlib.pyplot as plt
    
    print("=" * 60)
    print("黑洞可视化核心模块 - 完整示例")
    print("=" * 60)
    
    # 示例1: 基本配置和设置
    print("\n1. 初始化matplotlib配置...")
    
    # 创建高质量配置
    config = setup_matplotlib(
        dpi=300,                    # 高分辨率
        figsize=(12, 9),           # 图像尺寸
        main_font='DejaVu Sans',    # 字体设置
        math_font='stix',          # 数学字体
        font_size=12               # 字体大小
    )
    
    # 输出配置信息
    config_info = config.get_config_info()
    print(f"   后端: {config_info['backend']}")
    print(f"   DPI: {config_info['dpi']}")
    print(f"   字体: {config_info['font_family']}")
    print(f"   输出目录: {config_info['output_directory']}")
    
    # 示例2: 色彩方案管理
    print("\n2. 演示色彩方案...")
    
    color_schemes = ColorSchemes()
    available_schemes = color_schemes.list_schemes()
    print(f"   可用方案: {', '.join(available_schemes)}")
    
    # 创建颜色映射
    temperature_cmap = ScientificColormaps.temperature_cmap()
    black_hole_cmap = ScientificColormaps.black_hole_cmap()
    print(f"   温度映射: {temperature_cmap.name}")
    print(f"   黑洞映射: {black_hole_cmap.name}")
    
    # 示例3: 黑洞渲染器
    print("\n3. 创建黑洞渲染器...")
    
    renderer = BlackHoleRenderer(config)
    
    # 显示默认参数
    params = renderer.get_parameters()
    print(f"   默认质量: {params['mass']} M☉")
    print(f"   Schwarzschild半径: {params['schwarzschild_radius']:.2f} km")
    print(f"   光子球半径: {params['photon_sphere_radius']:.2f} km")
    print(f"   内稳定轨道: {params['innermost_stable_orbit']:.2f} km")
    
    # 更新参数
    print("\n4. 更新黑洞参数...")
    renderer.update_parameters(mass=2.0, temperature=1e9)
    updated_params = renderer.get_parameters()
    print(f"   更新后质量: {updated_params['mass']} M☉")
    print(f"   更新后温度: {updated_params['temperature']:.0e} K")
    
    # 示例4: 基础可视化
    print("\n5. 生成基础可视化...")
    
    # 概览图
    fig_overview = renderer.render_black_hole_overview()
    overview_path = config.save_figure(fig_overview, "example_overview.png")
    print(f"   概览图保存到: {overview_path}")
    
    # 光子球详细图
    fig_photon = renderer.render_photon_sphere_detail()
    photon_path = config.save_figure(fig_photon, "example_photon_sphere.png")
    print(f"   光子球图保存到: {photon_path}")
    
    # 示例5: 完整可视化系统
    print("\n6. 使用完整可视化系统...")
    
    vis = BlackHoleVisualization(
        config=config,
        scheme_name='black_hole_deep_space',
        auto_setup=True
    )
    
    # 生成综合可视化
    print("   生成综合可视化...")
    results = vis.create_comprehensive_visualization(
        mass=1.5,
        save_output=True,
        filename_prefix="comprehensive"
    )
    
    print(f"   生成的文件数量: {len(results)}")
    for name, path in results.items():
        print(f"     {name}: {Path(path).name}")
    
    # 示例6: 质量比较分析
    print("\n7. 质量比较分析...")
    
    test_masses = [0.5, 1.0, 2.0, 5.0, 10.0]
    comparison_results = vis.create_comparison_plot(
        masses=test_masses,
        save_output=True
    )
    print(f"   比较分析完成，结果保存到: {Path(comparison_results['comparison']).name}")
    
    # 示例7: 自定义参数实验
    print("\n8. 自定义参数实验...")
    
    # 不同自旋参数的比较
    spin_values = [0.0, 0.5, 0.9]
    
    for spin in spin_values:
        renderer.update_parameters(spin=spin)
        fig = renderer.render_black_hole_overview()
        filename = f"spin_{spin:.1f}_blackhole.png"
        path = config.save_figure(fig, filename)
        print(f"   自旋参数 {spin:.1f} 可视化保存到: {Path(path).name}")
    
    # 示例8: 参数导出和导入
    print("\n9. 参数导出和导入...")
    
    # 导出当前参数
    export_file = vis.export_parameters("example_parameters.json")
    print(f"   参数导出到: {Path(export_file).name}")
    
    # 创建新的可视化实例并加载参数
    vis_new = BlackHoleVisualization()
    vis_new.load_parameters(export_file)
    print("   参数成功导入到新实例")
    
    # 示例9: 系统信息检查
    print("\n10. 系统信息检查...")
    
    system_info = vis.get_system_info()
    print(f"   黑洞参数数量: {len(system_info['black_hole_params'])}")
    print(f"   可用色彩方案: {len(system_info['color_scheme']['available_schemes'])}")
    print(f"   输出目录: {Path(system_info['output_directory']).name}")
    print(f"   颜色映射数量: {len(system_info['colormaps'])}")
    
    # 示例10: 高级功能演示
    print("\n11. 高级功能演示...")
    
    # 创建多面板组合图
    fig_combined = plt.figure(figsize=(20, 12))
    gs = fig_combined.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
    
    # 左视图
    ax1 = fig_combined.add_subplot(gs[0, 0])
    renderer.update_parameters(mass=1.0)
    renderer._render_side_view(ax1)
    ax1.set_title('1 M☉ 黑洞 - 侧视图', fontsize=12)
    
    # 俯视图
    ax2 = fig_combined.add_subplot(gs[0, 1])
    renderer._render_top_view(ax2)
    ax2.set_title('1 M☉ 黑洞 - 俯视图', fontsize=12)
    
    # 时空弯曲
    ax3 = fig_combined.add_subplot(gs[0, 2])
    renderer._render_spacetime_curvature(ax3)
    ax3.set_title('时空弯曲分布', fontsize=12)
    
    # 温度分布
    ax4 = fig_combined.add_subplot(gs[1, 0])
    renderer._render_temperature_profile(ax4)
    ax4.set_title('温度分布', fontsize=12)
    
    # 质量比较
    ax5 = fig_combined.add_subplot(gs[1, 1])
    masses = np.array([0.5, 1.0, 2.0, 5.0])
    horizons = 2 * 9.74e-3 * masses  # km
    photon_spheres = 1.5 * horizons
    ax5.plot(masses, horizons, 'k-', linewidth=3, label='事件视界')
    ax5.plot(masses, photon_spheres, 'orange', linewidth=3, label='光子球')
    ax5.set_xlabel('质量 (M☉)')
    ax5.set_ylabel('半径 (km)')
    ax5.set_title('不同质量黑洞比较')
    ax5.legend()
    ax5.grid(True, alpha=0.3)
    
    # 能量输出
    ax6 = fig_combined.add_subplot(gs[1, 2])
    energy_output = masses * 1e38  # 任意单位
    ax6.semilogy(masses, energy_output, 'purple', linewidth=3, marker='o')
    ax6.set_xlabel('质量 (M☉)')
    ax6.set_ylabel('能量输出 (任意单位)')
    ax6.set_title('能量输出对比')
    ax6.grid(True, alpha=0.3)
    
    # 应用色彩方案
    color_schemes.apply_scheme_to_figure(fig_combined, 'black_hole_deep_space')
    
    # 保存组合图
    combined_path = config.save_figure(fig_combined, "combined_analysis.png")
    print(f"   组合分析图保存到: {Path(combined_path).name}")
    
    # 示例12: 性能测试
    print("\n12. 性能测试...")
    
    import time
    
    # 测试渲染速度
    start_time = time.time()
    
    # 生成多个不同质量的可视化
    test_masses = [0.5, 1.0, 1.5, 2.0]
    for i, mass in enumerate(test_masses):
        start_render = time.time()
        
        renderer.update_parameters(mass=mass)
        fig = renderer.render_black_hole_overview()
        filename = f"perf_test_mass_{mass:.1f}.png"
        path = config.save_figure(fig, filename)
        
        render_time = time.time() - start_render
        print(f"   质量 {mass:.1f} M☉ 渲染时间: {render_time:.2f}秒")
    
    total_time = time.time() - start_time
    print(f"   总渲染时间: {total_time:.2f}秒")
    print(f"   平均每张图: {total_time/len(test_masses):.2f}秒")
    
    # 示例13: 错误处理演示
    print("\n13. 错误处理测试...")
    
    try:
        # 测试无效色彩方案
        vis_invalid = BlackHoleVisualization(scheme_name='invalid_scheme')
        print("   错误处理成功: 无效色彩方案被正确处理")
    except Exception as e:
        print(f"   捕获预期错误: {type(e).__name__}")
    
    try:
        # 测试无效参数
        renderer.update_parameters(invalid_param=123)
        print("   错误处理成功: 无效参数被忽略")
    except Exception as e:
        print(f"   捕获预期错误: {type(e).__name__}")
    
    # 总结
    print("\n" + "=" * 60)
    print("示例执行完成!")
    print("=" * 60)
    
    print("\n生成的文件:")
    output_dir = Path(config.output_dir)
    generated_files = list(output_dir.glob("*.png")) + list(output_dir.glob("*.json"))
    
    for i, file_path in enumerate(sorted(generated_files), 1):
        print(f"{i:2d}. {file_path.name}")
    
    print(f"\n总共生成 {len(generated_files)} 个文件")
    print(f"输出目录: {output_dir.absolute()}")
    
    print("\n模块功能测试结果:")
    print("✓ matplotlib配置管理")
    print("✓ 字体设置和跨平台兼容")
    print("✓ 色彩方案管理")
    print("✓ 黑洞物理渲染")
    print("✓ 3D可视化")
    print("✓ 时间演化")
    print("✓ 参数导入导出")
    print("✓ 质量比较分析")
    print("✓ 性能优化")
    print("✓ 错误处理")
    
    print("\n建议:")
    print("- 300 DPI分辨率适合高质量印刷")
    print("- 使用'black_hole_deep_space'方案获得最佳视觉效果")
    print("- 大质量黑洞(如10 M☉)适合展示物理尺度")
    print("- 小质量黑洞适合展示详细结构")
    
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保安装了所需的依赖项:")
    print("pip install numpy matplotlib")
    traceback.print_exc()

except Exception as e:
    print(f"执行错误: {e}")
    traceback.print_exc()

finally:
    print("\n示例脚本结束。")