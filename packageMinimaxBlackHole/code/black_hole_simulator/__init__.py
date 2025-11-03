"""
黑洞光线追踪模拟器 - 主模块
整合物理计算、数值积分、光线追踪和可视化功能

作者: MiniMax Agent
日期: 2025-10-29

这是一个完整的黑洞光线追踪模拟系统，基于广义相对论理论，
实现了科学准确的史瓦西黑洞周围光线路径计算和3D可视化。
"""

from typing import Dict, List, Optional, Tuple, Union
import numpy as np
# 核心模块导入
try:
    from .physics import (
        SchwarzschildMetric, RayState, GeodesicResult,
        create_initial_photon_state, compute_conserved_quantities
    )

    from .integrator import (
        IntegrationParameters, RK4Integrator, GeodesicSolver
    )

    from .raytracer import (
        Camera, RayTracingResult, RayTracer, quick_lens_test
    )

    from .visualization import (
        BlackHoleVisualizer, PhysicsAnnotations, setup_matplotlib_for_plotting
    )
except ImportError:
    from physics import (
        SchwarzschildMetric, RayState, GeodesicResult,
        create_initial_photon_state, compute_conserved_quantities
    )

    from integrator import (
        IntegrationParameters, RK4Integrator, GeodesicSolver
    )

    from raytracer import (
        Camera, RayTracingResult, RayTracer, quick_lens_test
    )

    from visualization import (
        BlackHoleVisualizer, PhysicsAnnotations, setup_matplotlib_for_plotting
    )

# 版本信息
__version__ = "1.0.0"
__author__ = "MiniMax Agent"
__description__ = "科学准确的史瓦西黑洞光线追踪模拟器"

# 导出的主要类和函数
__all__ = [
    # 物理计算
    'SchwarzschildMetric',
    'RayState',
    'GeodesicResult',
    'create_initial_photon_state',
    'compute_conserved_quantities',

    # 数值积分
    'IntegrationParameters',
    'RK4Integrator',
    'GeodesicSolver',

    # 光线追踪
    'Camera',
    'RayTracingResult',
    'RayTracer',
    'quick_lens_test',

    # 可视化
    'BlackHoleVisualizer',
    'PhysicsAnnotations',
    'setup_matplotlib_for_plotting',

    # 便利函数
    'run_simple_simulation',
    'create_demo_rays',
    'export_simulation_report'
]


def run_simple_simulation(mass: float = 1.0,
                         num_rays: int = 20,
                         camera_distance: float = 15.0,
                         output_dir: str = "black_hole_output") -> Dict:
    """
    运行简单的黑洞光线追踪模拟

    这是一个便利函数，可以快速设置和运行完整的模拟

    Args:
        mass: 黑洞质量 (几何化单位)
        num_rays: 光线数量
        camera_distance: 相机距离黑洞的距离
        output_dir: 输出目录

    Returns:
        包含模拟结果的字典
    """
    import os
    import numpy as np
    from pathlib import Path

    # 创建输出目录
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    print("=== 黑洞光线追踪简单模拟 ===")
    print(f"黑洞质量: {mass} M☉")
    print(f"光线数量: {num_rays}")
    print(f"相机距离: {camera_distance} M")

    # 初始化系统
    metric = SchwarzschildMetric(mass=mass)
    tracer = RayTracer(metric)
    visualizer = BlackHoleVisualizer(metric)

    # 配置积分参数
    params = IntegrationParameters(
        step_size=0.01,
        max_steps=3000,
        adaptive_integration=True,
        energy_conservation_check=True
    )

    # 创建相机
    camera = Camera(
        position=(camera_distance, np.pi/2, 0.0),
        direction=(0.0, 0.0, 1.0),
        field_of_view=np.pi/4,  # 45度视野
        resolution=(50, 50),
        focal_length=3.0
    )

    # 执行光线追踪
    print("\\n开始光线追踪...")
    result = tracer.trace_rays(camera, params)

    # 分析结果
    analysis = tracer.analyze_ray_patterns(result)

    # 生成可视化
    print("生成3D可视化...")
    fig1 = visualizer.plot_geodesics(
        [r for row in result.image_rays for r in row if r is not None][:num_rays],
        save_path=str(output_path / "ray_trajectories.png"),
        view_angle=(30, 45)
    )

    print("生成强度图...")
    fig2 = visualizer.create_ray_intensity_image(
        result,
        save_path=str(output_path / "intensity_map.png")
    )

    print("生成时空弯曲图...")
    fig3 = visualizer.plot_space_time_curvature(
        save_path=str(output_path / "spacetime_curvature.png")
    )

    # 生成统计报告
    report = {
        'simulation_config': {
            'black_hole_mass': mass,
            'number_of_rays': num_rays,
            'camera_distance': camera_distance,
            'resolution': camera.resolution
        },
        'results': analysis,
        'output_files': {
            'trajectories': str(output_path / "ray_trajectories.png"),
            'intensity_map': str(output_path / "intensity_map.png"),
            'curvature': str(output_path / "spacetime_curvature.png")
        }
    }

    print("\\n=== 模拟结果 ===")
    print(f"总光线数: {analysis['total_rays']}")
    print(f"逃逸比例: {analysis['escape_fraction']:.1%}")
    print(f"捕获比例: {analysis['capture_fraction']:.1%}")
    print(f"平均偏折角: {np.degrees(analysis['mean_deflection_angle']):.2f}°")
    print(f"最大偏折角: {np.degrees(analysis['max_deflection_angle']):.2f}°")
    print(f"计算速度: {analysis['ray_statistics']['rays_per_second']:.1f} 光线/秒")

    print(f"\\n输出文件保存在: {output_path}")

    return report


