"""
黑洞光线追踪 - 可视化模块
实现3D光线轨迹可视化和物理特征展示

作者: MiniMax Agent
日期: 2025-10-29
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from typing import List, Optional, Tuple, Dict, Union
import warnings

try:
    from .physics import SchwarzschildMetric, GeodesicResult, RayState
    from .raytracer import RayTracingResult
except ImportError:
    from physics import SchwarzschildMetric, GeodesicResult, RayState
    from raytracer import RayTracingResult


def setup_matplotlib_for_plotting():
    """
    设置matplotlib绘图环境
    
    根据最佳实践配置matplotlib，确保跨平台兼容性和正确的字体显示
    """
    import warnings
    import seaborn as sns
    
    # 确保显示警告
    warnings.filterwarnings('default')
    
    # 配置matplotlib为非交互模式
    plt.switch_backend("Agg")
    
    # 设置图表风格
    try:
        plt.style.use("seaborn-v0_8")
        sns.set_palette("husl")
    except:
        # 如果seaborn样式不可用，使用默认样式
        plt.style.use("default")
    
    # 配置跨平台兼容的字体
    # 必须在style.use之后设置，否则会被样式配置覆盖
    plt.rcParams["font.sans-serif"] = [
        "Noto Sans CJK SC", "WenQuanYi Zen Hei", "PingFang SC", 
        "Arial Unicode MS", "Hiragino Sans GB", "SimHei"
    ]
    plt.rcParams["axes.unicode_minus"] = False
    
    # 设置高质量显示
    plt.rcParams['figure.dpi'] = 100
    plt.rcParams['savefig.dpi'] = 300
    plt.rcParams['font.size'] = 12


class BlackHoleVisualizer:
    """
    黑洞3D可视化器
    
    提供专业的黑洞光线追踪结果可视化，包括：
    - 3D光线路径显示
    - 物理特征叠加
    - 多视角动画
    - 科学质量图像生成
    """
    
    def __init__(self, metric: SchwarzschildMetric):
        """
        初始化可视化器
        
        Args:
            metric: 史瓦西黑洞度规实例
        """
        self.metric = metric
        
        # 颜色配置
        self.colors = {
            'black_hole': '#000000',
            'event_horizon': '#FF0000',
            'photon_sphere': '#00FF00',
            'light_rays': '#0000FF',
            'trajectory': '#FF6600',
            'camera': '#FFFF00',
            'accretion_disk': '#FFAA00'
        }
        
        # 设置matplotlib
        setup_matplotlib_for_plotting()
    
    def plot_geodesics(self, 
                      geodesics: List[GeodesicResult],
                      save_path: Optional[str] = None,
                      figsize: Tuple[int, int] = (15, 12),
                      view_angle: Tuple[float, float] = (30, 45),
                      show_legend: bool = True) -> plt.Figure:
        """
        绘制3D光线路径
        
        Args:
            geodesics: 测地线结果列表
            save_path: 保存路径 (可选)
            figsize: 图像大小
            view_angle: 视角角度 (elevation, azimuth)
            show_legend: 是否显示图例
            
        Returns:
            matplotlib图形对象
        """
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection='3d')
        
        # 设置坐标系范围
        self._setup_coordinate_system(ax)
        
        # 绘制黑洞物理特征
        self._add_physical_features(ax)
        
        # 绘制光线轨迹
        self._plot_ray_trajectories(ax, geodesics)
        
        # 设置视角
        ax.view_init(elev=view_angle[0], azim=view_angle[1])
        
        # 添加标签和图例
        self._add_labels_and_legend(ax, geodesics, show_legend)
        
        # 保存图像
        if save_path:
            plt.tight_layout()
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"图像已保存到: {save_path}")
        
        return fig
    
    def plot_space_time_curvature(self, 
                                 r_range: Tuple[float, float] = (2.1, 20.0),
                                 save_path: Optional[str] = None,
                                 figsize: Tuple[int, int] = (12, 8)) -> plt.Figure:
        """
        绘制时空弯曲可视化
        
        显示黑洞周围的时空几何性质
        
        Args:
            r_range: 径向范围
            save_path: 保存路径
            figsize: 图像大小
            
        Returns:
            matplotlib图形对象
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
        
        r_values = np.linspace(r_range[0], r_range[1], 100)
        
        # 计算度规分量
        g_tt_values = []
        g_rr_values = []
        curvature_values = []
        
        for r in r_values:
            g_tt = -(1 - 2 * self.metric.mass / r)
            g_rr = 1 / (1 - 2 * self.metric.mass / r)
            
            g_tt_values.append(g_tt)
            g_rr_values.append(g_rr)
            
            # 简化的曲率标量 (用于可视化)
            curvature = 12 * self.metric.mass**2 / r**6
            curvature_values.append(curvature)
        
        # 绘制度规分量
        ax1.plot(r_values, g_tt_values, 'b-', label='g_tt', linewidth=2)
        ax1.plot(r_values, g_rr_values, 'r-', label='g_rr', linewidth=2)
        ax1.axvline(x=self.metric.schwarzschild_radius, color='k', 
                   linestyle='--', alpha=0.7, label='事件视界')
        ax1.axvline(x=self.metric.photon_sphere_radius, color='g', 
                   linestyle='--', alpha=0.7, label='光子球')
        ax1.set_xlabel('径向距离 r')
        ax1.set_ylabel('度规分量')
        ax1.set_title('史瓦西度规分量')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 绘制时空曲率
        ax2.semilogy(r_values, curvature_values, 'purple', linewidth=2)
        ax2.axvline(x=self.metric.schwarzschild_radius, color='k', 
                   linestyle='--', alpha=0.7, label='事件视界')
        ax2.axvline(x=self.metric.photon_sphere_radius, color='g', 
                   linestyle='--', alpha=0.7, label='光子球')
        ax2.set_xlabel('径向距离 r')
        ax2.set_ylabel('曲率标量 (对数尺度)')
        ax2.set_title('时空曲率')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"时空弯曲图已保存到: {save_path}")
        
        return fig
    
    def animate_light_propagation(self, 
                                 geodesics: List[GeodesicResult],
                                 output_path: str,
                                 frame_interval: float = 0.1,
                                 show_physics_features: bool = True) -> None:
        """
        创建光线传播动画
        
        Args:
            geodesics: 测地线结果列表
            output_path: 输出动画文件路径
            frame_interval: 帧间隔 (秒)
            show_physics_features: 是否显示物理特征
        """
        import matplotlib.animation as animation
        
        # 计算动画参数
        max_steps = max(len(geo.trajectory) for geo in geodesics if geo.trajectory)
        if max_steps == 0:
            warnings.warn("没有轨迹数据，无法创建动画")
            return
        
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # 初始设置
        self._setup_coordinate_system(ax)
        if show_physics_features:
            self._add_physical_features(ax)
        
        # 初始化线条和点
        lines = []
        points = []
        for i, geo in enumerate(geodesics):
            if geo.spatial_trajectory.size > 0:
                line, = ax.plot([], [], [], 'b-', alpha=0.6, linewidth=1)
                point, = ax.plot([], [], [], 'ro', markersize=3)
                lines.append(line)
                points.append(point)
        
        # 设置标签
        ax.set_xlabel('X (M)')
        ax.set_ylabel('Y (M)')
        ax.set_zlabel('Z (M)')
        ax.set_title('黑洞光线传播动画')
        
        def animate(frame):
            """动画更新函数"""
            for i, (geo, line, point) in enumerate(zip(geodesics, lines, points)):
                if frame < len(geo.trajectory):
                    # 更新轨迹到当前帧
                    trajectory = geo.spatial_trajectory[:frame+1]
                    if trajectory.size > 0:
                        line.set_data_3d(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2])
                        # 设置当前点
                        current_point = trajectory[-1]
                        point.set_data_3d([current_point[0]], [current_point[1]], [current_point[2]])
            
            return lines + points
        
        # 创建动画
        anim = animation.FuncAnimation(
            fig, animate, frames=max_steps, interval=frame_interval*1000, 
            blit=False, repeat=True
        )
        
        # 保存动画
        anim.save(output_path, writer='pillow', fps=int(1/frame_interval))
        print(f"动画已保存到: {output_path}")
        
        plt.close(fig)
    
    def create_ray_intensity_image(self, 
                                  ray_result: RayTracingResult,
                                  color_map: str = 'plasma',
                                  save_path: Optional[str] = None) -> plt.Figure:
        """
        基于光线结果创建强度图像
        
        Args:
            ray_result: 光线追踪结果
            color_map: 颜色映射
            save_path: 保存路径
            
        Returns:
            matplotlib图形对象
        """
        height, width = ray_result.image_shape
        intensity_map = np.zeros((height, width))
        
        # 根据光线逃逸和偏折角度计算强度
        for y in range(height):
            for x in range(width):
                geo = ray_result.get_ray_at(x, y)
                if geo is None:
                    intensity_map[y, x] = 0
                elif geo.termination_reason == "event_horizon":
                    intensity_map[y, x] = 0  # 黑洞捕获，黑色
                else:
                    # 根据偏折角度计算强度
                    bending_angle = geo.compute_bending_angle()
                    intensity = min(1.0, bending_angle * 10)  # 缩放系数
                    intensity_map[y, x] = intensity
        
        # 创建图像
        fig, ax = plt.subplots(figsize=(10, 8))
        im = ax.imshow(intensity_map, cmap=color_map, origin='lower')
        
        # 添加颜色条
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('光线偏折强度')
        
        # 设置标题和标签
        ax.set_title('黑洞引力透镜效应强度图')
        ax.set_xlabel('像素 X')
        ax.set_ylabel('像素 Y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"强度图已保存到: {save_path}")
        
        return fig
    
    def compare_multiple_rays(self, 
                             geodesics_list: List[List[GeodesicResult]],
                             labels: List[str],
                             save_path: Optional[str] = None,
                             figsize: Tuple[int, int] = (16, 12)) -> plt.Figure:
        """
        对比多个光线集合
        
        Args:
            geodesics_list: 多个测地线集合
            labels: 集合标签
            save_path: 保存路径
            figsize: 图像大小
            
        Returns:
            matplotlib图形对象
        """
        n_sets = len(geodesics_list)
        fig = plt.figure(figsize=figsize)
        
        # 计算子图布局
        cols = min(3, n_sets)
        rows = (n_sets + cols - 1) // cols
        
        for i, (geodesics, label) in enumerate(zip(geodesics_list, labels)):
            ax = fig.add_subplot(rows, cols, i+1, projection='3d')
            
            self._setup_coordinate_system(ax)
            self._add_physical_features(ax)
            self._plot_ray_trajectories(ax, geodesics, alpha=0.7)
            
            ax.set_title(f'{label}\\n({len(geodesics)} 条光线)')
            ax.view_init(elev=20, azim=45)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"对比图已保存到: {save_path}")
        
        return fig
    
    def _setup_coordinate_system(self, ax: plt.Axes):
        """设置3D坐标系"""
        # 设置坐标轴范围
        max_range = 20 * self.metric.mass
        
        ax.set_xlim([-max_range, max_range])
        ax.set_ylim([-max_range, max_range])
        ax.set_zlim([-max_range, max_range])
        
        # 设置标签
        ax.set_xlabel('X (M)')
        ax.set_ylabel('Y (M)')
        ax.set_zlabel('Z (M)')
        
        # 设置网格
        ax.grid(True, alpha=0.3)
    
    def _add_physical_features(self, ax: plt.Axes):
        """添加物理特征到图表"""
        # 事件视界球体
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        x_h = self.metric.schwarzschild_radius * np.outer(np.cos(u), np.sin(v))
        y_h = self.metric.schwarzschild_radius * np.outer(np.sin(u), np.sin(v))
        z_h = self.metric.schwarzschild_radius * np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax.plot_surface(x_h, y_h, z_h, color=self.colors['event_horizon'], 
                       alpha=0.3, linewidth=0, antialiased=True)
        
        # 光子球球体
        x_p = self.metric.photon_sphere_radius * np.outer(np.cos(u), np.sin(v))
        y_p = self.metric.photon_sphere_radius * np.outer(np.sin(u), np.sin(v))
        z_p = self.metric.photon_sphere_radius * np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax.plot_surface(x_p, y_p, z_p, color=self.colors['photon_sphere'], 
                       alpha=0.2, linewidth=0, antialiased=True)
        
        # 添加环面吸积盘示意
        self._add_accretion_disk(ax)
    
    def _add_accretion_disk(self, ax: plt.Axes):
        """添加吸积盘环面"""
        r_inner = 3 * self.metric.mass
        r_outer = 10 * self.metric.mass
        
        # 创建环面
        u = np.linspace(0, 2*np.pi, 30)
        v = np.linspace(0, 2*np.pi, 20)
        u, v = np.meshgrid(u, v)
        
        r_central = (r_inner + r_outer) / 2
        r_thickness = (r_outer - r_inner) / 4
        
        x = (r_central + r_thickness * np.cos(v)) * np.cos(u)
        y = (r_central + r_thickness * np.cos(v)) * np.sin(u)
        z = r_thickness * np.sin(v)
        
        ax.plot_surface(x, y, z, color=self.colors['accretion_disk'], 
                       alpha=0.4, linewidth=0, antialiased=True)
    
    def _plot_ray_trajectories(self, 
                              ax: plt.Axes, 
                              geodesics: List[GeodesicResult],
                              alpha: float = 0.8):
        """绘制光线轨迹"""
        colors = plt.cm.viridis(np.linspace(0, 1, len(geodesics)))
        
        for i, geo in enumerate(geodesics):
            if geo.spatial_trajectory.size > 0:
                trajectory = geo.spatial_trajectory
                ax.plot(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2], 
                       color=colors[i], alpha=alpha, linewidth=1.5)
                
                # 标记起点和终点
                if len(trajectory) > 1:
                    ax.scatter(trajectory[0, 0], trajectory[0, 1], trajectory[0, 2], 
                             color='green', s=50, marker='o', alpha=0.8, label='发射点' if i == 0 else "")
                    ax.scatter(trajectory[-1, 0], trajectory[-1, 1], trajectory[-1, 2], 
                             color='red', s=50, marker='s', alpha=0.8, label='终点' if i == 0 else "")
    
    def _add_labels_and_legend(self, 
                              ax: plt.Axes, 
                              geodesics: List[GeodesicResult],
                              show_legend: bool):
        """添加标签和图例"""
        ax.set_title(f'黑洞光线追踪\\n({len(geodesics)} 条光线)')
        
        if show_legend:
            # 创建自定义图例
            legend_elements = [
                plt.Line2D([0], [0], color='red', alpha=0.3, label='事件视界 (r=2M)'),
                plt.Line2D([0], [0], color='green', alpha=0.2, label='光子球 (r=3M)'),
                plt.Line2D([0], [0], color='orange', alpha=0.4, label='吸积盘'),
                plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='green', 
                          markersize=8, label='光线起点'),
                plt.Line2D([0], [0], marker='s', color='w', markerfacecolor='red', 
                          markersize=8, label='光线终点')
            ]
            ax.legend(handles=legend_elements, loc='upper right', bbox_to_anchor=(1, 1))


