"""
黑洞光线追踪模拟器 - 多光线可视化
演示如何模拟一束平行光线经过黑洞时的引力透镜效应

作者: MiniMax Agent
日期: 2025-10-31

这个脚本执行以下操作:
1. 初始化一个史瓦西黑洞。
2. 在远离黑洞的地方创建一束平行的光子。
3. 使用测地线求解器计算每条光线的路径。
4. 使用可视化工具将所有光线的轨迹绘制在3D空间中。
"""

import sys
import os
import numpy as np

# 将项目根目录添加到Python路径中，以便导入模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    # 从black_hole_simulator模块导入必要的类和函数
    from physics import SchwarzschildMetric, create_initial_photon_state
    from integrator import GeodesicSolver, IntegrationParameters
    from visualization import BlackHoleVisualizer
except ImportError:
    print("错误：无法导入 black_hole_simulator 模块。 সন")
    print("请确保您在正确的项目目录中运行此脚本。")
    sys.exit(1)


def generate_parallel_rays(num_rays: int, start_distance: float, max_impact_param: float):
    """
    生成一束平行的光线。

    这些光线从 y = -start_distance 处开始，沿着 +y 方向移动，
    分布在不同的 x 位置（碰撞参数）。

    Args:
        num_rays (int): 要生成的光线数量。
        start_distance (float): 光线的起始径向距离。
        max_impact_param (float): 最大碰撞参数 (x方向的偏移)。

    Returns:
        list: RayState 对象的列表，代表每条光线的初始状态。
    """
    initial_states = []
    # 在 -max_impact_param 和 +max_impact_param 之间创建一系列碰撞参数
    impact_params = np.linspace(-max_impact_param, max_impact_param, num_rays)

    for b in impact_params:
        # 初始位置 (r, theta, phi)
        # 我们将笛卡尔坐标 (x=b, y=-start_distance, z=0) 转换成球坐标
        r = np.sqrt(b**2 + start_distance**2)
        theta = np.pi / 2  # 所有光线都在赤道平面上 (z=0)
        phi = np.arctan2(-start_distance, b)

        # 初始方向 (dr, dtheta, dphi)
        # 所有光线都平行于y轴朝正方向移动
        # 速度向量在笛卡尔坐标中是 (0, 1, 0)
        # 我们需要把它转换成球坐标中的方向分量
        dr = (b * 0 + (-start_distance) * 1) / r  # (x*vx + y*vy)/r
        dtheta = 0  # 保持在赤道平面
        dphi = (b * 1 - (-start_distance) * 0) / (r**2 * np.sin(theta)**2) # (x*vy - y*vx)/(r^2*sin^2(theta))

        # 创建光子的初始状态
        state = create_initial_photon_state(
            position=(r, theta, phi),
            direction=(dr, dtheta, dphi),
            energy=1.0
        )
        initial_states.append(state)

    return initial_states


def main():
    """
    主函数，运行完整的多光线模拟和可视化。
    """
    print("="*60)
    print("黑洞多光线模拟")
    print("="*60)

    # 1. 初始化物理环境
    # 创建一个质量为1个太阳质量的史瓦西黑洞
    metric = SchwarzschildMetric(mass=1.0)
    print(f"已创建黑洞，事件视界半径: {metric.schwarzschild_radius:.2f} km, "
          f"光子球半径: {metric.photon_sphere_radius:.2f} km")

    # 初始化测地线求解器和可视化工具
    solver = GeodesicSolver(metric)
    visualizer = BlackHoleVisualizer(metric)

    # 2. 设置模拟参数
    # 配置积分器参数以获得较高的精度
    integration_params = IntegrationParameters(
        step_size=0.1,
        max_steps=10000,
        adaptive_integration=True,
        tolerance=1e-8,
        min_step_size=1e-5,
        max_step_size=0.5
    )

    # 3. 生成初始光线
    num_rays = 20  # 要模拟的光线数量
    start_distance = 25.0  # 光线起始位置 (y = -25)
    max_impact_param = 15.0 # 光线在x轴上的最大分布范围
    
    print(f"\n正在生成 {num_rays} 条平行光线...")
    initial_rays = generate_parallel_rays(num_rays, start_distance, max_impact_param)
    print("光线生成完毕。")

    # 4. 求解所有光线的测地线
    print("\n开始计算光线轨迹...")
    geodesic_results = []
    for i, ray_state in enumerate(initial_rays):
        print(f"  计算光线 {i+1}/{num_rays}...")
        result = solver.solve_geodesic(ray_state, integration_params)
        geodesic_results.append(result)
    print("所有轨迹计算完成。")

    # 5. 可视化结果
    output_filename = "many_rays_visualization.png"
    output_path = os.path.join(os.path.dirname(__file__), output_filename)
    
    print(f"\n正在生成3D可视化图像，将保存到: {output_path}")
    
    visualizer.plot_geodesics(
        geodesics=geodesic_results,
        save_path=output_path,
        figsize=(16, 12),
        view_angle=(45, 60), # 调整视角以获得最佳效果
        show_legend=True
    )
    
    print("\n模拟完成！")
    print("可视化图像已成功生成。您可以查看图像文件来观察引力透镜效应。 সন")


if __name__ == "__main__":
    main()