def create_demo_rays(metric: SchwarzschildMetric,
                    demo_type: str = "deflection_test",
                    num_rays: int = 12) -> list:
    """
    创建演示用的测试光线

    Args:
        metric: 黑洞度规
        demo_type: 演示类型 ("deflection_test", "photon_sphere", "close_approach")
        num_rays: 光线数量

    Returns:
        测试光线列表
    """
    if demo_type == "deflection_test":
        return _create_deflection_test_rays(metric, num_rays)
    elif demo_type == "photon_sphere":
        return _create_photon_sphere_rays(metric, num_rays)
    elif demo_type == "close_approach":
        return _create_close_approach_rays(metric, num_rays)
    else:
        raise ValueError(f"未知的演示类型: {demo_type}")


def _create_deflection_test_rays(metric: SchwarzschildMetric, num_rays: int) -> list:
    """创建光线偏折测试光线"""
    rays = []
    tracer = RayTracer(metric)
    params = IntegrationParameters(max_steps=2000)

    # 在不同碰撞参数下测试光线
    impact_parameters = np.linspace(2.5, 15.0, num_rays)

    for b in impact_parameters:
        # 从远处以切向方向发射光线
        initial_state = create_initial_photon_state(
            position=(50.0, np.pi/2, 0.0),  # 远处
            direction=(0.0, 0.0, 1.0),     # 切向
            energy=1.0
        )

        result = tracer.solver.solve_geodesic(initial_state, params)
        rays.append(result)

    return rays


def _create_photon_sphere_rays(metric: SchwarzschildMetric, num_rays: int) -> list:
    """创建光子球附近的测试光线"""
    rays = []
    tracer = RayTracer(metric)
    params = IntegrationParameters(max_steps=5000)

    # 在光子球附近的不同轨道
    r_test = 3.5 * metric.mass  # 光子球附近

    for i in range(num_rays):
        phi = 2 * np.pi * i / num_rays

        # 创建切向轨道
        direction_magnitude = np.sqrt(metric.mass / r_test)  # 近似圆轨道速度

        initial_state = create_initial_photon_state(
            position=(r_test, np.pi/2, phi),
            direction=(0.0, 0.0, direction_magnitude),
            energy=1.0
        )

        result = tracer.solver.solve_geodesic(initial_state, params)
        rays.append(result)

    return rays


def _create_close_approach_rays(metric: SchwarzschildMetric, num_rays: int) -> list:
    """创建近距离通过的测试光线"""
    rays = []
    tracer = RayTracer(metric)
    params = IntegrationParameters(max_steps=1500)

    # 从不同角度近距离通过黑洞
    approach_distance = 2.5 * metric.mass  # 略大于事件视界

    for i in range(num_rays):
        angle = 2 * np.pi * i / num_rays

        # 计算近距离通过的方向
        dr = np.cos(angle) * 0.1  # 轻微径向分量
        dphi = np.sin(angle) / approach_distance  # 切向分量

        initial_state = create_initial_photon_state(
            position=(10.0, np.pi/2, 0.0),
            direction=(dr, 0.0, dphi),
            energy=1.0
        )

        result = tracer.solver.solve_geodesic(initial_state, params)
        rays.append(result)

    return rays


def export_simulation_report(results: Dict, output_path: str = "simulation_report.txt"):
    """
    导出模拟报告

    Args:
        results: run_simple_simulation 的返回结果
        output_path: 报告文件路径
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("黑洞光线追踪模拟报告\\n")
        f.write("=" * 50 + "\\n\\n")

        # 配置信息
        config = results['simulation_config']
        f.write("模拟配置:\\n")
        f.write(f"  黑洞质量: {config['black_hole_mass']} M☉\\n")
        f.write(f"  光线数量: {config['number_of_rays']}\\n")
        f.write(f"  相机距离: {config['camera_distance']} M\\n")
        f.write(f"  分辨率: {config['resolution'][0]} x {config['resolution'][1]}\\n\\n")

        # 结果分析
        analysis = results['results']
        f.write("模拟结果:\\n")
        f.write(f"  总光线数: {analysis['total_rays']}\\n")
        f.write(f"  逃逸光线: {analysis['escape_fraction']:.1%}\\n")
        f.write(f"  捕获光线: {analysis['capture_fraction']:.1%}\\n")
        f.write(f"  平均偏折角: {np.degrees(analysis['mean_deflection_angle']):.2f}°\\n")
        f.write(f"  最大偏折角: {np.degrees(analysis['max_deflection_angle']):.2f}°\\n")
        f.write(f"  计算性能: {analysis['ray_statistics']['rays_per_second']:.1f} 光线/秒\\n\\n")

        # 输出文件
        f.write("输出文件:\\n")
        for name, path in results['output_files'].items():
            f.write(f"  {name}: {path}\\n")

    print(f"模拟报告已导出到: {output_path}")


# 初始化时设置matplotlib
setup_matplotlib_for_plotting()

print(f"黑洞光线追踪模拟器 v{__version__}")
print(f"作者: {__author__}")
print("=== 准备就绪 ===")
