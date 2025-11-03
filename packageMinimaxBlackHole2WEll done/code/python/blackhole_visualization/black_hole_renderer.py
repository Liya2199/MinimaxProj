"""
黑洞渲染系统
实现黑洞物理特征的可视化：事件视界、奇点、光子球等
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
from typing import Tuple, List, Optional, Dict, Any, Union
from dataclasses import dataclass
from matplotlib_config import MatplotlibConfig
import math


@dataclass
class BlackHoleParams:
    """黑洞物理参数"""
    mass: float = 1.0  # 黑洞质量 (以太阳质量为单位)
    rs: float = 2.0    # Schwarzschild半径
    photon_sphere: float = 1.5  # 光子球半径
    accretion_disk_inner: float = 3.0  # 吸积盘内半径
    accretion_disk_outer: float = 10.0  # 吸积盘外半径
    temperature: float = 1e8  # 吸积盘温度 (K)
    spin: float = 0.0  # 自旋参数 (0-1)


@dataclass
class ColorScheme:
    """颜色方案定义"""
    black_hole: str = '#000000'  # 黑洞本体颜色
    event_horizon: str = '#1a1a1a'  # 事件视界颜色
    photon_sphere: str = '#ff6b35'  # 光子球颜色
    accretion_disk: str = '#4a90e2'  # 吸积盘颜色
    spacetime_curvature: str = '#e74c3c'  # 时空弯曲颜色
    background: str = '#000011'  # 背景颜色
    stars: str = '#ffffff'  # 恒星颜色
    temperature_colormap: str = 'inferno'  # 温度色彩映射


class BlackHoleRenderer:
    """黑洞渲染器主类"""
    
    def __init__(self, config: MatplotlibConfig):
        """
        初始化黑洞渲染器
        
        Args:
            config: Matplotlib配置对象
        """
        self.config = config
        self.params = BlackHoleParams()
        self.colors = ColorScheme()
        self.figure: Optional[plt.Figure] = None
        self.axes: List[plt.Axes] = []
        
        # 预设的物理参数
        self._setup_physical_constants()
    
    def _setup_physical_constants(self):
        """设置物理常数"""
        # Schwarzschild半径计算 rs = 2GM/c^2
        self.rs = 2 * 9.74e-3 * self.params.mass  # km per solar mass
        self.photon_sphere = 1.5 * self.rs
        self.innermost_stable_orbit = 3 * self.rs if self.params.spin == 0 else self.rs * (1 + np.sqrt(1 - self.params.spin**2))
        
        # 更新参数
        self.params.rs = self.rs
        self.params.photon_sphere = self.photon_sphere
        self.params.accretion_disk_inner = self.innermost_stable_orbit
    
    def create_event_horizon_mesh(self, resolution: int = 200) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        创建事件视界的网格表示
        
        Args:
            resolution: 网格分辨率
            
        Returns:
            (X, Y, Z) 坐标数组
        """
        # 创建极坐标网格
        theta = np.linspace(0, 2*np.pi, resolution)
        phi = np.linspace(0, np.pi, resolution//2)
        THETA, PHI = np.meshgrid(theta, phi)
        
        # 事件视界的球面坐标 (黑洞半径)
        r = self.rs
        X = r * np.sin(PHI) * np.cos(THETA)
        Y = r * np.sin(PHI) * np.sin(THETA)
        Z = r * np.cos(PHI)
        
        return X, Y, Z
    
    def create_photon_sphere_ring(self, num_points: int = 100) -> Tuple[np.ndarray, np.ndarray]:
        """
        创建光子球环
        
        Args:
            num_points: 环形点数量
            
        Returns:
            (x, y) 坐标数组
        """
        theta = np.linspace(0, 2*np.pi, num_points)
        x = self.photon_sphere * np.cos(theta)
        y = self.photon_sphere * np.sin(theta)
        return x, y
    
    def create_accretion_disk_mesh(self, 
                                  inner_radius: float, 
                                  outer_radius: float, 
                                  resolution: int = 50) -> Tuple[np.ndarray, np.ndarray]:
        """
        创建吸积盘网格
        
        Args:
            inner_radius: 内半径
            outer_radius: 外半径
            resolution: 网格分辨率
            
        Returns:
            (r, theta) 极坐标网格
        """
        r = np.linspace(inner_radius, outer_radius, resolution)
        theta = np.linspace(0, 2*np.pi, resolution*2)
        R, THETA = np.meshgrid(r, theta)
        
        # 转换为笛卡尔坐标
        X = R * np.cos(THETA)
        Y = R * np.sin(THETA)
        
        return X, Y
    
    def calculate_temperature_profile(self, r: Union[np.ndarray, List[float]]) -> np.ndarray:
        """
        计算吸积盘温度分布
        
        Args:
            r: 半径数组
            
        Returns:
            温度数组
        """
        # 确保输入是numpy数组
        r = np.asarray(r)
        
        # Shakura-Sunyaev盘模型
        alpha = 0.1
        mdot = 0.1  # 质量吸积率
        m_bh = self.params.mass
        
        # 避免除零
        r_safe = np.maximum(r, 0.01)
        
        # 温度分布 T(r) ~ r^(-3/4)
        T = (3 * self.params.mass * mdot / (8 * np.pi * r_safe**3))**(1/4)
        
        # 归一化
        if len(T) > 0 and np.max(T) > 0:
            T = T / np.max(T) * self.params.temperature
        
        return T
    
    def create_spacetime_curvature_grid(self, 
                                       x_range: Tuple[float, float] = (-5, 5),
                                       y_range: Tuple[float, float] = (-5, 5),
                                       resolution: int = 100) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        创建时空弯曲网格
        
        Args:
            x_range: x轴范围
            y_range: y轴范围
            resolution: 网格分辨率
            
        Returns:
            (X, Y, Z) 坐标数组，其中Z表示时空弯曲强度
        """
        x = np.linspace(x_range[0], x_range[1], resolution)
        y = np.linspace(y_range[0], y_range[1], resolution)
        X, Y = np.meshgrid(x, y)
        
        r = np.sqrt(X**2 + Y**2)
        
        # 时空弯曲强度 (Schwarzschild度规的Kretschmann标量)
        r_avoid_zero = np.maximum(r, 0.1)  # 避免除零
        curvature = 48 * self.rs**2 / r_avoid_zero**6
        
        # 归一化
        curvature = curvature / np.max(curvature)
        
        return X, Y, curvature
    
    def render_black_hole_overview(self) -> plt.Figure:
        """
        渲染黑洞概览图
        
        Returns:
            matplotlib图形对象
        """
        fig = self.config.create_figure(figsize=(16, 12))
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
        
        # 子图1: 侧视图
        ax1 = fig.add_subplot(gs[0, 0])
        self._render_side_view(ax1)
        ax1.set_title('侧视图 - 黑洞结构', fontsize=14, pad=20)
        
        # 子图2: 俯视图
        ax2 = fig.add_subplot(gs[0, 1])
        self._render_top_view(ax2)
        ax2.set_title('俯视图 - 吸积盘和光子球', fontsize=14, pad=20)
        
        # 子图3: 时空弯曲
        ax3 = fig.add_subplot(gs[1, 0])
        self._render_spacetime_curvature(ax3)
        ax3.set_title('时空弯曲 - 曲率分布', fontsize=14, pad=20)
        
        # 子图4: 温度分布
        ax4 = fig.add_subplot(gs[1, 1])
        self._render_temperature_profile(ax4)
        ax4.set_title('吸积盘温度分布', fontsize=14, pad=20)
        
        return fig
    
    def _render_side_view(self, ax: plt.Axes):
        """渲染侧视图"""
        # 创建事件视界 (2D截面)
        theta = np.linspace(0, 2*np.pi, 200)
        x_eh = self.rs * np.cos(theta)
        y_eh = self.rs * np.sin(theta)
        
        # 事件视界
        ax.fill(x_eh, y_eh, color=self.colors.black_hole, alpha=1.0, label='事件视界')
        
        # 光子球环
        x_ph = self.photon_sphere * np.cos(theta)
        y_ph = self.photon_sphere * np.sin(theta)
        ax.plot(x_ph, y_ph, color=self.colors.photon_sphere, linewidth=3, 
                label=f'光子球 (r={self.photon_sphere:.1f})')
        
        # 最内稳定圆轨道
        x_isco = self.params.accretion_disk_inner * np.cos(theta)
        y_isco = self.params.accretion_disk_inner * np.sin(theta)
        ax.plot(x_isco, y_isco, '--', color='orange', linewidth=2, 
                label=f'ISCO (r={self.params.accretion_disk_inner:.1f})')
        
        # 吸积盘
        r_inner = self.params.accretion_disk_inner
        r_outer = self.params.accretion_disk_outer
        
        # 创建吸积盘厚度变化
        r_disk = np.linspace(r_inner, r_outer, 50)
        disk_thickness = 0.1 + 0.05 * (r_disk / r_outer)**2  # 随半径增加变厚
        
        for i, r in enumerate(r_disk[:-1]):
            thickness = disk_thickness[i]
            x_upper = (r + thickness) * np.cos(theta)
            y_upper = (r + thickness) * np.sin(theta)
            x_lower = (r - thickness) * np.cos(theta)
            y_lower = (r - thickness) * np.sin(theta)
            
            # 设置吸积盘颜色 (随半径变化)
            alpha = 0.3 + 0.4 * (i / len(r_disk))
            color = plt.cm.coolwarm(0.7 + 0.3 * (i / len(r_disk)))
            
            ax.fill_between(x_upper, y_upper, x_lower, y_lower, 
                           alpha=alpha, color=color)
        
        # 设置坐标轴
        ax.set_xlim(-r_outer*1.2, r_outer*1.2)
        ax.set_ylim(-r_outer*1.2, r_outer*1.2)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right', fontsize=10)
        
        # 添加注释
        ax.annotate('奇点', xy=(0, 0), xytext=(r_outer*0.5, r_outer*0.5),
                   arrowprops=dict(arrowstyle='->', color='red', lw=2),
                   fontsize=12, color='red', weight='bold')
    
    def _render_top_view(self, ax: plt.Axes):
        """渲染俯视图"""
        # 事件视界
        circle_eh = plt.Circle((0, 0), self.rs, color=self.colors.event_horizon, 
                              alpha=1.0, label='事件视界')
        ax.add_patch(circle_eh)
        
        # 光子球环
        x_ph, y_ph = self.create_photon_sphere_ring()
        ax.plot(x_ph, y_ph, color=self.colors.photon_sphere, linewidth=3, 
                label='光子球')
        
        # 最内稳定圆轨道
        circle_isco = plt.Circle((0, 0), self.params.accretion_disk_inner, 
                               fill=False, linestyle='--', color='orange', linewidth=2,
                               label='ISCO')
        ax.add_patch(circle_isco)
        
        # 吸积盘 (渐变效果)
        r_inner = self.params.accretion_disk_inner
        r_outer = self.params.accretion_disk_outer
        
        # 创建径向渐变
        r_values = np.linspace(r_inner, r_outer, 50)
        temperatures = self.calculate_temperature_profile(r_values)
        
        for i, r in enumerate(r_values[:-1]):
            alpha = 0.2 + 0.6 * (temperatures[i] / np.max(temperatures))
            circle = plt.Circle((0, 0), r, fill=False, 
                              color=plt.cm.inferno(temperatures[i] / np.max(temperatures)),
                              alpha=alpha, linewidth=1)
            ax.add_patch(circle)
        
        # 添加辐射方向箭头
        theta_arrows = np.linspace(0, 2*np.pi, 8, endpoint=False)
        for theta in theta_arrows:
            x_start = (r_outer + 0.5) * np.cos(theta)
            y_start = (r_outer + 0.5) * np.sin(theta)
            x_end = (r_outer + 1.5) * np.cos(theta)
            y_end = (r_outer + 1.5) * np.sin(theta)
            ax.annotate('', xy=(x_end, y_end), xytext=(x_start, y_start),
                       arrowprops=dict(arrowstyle='->', color='yellow', lw=1.5, alpha=0.8))
        
        # 设置坐标轴
        ax.set_xlim(-r_outer*1.8, r_outer*1.8)
        ax.set_ylim(-r_outer*1.8, r_outer*1.8)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right', fontsize=10)
        
        # 添加标题和标签
        ax.set_xlabel('x (Schwarzschild半径)')
        ax.set_ylabel('y (Schwarzschild半径)')
    
    def _render_spacetime_curvature(self, ax: plt.Axes):
        """渲染时空弯曲"""
        X, Y, Z = self.create_spacetime_curvature_grid(
            x_range=(-5*self.rs, 5*self.rs),
            y_range=(-5*self.rs, 5*self.rs),
            resolution=100
        )
        
        # 使用颜色映射显示曲率
        im = ax.contourf(X, Y, Z, levels=50, cmap='viridis', alpha=0.8)
        
        # 添加等高线
        contour = ax.contour(X, Y, Z, levels=20, colors='white', alpha=0.5, linewidths=0.5)
        
        # 标记事件视界
        circle_eh = plt.Circle((0, 0), self.rs, fill=False, color='red', 
                              linewidth=3, label='事件视界')
        ax.add_patch(circle_eh)
        
        # 标记光子球
        circle_ph = plt.Circle((0, 0), self.photon_sphere, fill=False, 
                             color='orange', linewidth=2, linestyle='--',
                             label='光子球')
        ax.add_patch(circle_ph)
        
        # 添加颜色条
        cbar = plt.colorbar(im, ax=ax, shrink=0.8)
        cbar.set_label('时空曲率强度', rotation=270, labelpad=20)
        
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right', fontsize=10)
        ax.set_xlabel('x (Schwarzschild半径)')
        ax.set_ylabel('y (Schwarzschild半径)')
    
    def _render_temperature_profile(self, ax: plt.Axes):
        """渲染温度分布"""
        r = np.linspace(self.params.accretion_disk_inner, 
                       self.params.accretion_disk_outer, 100)
        temperatures = self.calculate_temperature_profile(r)
        
        # 主温度曲线
        ax.plot(r, temperatures, color='red', linewidth=3, label='温度分布 T(r)')
        
        # 温度梯度 (dT/dr)
        dT_dr = np.gradient(temperatures, r)
        ax_twin = ax.twinx()
        ax_twin.plot(r, dT_dr, color='blue', linewidth=2, linestyle='--', 
                    label='温度梯度 dT/dr')
        
        # 标记关键半径
        ax.axvline(x=self.params.accretion_disk_inner, color='orange', 
                  linestyle=':', alpha=0.7, label='ISCO')
        
        # 设置标签和标题
        ax.set_xlabel('半径 r (Schwarzschild半径)')
        ax.set_ylabel('温度 T (K)', color='red')
        ax_twin.set_ylabel('温度梯度 dT/dr', color='blue')
        ax.set_title(f'吸积盘温度分布 (M={self.params.mass} M☉)')
        
        # 图例
        lines1, labels1 = ax.get_legend_handles_labels()
        lines2, labels2 = ax_twin.get_legend_handles_labels()
        ax.legend(lines1 + lines2, labels1 + labels2, loc='upper right')
        
        ax.grid(True, alpha=0.3)
        ax.tick_params(axis='y', labelcolor='red')
        ax_twin.tick_params(axis='y', labelcolor='blue')
    
    def render_photon_sphere_detail(self) -> plt.Figure:
        """渲染光子球详细视图"""
        fig = self.config.create_figure(figsize=(14, 10))
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
        
        # 子图1: 光子轨道
        ax1 = fig.add_subplot(gs[0, 0])
        self._render_photon_orbits(ax1)
        ax1.set_title('光子轨道 - 光子球', fontsize=14, pad=20)
        
        # 子图2: 稳定性分析
        ax2 = fig.add_subplot(gs[0, 1])
        self._render_orbit_stability(ax2)
        ax2.set_title('轨道稳定性分析', fontsize=14, pad=20)
        
        # 子图3: 有效势
        ax3 = fig.add_subplot(gs[1, 0])
        self._render_effective_potential(ax3)
        ax3.set_title('有效势函数', fontsize=14, pad=20)
        
        # 子图4: 临界角
        ax4 = fig.add_subplot(gs[1, 1])
        self._render_critical_angles(ax4)
        ax4.set_title('临界发射角', fontsize=14, pad=20)
        
        return fig
    
    def _render_photon_orbits(self, ax: plt.Axes):
        """渲染光子轨道"""
        # 不同初始角度的光子轨道
        initial_angles = np.linspace(0, 2*np.pi, 12)
        r_max = 5 * self.rs
        
        for i, angle in enumerate(initial_angles):
            # 光子初始位置
            x0 = r_max * np.cos(angle)
            y0 = r_max * np.sin(angle)
            
            # 模拟轨道 (简化处理)
            theta = np.linspace(angle, angle + 2*np.pi, 100)
            r_orbit = self.photon_sphere + 0.1 * self.rs * np.sin(3 * theta)
            
            x_orbit = r_orbit * np.cos(theta)
            y_orbit = r_orbit * np.sin(theta)
            
            # 只显示在光子球附近的轨道
            mask = (r_orbit >= self.photon_sphere * 0.8) & (r_orbit <= self.photon_sphere * 1.5)
            if np.any(mask):
                ax.plot(x_orbit[mask], y_orbit[mask], color=plt.cm.viridis(i/len(initial_angles)), 
                       alpha=0.7, linewidth=1)
        
        # 标记关键半径
        circle_ph = plt.Circle((0, 0), self.photon_sphere, fill=False, 
                             color='red', linewidth=3, label=f'光子球 (r={self.photon_sphere:.1f})')
        ax.add_patch(circle_ph)
        
        circle_eh = plt.Circle((0, 0), self.rs, fill=False, 
                             color='black', linewidth=2, label=f'事件视界 (r={self.rs:.1f})')
        ax.add_patch(circle_eh)
        
        ax.set_xlim(-r_max, r_max)
        ax.set_ylim(-r_max, r_max)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right', fontsize=10)
        ax.set_xlabel('x (Schwarzschild半径)')
        ax.set_ylabel('y (Schwarzschild半径)')
    
    def _render_orbit_stability(self, ax: plt.Axes):
        """渲染轨道稳定性"""
        r = np.linspace(1.5*self.rs, 5*self.rs, 100)
        
        # 有效势的二阶导数 (稳定性判据)
        d2V_dr2 = 12 * self.rs**2 / r**4 - 1/r**3
        
        # 稳定性区域
        stable = d2V_dr2 > 0
        unstable = d2V_dr2 <= 0
        
        ax.plot(r[stable], r[stable], 'g-', linewidth=3, label='稳定轨道', alpha=0.7)
        ax.plot(r[unstable], r[unstable], 'r-', linewidth=3, label='不稳定轨道', alpha=0.7)
        
        # 标记关键点
        ax.axvline(x=self.photon_sphere, color='orange', linestyle='--', 
                  linewidth=2, label=f'光子球 (r={self.photon_sphere:.1f})')
        ax.axvline(x=self.rs, color='black', linestyle=':', 
                  linewidth=2, label=f'事件视界 (r={self.rs:.1f})')
        
        ax.set_xlabel('半径 r (Schwarzschild半径)')
        ax.set_ylabel('稳定性区域')
        ax.set_title('轨道稳定性分析')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _render_effective_potential(self, ax: plt.Axes):
        """渲染有效势函数"""
        r = np.linspace(1.2*self.rs, 5*self.rs, 200)
        
        # 有效势 (简化版本)
        L = 2 * self.rs  # 角动量
        V_eff = L**2 / (2 * r**2) - self.rs / r
        
        ax.plot(r, V_eff, 'b-', linewidth=3, label='有效势 V_eff(r)')
        
        # 标记极值点
        critical_r = self.photon_sphere
        V_critical = L**2 / (2 * critical_r**2) - self.rs / critical_r
        
        ax.plot(critical_r, V_critical, 'ro', markersize=10, 
               label=f'临界点 (r={critical_r:.1f})')
        
        ax.set_xlabel('半径 r (Schwarzschild半径)')
        ax.set_ylabel('有效势 V_eff')
        ax.set_title('光子有效势函数')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def _render_critical_angles(self, ax: plt.Axes):
        """渲染临界发射角"""
        # 计算临界发射角
        angles = np.linspace(0, np.pi, 100)
        critical_angles = []
        
        for angle in angles:
            # 简化的临界角计算
            r_emit = self.photon_sphere * 2
            sin_critical = np.sqrt(self.rs / r_emit) * np.sin(angle)
            critical_angle = np.arcsin(min(sin_critical, 1.0))
            critical_angles.append(critical_angle)
        
        ax.plot(np.degrees(angles), np.degrees(critical_angles), 'r-', linewidth=3)
        ax.axhline(y=90, color='orange', linestyle='--', label='90° (垂直发射)')
        
        ax.set_xlabel('发射角 (度)')
        ax.set_ylabel('临界角度 (度)')
        ax.set_title('光子发射临界角')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    def update_parameters(self, **kwargs):
        """
        更新黑洞参数
        
        Args:
            **kwargs: 参数名和值
        """
        for key, value in kwargs.items():
            if hasattr(self.params, key):
                setattr(self.params, key, value)
                if key == 'mass':
                    self._setup_physical_constants()
    
    def get_parameters(self) -> Dict[str, Any]:
        """获取当前黑洞参数"""
        return {
            'mass': self.params.mass,
            'schwarzschild_radius': self.rs,
            'photon_sphere_radius': self.photon_sphere,
            'innermost_stable_orbit': self.params.accretion_disk_inner,
            'accretion_disk_inner': self.params.accretion_disk_inner,
            'accretion_disk_outer': self.params.accretion_disk_outer,
            'temperature': self.params.temperature,
            'spin': self.params.spin
        }


# 使用示例
if __name__ == "__main__":
    # 设置matplotlib
    from matplotlib_config import setup_matplotlib
    config = setup_matplotlib(dpi=300, figsize=(12, 9))
    
    # 创建黑洞渲染器
    renderer = BlackHoleRenderer(config)
    
    # 渲染概览图
    fig_overview = renderer.render_black_hole_overview()
    filepath_overview = config.save_figure(fig_overview, 'black_hole_overview.png')
    print(f"黑洞概览图已保存到: {filepath_overview}")
    
    # 渲染光子球详细图
    fig_photon = renderer.render_photon_sphere_detail()
    filepath_photon = config.save_figure(fig_photon, 'photon_sphere_detail.png')
    print(f"光子球详细图已保存到: {filepath_photon}")
    
    # 输出当前参数
    params = renderer.get_parameters()
    print("\n当前黑洞参数:")
    for key, value in params.items():
        print(f"  {key}: {value}")