"""
核心可视化接口
提供统一的API接口，整合所有黑洞可视化功能
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Optional, Any, Union
from pathlib import Path
import json
import warnings

# 导入自定义模块
from matplotlib_config import MatplotlibConfig, setup_matplotlib
from black_hole_renderer import BlackHoleRenderer, BlackHoleParams, ColorScheme
from color_schemes import ColorSchemes, ScientificColormaps


class BlackHoleVisualization:
    """黑洞可视化主类"""
    
    def __init__(self, 
                 config: Optional[MatplotlibConfig] = None,
                 scheme_name: str = 'black_hole_deep_space',
                 auto_setup: bool = True):
        """
        初始化黑洞可视化系统
        
        Args:
            config: matplotlib配置对象，如果为None则自动创建
            scheme_name: 色彩方案名称
            auto_setup: 是否自动设置配置
        """
        # 初始化matplotlib配置
        if config is None and auto_setup:
            self.config = setup_matplotlib(
                dpi=300, 
                figsize=(12, 9),
                main_font='DejaVu Sans',
                math_font='stix',
                font_size=12
            )
        else:
            self.config = config or MatplotlibConfig()
        
        # 初始化色彩方案
        self.color_schemes = ColorSchemes()
        self.colormaps = ScientificColormaps()
        
        # 初始化黑洞渲染器
        self.renderer = BlackHoleRenderer(self.config)
        
        # 设置色彩方案
        self.scheme_name = scheme_name
        self._apply_color_scheme()
        
        # 输出配置
        self.output_dir = self.config.output_dir
        
        print(f"黑洞可视化系统已初始化")
        print(f"色彩方案: {self.scheme_name}")
        print(f"输出目录: {self.output_dir}")
    
    def _apply_color_scheme(self):
        """应用色彩方案"""
        try:
            self.scheme = self.color_schemes.get_scheme(self.scheme_name)
        except ValueError:
            warnings.warn(f"色彩方案 '{self.scheme_name}' 不存在，使用默认方案")
            self.scheme_name = 'black_hole_deep_space'
            self.scheme = self.color_schemes.get_scheme(self.scheme_name)
    
    def create_comprehensive_visualization(self, 
                                         mass: float = 1.0,
                                         save_output: bool = True,
                                         filename_prefix: str = "blackhole") -> Dict[str, str]:
        """
        创建综合黑洞可视化
        
        Args:
            mass: 黑洞质量 (太阳质量为单位)
            save_output: 是否保存输出
            filename_prefix: 文件名前缀
            
        Returns:
            包含生成文件路径的字典
        """
        # 更新黑洞参数
        self.renderer.update_parameters(mass=mass)
        
        # 创建多个视图
        visualizations = {}
        
        # 1. 概览图
        print("生成黑洞概览图...")
        fig_overview = self.renderer.render_black_hole_overview()
        self._apply_scheme_to_figure(fig_overview)
        
        if save_output:
            filepath = self.config.save_figure(fig_overview, f"{filename_prefix}_overview.png")
            visualizations['overview'] = filepath
            print(f"概览图已保存: {filepath}")
        else:
            visualizations['overview'] = fig_overview
        
        # 2. 光子球详细图
        print("生成光子球详细图...")
        fig_photon = self.renderer.render_photon_sphere_detail()
        self._apply_scheme_to_figure(fig_photon)
        
        if save_output:
            filepath = self.config.save_figure(fig_photon, f"{filename_prefix}_photon_sphere.png")
            visualizations['photon_sphere'] = filepath
            print(f"光子球图已保存: {filepath}")
        else:
            visualizations['photon_sphere'] = fig_photon
        
        # 3. 三维视角图
        print("生成三维视角图...")
        fig_3d = self._create_3d_view()
        if save_output:
            filepath = self.config.save_figure(fig_3d, f"{filename_prefix}_3d_view.png")
            visualizations['3d_view'] = filepath
            print(f"3D视图已保存: {filepath}")
        else:
            visualizations['3d_view'] = fig_3d
        
        # 4. 时间演化图
        print("生成时间演化图...")
        fig_evolution = self._create_time_evolution()
        if save_output:
            filepath = self.config.save_figure(fig_evolution, f"{filename_prefix}_evolution.png")
            visualizations['evolution'] = filepath
            print(f"时间演化图已保存: {filepath}")
        else:
            visualizations['evolution'] = fig_evolution
        
        return visualizations
    
    def _create_3d_view(self) -> plt.Figure:
        """创建三维视图"""
        from mpl_toolkits.mplot3d import Axes3D
        
        fig = plt.figure(figsize=(16, 12))
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)
        
        # 子图1: 3D事件视界
        ax1 = fig.add_subplot(gs[0, 0], projection='3d')
        self._render_3d_event_horizon(ax1)
        ax1.set_title('3D事件视界', fontsize=14, pad=20)
        
        # 子图2: 3D吸积盘
        ax2 = fig.add_subplot(gs[0, 1], projection='3d')
        self._render_3d_accretion_disk(ax2)
        ax2.set_title('3D吸积盘', fontsize=14, pad=20)
        
        # 子图3: 光子轨道3D
        ax3 = fig.add_subplot(gs[1, 0], projection='3d')
        self._render_3d_photon_orbits(ax3)
        ax3.set_title('3D光子轨道', fontsize=14, pad=20)
        
        # 子图4: 时空弯曲3D
        ax4 = fig.add_subplot(gs[1, 1], projection='3d')
        self._render_3d_spacetime_curvature(ax4)
        ax4.set_title('3D时空弯曲', fontsize=14, pad=20)
        
        return fig
    
    def _render_3d_event_horizon(self, ax):
        """渲染3D事件视界"""
        # 创建球面坐标
        u = np.linspace(0, 2 * np.pi, 50)
        v = np.linspace(0, np.pi, 50)
        U, V = np.meshgrid(u, v)
        
        # 事件视界球面
        X = self.renderer.rs * np.sin(V) * np.cos(U)
        Y = self.renderer.rs * np.sin(V) * np.sin(U)
        Z = self.renderer.rs * np.cos(V)
        
        # 绘制事件视界
        ax.plot_surface(X, Y, Z, color='black', alpha=0.8, edgecolor='gray')
        
        # 标记轴
        axis_length = self.renderer.rs * 1.5
        ax.quiver(0, 0, 0, axis_length, 0, 0, color='red', arrow_length_ratio=0.1, alpha=0.7)
        ax.quiver(0, 0, 0, 0, axis_length, 0, color='green', arrow_length_ratio=0.1, alpha=0.7)
        ax.quiver(0, 0, 0, 0, 0, axis_length, color='blue', arrow_length_ratio=0.1, alpha=0.7)
        
        # 设置坐标轴
        ax.set_xlim([-axis_length, axis_length])
        ax.set_ylim([-axis_length, axis_length])
        ax.set_zlim([-axis_length, axis_length])
        ax.set_xlabel('X (rs)')
        ax.set_ylabel('Y (rs)')
        ax.set_zlabel('Z (rs)')
        ax.set_box_aspect([1,1,1])
    
    def _render_3d_accretion_disk(self, ax):
        """渲染3D吸积盘"""
        # 创建吸积盘的厚度变化
        r_values = np.linspace(self.renderer.params.accretion_disk_inner, 
                              self.renderer.params.accretion_disk_outer, 30)
        
        for r in r_values:
            # 计算厚度 (简化模型)
            thickness = 0.1 * r**0.5
            
            # 创建环
            theta = np.linspace(0, 2*np.pi, 50)
            x_upper = r * np.cos(theta)
            y_upper = r * np.sin(theta)
            z_upper = np.full_like(x_upper, thickness)
            x_lower = x_upper
            y_lower = y_upper
            z_lower = np.full_like(x_lower, -thickness)
            
            # 设置颜色 (温度随半径变化)
            temp_ratio = (r - self.renderer.params.accretion_disk_inner) / \
                        (self.renderer.params.accretion_disk_outer - self.renderer.params.accretion_disk_inner)
            color = plt.cm.plasma(temp_ratio)
            
            # 绘制上下表面
            ax.plot(x_upper, y_upper, z_upper, color=color, alpha=0.8)
            ax.plot(x_lower, y_lower, z_lower, color=color, alpha=0.8)
            
            # 绘制侧面
            for i in range(len(theta)-1):
                ax.plot([x_upper[i], x_lower[i]], [y_upper[i], y_lower[i]], 
                       [z_upper[i], z_lower[i]], color=color, alpha=0.6)
        
        # 绘制事件视界
        u = np.linspace(0, 2*np.pi, 50)
        v = np.linspace(0, np.pi, 25)
        U, V = np.meshgrid(u, v)
        X = self.renderer.rs * np.sin(V) * np.cos(U)
        Y = self.renderer.rs * np.sin(V) * np.sin(U)
        Z = self.renderer.rs * np.cos(V)
        ax.plot_surface(X, Y, Z, color='black', alpha=0.9)
        
        # 设置坐标轴
        max_r = self.renderer.params.accretion_disk_outer * 1.2
        ax.set_xlim([-max_r, max_r])
        ax.set_ylim([-max_r, max_r])
        ax.set_zlim([-max_r*0.5, max_r*0.5])
        ax.set_xlabel('X (rs)')
        ax.set_ylabel('Y (rs)')
        ax.set_zlabel('Z (rs)')
        ax.set_box_aspect([1,1,0.5])
    
    def _render_3d_photon_orbits(self, ax):
        """渲染3D光子轨道"""
        # 生成多条光子轨道
        n_orbits = 5
        for i in range(n_orbits):
            # 初始角度
            phi0 = 2 * np.pi * i / n_orbits
            inclination = np.pi / 4  # 倾角
            
            # 轨道参数
            r0 = self.renderer.photon_sphere * 1.5
            theta = np.linspace(0, 4*np.pi, 200)
            
            # 轨道方程 (螺旋形)
            r = r0 * (1 + 0.1 * np.sin(theta))
            phi = phi0 + theta * np.cos(inclination)
            z = r * np.sin(inclination) * np.sin(theta * 0.5)
            
            x = r * np.cos(phi)
            y = r * np.sin(phi)
            
            # 绘制轨道
            color = plt.cm.viridis(i / n_orbits)
            ax.plot(x, y, z, color=color, linewidth=2, alpha=0.8, label=f'轨道 {i+1}')
        
        # 绘制事件视界
        u = np.linspace(0, 2*np.pi, 30)
        v = np.linspace(0, np.pi, 15)
        U, V = np.meshgrid(u, v)
        X = self.renderer.rs * np.sin(V) * np.cos(U)
        Y = self.renderer.rs * np.sin(V) * np.sin(U)
        Z = self.renderer.rs * np.cos(V)
        ax.plot_surface(X, Y, Z, color='black', alpha=0.7)
        
        # 标记光子球
        theta_sphere = np.linspace(0, 2*np.pi, 50)
        x_sphere = self.renderer.photon_sphere * np.cos(theta_sphere)
        y_sphere = self.renderer.photon_sphere * np.sin(theta_sphere)
        z_sphere = np.zeros_like(x_sphere)
        ax.plot(x_sphere, y_sphere, z_sphere, 'r-', linewidth=3, label='光子球')
        
        ax.set_xlim([-3, 3])
        ax.set_ylim([-3, 3])
        ax.set_zlim([-2, 2])
        ax.set_xlabel('X (rs)')
        ax.set_ylabel('Y (rs)')
        ax.set_zlabel('Z (rs)')
        ax.legend()
        ax.set_box_aspect([1,1,0.7])
    
    def _render_3d_spacetime_curvature(self, ax):
        """渲染3D时空弯曲"""
        # 创建3D网格
        x = np.linspace(-3, 3, 20)
        y = np.linspace(-3, 3, 20)
        X, Y = np.meshgrid(x, y)
        
        # 计算曲率
        r = np.sqrt(X**2 + Y**2)
        r_avoid_zero = np.maximum(r, 0.1)
        curvature = 48 * self.renderer.rs**2 / r_avoid_zero**6
        
        # 3D表面
        Z = curvature / np.max(curvature) * 2  # 缩放到合适的Z值
        
        # 绘制曲面
        surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
        
        # 添加等高线
        ax.contour(X, Y, Z, levels=10, colors='white', alpha=0.5, linewidths=0.5)
        
        # 标记事件视界 - 使用3D线替代Circle
        theta = np.linspace(0, 2*np.pi, 50)
        x_eh = self.renderer.rs * np.cos(theta)
        y_eh = self.renderer.rs * np.sin(theta)
        z_eh = np.ones_like(x_eh) * (Z.max() * 0.1)  # 在曲面附近
        ax.plot(x_eh, y_eh, z_eh, 'r-', linewidth=3, label='事件视界')
        
        ax.set_xlim([-3, 3])
        ax.set_ylim([-3, 3])
        ax.set_zlim([0, 2])
        ax.set_xlabel('X (rs)')
        ax.set_ylabel('Y (rs)')
        ax.set_zlabel('曲率强度')
        ax.set_title('3D时空弯曲')
        ax.legend()
        ax.set_box_aspect([1,1,0.7])
    
    def _create_time_evolution(self) -> plt.Figure:
        """创建时间演化图"""
        fig = plt.figure(figsize=(16, 10))
        gs = fig.add_gridspec(2, 3, hspace=0.4, wspace=0.3)
        
        # 时间序列参数
        time_steps = np.linspace(0, 10, 50)
        
        # 子图1: 质量演化
        ax1 = fig.add_subplot(gs[0, 0])
        self._plot_mass_evolution(ax1, time_steps)
        ax1.set_title('黑洞质量演化', fontsize=14)
        
        # 子图2: 吸积率演化
        ax2 = fig.add_subplot(gs[0, 1])
        self._plot_accretion_rate_evolution(ax2, time_steps)
        ax2.set_title('吸积率演化', fontsize=14)
        
        # 子图3: 温度演化
        ax3 = fig.add_subplot(gs[0, 2])
        self._plot_temperature_evolution(ax3, time_steps)
        ax3.set_title('吸积盘温度演化', fontsize=14)
        
        # 子图4: 事件视界半径演化
        ax4 = fig.add_subplot(gs[1, 0])
        self._plot_horizon_evolution(ax4, time_steps)
        ax4.set_title('事件视界半径演化', fontsize=14)
        
        # 子图5: 光子球位置演化
        ax5 = fig.add_subplot(gs[1, 1])
        self._plot_photon_sphere_evolution(ax5, time_steps)
        ax5.set_title('光子球位置演化', fontsize=14)
        
        # 子图6: 总能量演化
        ax6 = fig.add_subplot(gs[1, 2])
        self._plot_energy_evolution(ax6, time_steps)
        ax6.set_title('总能量演化', fontsize=14)
        
        return fig
    
    def _plot_mass_evolution(self, ax, time_steps):
        """绘制质量演化"""
        # 简化的质量演化模型
        initial_mass = self.renderer.params.mass
        mass_loss_rate = 0.01
        
        masses = initial_mass * np.exp(-mass_loss_rate * time_steps)
        ax.plot(time_steps, masses, 'b-', linewidth=3, label='质量')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('质量 (M☉)')
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    def _plot_accretion_rate_evolution(self, ax, time_steps):
        """绘制吸积率演化"""
        # 模拟吸积率变化
        base_rate = 0.1
        accretion_rate = base_rate * (1 + 0.5 * np.sin(0.5 * time_steps) * np.exp(-0.1 * time_steps))
        
        ax.plot(time_steps, accretion_rate, 'g-', linewidth=3, label='吸积率')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('吸积率 (M☉/单位时间)')
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    def _plot_temperature_evolution(self, ax, time_steps):
        """绘制温度演化"""
        # 温度与质量和吸积率的关系
        mass = self.renderer.params.mass * np.exp(-0.01 * time_steps)
        accretion_rate = 0.1 * (1 + 0.5 * np.sin(0.5 * time_steps))
        
        # T ~ (M * accretion_rate)^(1/4) * (1/r)^(3/4)
        r = 5  # 固定半径
        temperature = (mass * accretion_rate)**(1/4) * (1/r)**(3/4) * 1e6  # 缩放
        
        ax.plot(time_steps, temperature, 'r-', linewidth=3, label='温度')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('温度 (K)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_yscale('log')
    
    def _plot_horizon_evolution(self, ax, time_steps):
        """绘制事件视界演化"""
        # 事件视界与质量成正比
        mass = self.renderer.params.mass * np.exp(-0.01 * time_steps)
        horizons = 2 * 9.74e-3 * mass  # Schwarzschild半径
        
        ax.plot(time_steps, horizons, 'k-', linewidth=3, label='事件视界')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('事件视界半径 (km)')
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    def _plot_photon_sphere_evolution(self, ax, time_steps):
        """绘制光子球演化"""
        # 光子球与事件视界成比例
        mass = self.renderer.params.mass * np.exp(-0.01 * time_steps)
        horizons = 2 * 9.74e-3 * mass
        photon_spheres = 1.5 * horizons
        
        ax.plot(time_steps, photon_spheres, 'orange', linewidth=3, label='光子球')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('光子球半径 (km)')
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    def _plot_energy_evolution(self, ax, time_steps):
        """绘制能量演化"""
        # 总能量 (简化模型)
        mass = self.renderer.params.mass * np.exp(-0.01 * time_steps)
        accretion_rate = 0.1 * (1 + 0.5 * np.sin(0.5 * time_steps))
        
        # E ~ M*c^2 + accretion_energy
        rest_energy = mass * 1e50  # 简化
        accretion_energy = accretion_rate * time_steps * 1e48
        total_energy = rest_energy + accretion_energy
        
        ax.plot(time_steps, total_energy, 'purple', linewidth=3, label='总能量')
        ax.set_xlabel('时间 (任意单位)')
        ax.set_ylabel('能量 (任意单位)')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_yscale('log')
    
    def _apply_scheme_to_figure(self, fig):
        """将色彩方案应用到图形"""
        self.color_schemes.apply_scheme_to_figure(fig, self.scheme_name)
    
    def create_comparison_plot(self, 
                             masses: List[float],
                             save_output: bool = True) -> Dict[str, str]:
        """
        创建不同质量黑洞的比较图
        
        Args:
            masses: 质量列表
            save_output: 是否保存输出
            
        Returns:
            生成文件的路径字典
        """
        n_masses = len(masses)
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle(f'不同质量黑洞比较 (质量: {[f"{m:.1f}" for m in masses]} M☉)', 
                    fontsize=16, fontweight='bold')
        
        # 存储不同质量的结果
        results = {
            'mass': masses,
            'horizon_radius': [],
            'photon_sphere': [],
            'temperature_inner': [],
            'temperature_outer': []
        }
        
        for mass in masses:
            # 临时更新参数
            old_mass = self.renderer.params.mass
            self.renderer.update_parameters(mass=mass)
            
            results['horizon_radius'].append(self.renderer.rs)
            results['photon_sphere'].append(self.renderer.photon_sphere)
            
            # 温度
            r_inner = self.renderer.params.accretion_disk_inner
            r_outer = self.renderer.params.accretion_disk_outer
            temp_inner = self.renderer.calculate_temperature_profile([r_inner])[0]
            temp_outer = self.renderer.calculate_temperature_profile([r_outer])[0]
            
            results['temperature_inner'].append(temp_inner)
            results['temperature_outer'].append(temp_outer)
            
            # 恢复原参数
            self.renderer.update_parameters(mass=old_mass)
        
        # 绘制比较图
        # 1. 半径比较
        ax1 = axes[0, 0]
        ax1.plot(masses, results['horizon_radius'], 'k-', linewidth=3, label='事件视界')
        ax1.plot(masses, results['photon_sphere'], 'orange', linewidth=3, label='光子球')
        ax1.set_xlabel('质量 (M☉)')
        ax1.set_ylabel('半径 (km)')
        ax1.set_title('黑洞半径与质量关系')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. 温度比较
        ax2 = axes[0, 1]
        ax2.semilogy(masses, results['temperature_inner'], 'r-', linewidth=3, label='内盘温度')
        ax2.semilogy(masses, results['temperature_outer'], 'b-', linewidth=3, label='外盘温度')
        ax2.set_xlabel('质量 (M☉)')
        ax2.set_ylabel('温度 (K)')
        ax2.set_title('吸积盘温度与质量关系')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # 3. 质量-半径比例
        ax3 = axes[1, 0]
        ratios = np.array(results['photon_sphere']) / np.array(results['horizon_radius'])
        ax3.plot(masses, ratios, 'green', linewidth=3, marker='o')
        ax3.set_xlabel('质量 (M☉)')
        ax3.set_ylabel('光子球/事件视界比例')
        ax3.set_title('光子球与事件视界半径比例')
        ax3.grid(True, alpha=0.3)
        
        # 4. 能量输出
        ax4 = axes[1, 1]
        # 简化的能量输出估计
        power = np.array(masses) * 1e38  # 任意单位
        ax4.semilogy(masses, power, 'purple', linewidth=3, marker='s')
        ax4.set_xlabel('质量 (M☉)')
        ax4.set_ylabel('能量输出 (任意单位)')
        ax4.set_title('黑洞能量输出')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        results_dict = {}
        if save_output:
            filepath = self.config.save_figure(fig, 'black_hole_comparison.png')
            results_dict['comparison'] = filepath
            print(f"比较图已保存: {filepath}")
        else:
            results_dict['comparison'] = fig
        
        return results_dict
    
    def export_parameters(self, filename: str = "black_hole_parameters.json"):
        """
        导出当前黑洞参数
        
        Args:
            filename: 输出文件名
        """
        params = {
            'black_hole_params': self.renderer.get_parameters(),
            'color_scheme': {
                'name': self.scheme_name,
                'description': self.scheme.description,
                'primary_colors': self.scheme.primary_colors,
                'accent_colors': self.scheme.accent_colors
            },
            'matplotlib_config': self.config.get_config_info()
        }
        
        filepath = self.output_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(params, f, indent=2, ensure_ascii=False)
        
        print(f"参数已导出到: {filepath}")
        return str(filepath)
    
    def load_parameters(self, filename: str):
        """
        加载黑洞参数
        
        Args:
            filename: 参数文件路径
        """
        with open(filename, 'r', encoding='utf-8') as f:
            params = json.load(f)
        
        # 更新黑洞参数
        if 'black_hole_params' in params:
            bh_params = params['black_hole_params']
            self.renderer.update_parameters(**bh_params)
        
        # 更新色彩方案
        if 'color_scheme' in params:
            scheme_name = params['color_scheme']['name']
            if scheme_name in self.color_schemes.list_schemes():
                self.scheme_name = scheme_name
                self._apply_color_scheme()
        
        print(f"参数已从 {filename} 加载")
    
    def get_system_info(self) -> Dict[str, Any]:
        """获取系统信息"""
        return {
            'black_hole_params': self.renderer.get_parameters(),
            'color_scheme': {
                'name': self.scheme_name,
                'description': self.scheme.description,
                'available_schemes': self.color_schemes.list_schemes()
            },
            'matplotlib_config': self.config.get_config_info(),
            'output_directory': str(self.output_dir),
            'colormaps': {
                'black_hole': self.colormaps.black_hole_cmap().name,
                'temperature': self.colormaps.temperature_cmap().name,
                'field_strength': self.colormaps.field_strength_cmap().name,
                'spacetime_curvature': self.colormaps.spacetime_curvature_cmap().name
            }
        }


# 使用示例
if __name__ == "__main__":
    # 创建黑洞可视化系统
    vis = BlackHoleVisualization(
        config=None,
        scheme_name='black_hole_deep_space',
        auto_setup=True
    )
    
    print("=== 黑洞可视化系统示例 ===")
    print(f"系统信息: {vis.get_system_info()}")
    
    # 创建综合可视化
    print("\n生成综合黑洞可视化...")
    results = vis.create_comprehensive_visualization(
        mass=1.0,
        save_output=True,
        filename_prefix="example_blackhole"
    )
    
    print(f"\n生成的文件:")
    for key, filepath in results.items():
        print(f"  {key}: {filepath}")
    
    # 创建质量比较图
    print("\n生成质量比较图...")
    comparison_results = vis.create_comparison_plot(
        masses=[0.5, 1.0, 2.0, 5.0, 10.0],
        save_output=True
    )
    
    # 导出参数
    param_file = vis.export_parameters("example_parameters.json")
    
    print("\n示例完成！所有文件已保存到输出目录。")