class PhysicsAnnotations:
    """物理标注工具类"""
    
    @staticmethod
    def add_deflection_angles(ax: plt.Axes, geodesics: List[GeodesicResult]):
        """在图表上添加偏折角度标注"""
        for i, geo in enumerate(geodesics):
            if geo.spatial_trajectory.size > 2:
                # 计算起始和结束点
                start = geo.spatial_trajectory[0]
                end = geo.spatial_trajectory[-1]
                
                # 在终点添加角度标注
                angle = geo.compute_bending_angle()
                angle_deg = np.degrees(angle)
                
                ax.text(end[0], end[1], end[2], 
                       f'{angle_deg:.1f}°', 
                       fontsize=8, ha='center', va='bottom')
    
    @staticmethod
    def add_impact_parameters(ax: plt.Axes, geodesics: List[GeodesicResult]):
        """添加碰撞参数标注"""
        for i, geo in enumerate(geodesics):
            if geo.spatial_trajectory.size > 0 and geo.escape_to_infinity():
                # 估算碰撞参数
                b_impact = geo.min_radius * np.sin(geo.compute_bending_angle())
                
                # 在轨迹中点添加标注
                mid_idx = len(geo.spatial_trajectory) // 2
                mid_point = geo.spatial_trajectory[mid_idx]
                
                ax.text(mid_point[0], mid_point[1], mid_point[2], 
                       f'b={b_impact:.1f}M', 
                       fontsize=8, ha='center', va='bottom')


if __name__ == "__main__":
    # 测试可视化功能
    print("=== 黑洞可视化测试 ===")
    
    from .physics import SchwarzschildMetric, create_initial_photon_state
    from .integrator import IntegrationParameters
    from .raytracer import RayTracer, quick_lens_test
    
    # 创建测试数据
    metric = SchwarzschildMetric(mass=1.0)
    visualizer = BlackHoleVisualizer(metric)
    
    # 生成测试光线
    print("生成测试光线...")
    test_rays = quick_lens_test(metric, num_rays=10)
    
    # 测试3D可视化
    print("创建3D可视化...")
    fig1 = visualizer.plot_geodesics(
        test_rays, 
        save_path="code/black_hole_simulator/test_geodesics.png",
        view_angle=(25, 45)
    )
    
    # 测试时空弯曲可视化
    print("创建时空弯曲图...")
    fig2 = visualizer.plot_space_time_curvature(
        save_path="code/black_hole_simulator/test_curvature.png"
    )
    
    print(f"\\n测试完成！生成的文件:")
    print("- code/black_hole_simulator/test_geodesics.png")
    print("- code/black_hole_simulator/test_curvature.png")
    
    print("\\n=== 可视化测试完成 ===")
