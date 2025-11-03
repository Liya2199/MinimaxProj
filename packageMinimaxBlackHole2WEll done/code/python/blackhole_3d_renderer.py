#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞3D可视化渲染器
基于matplotlib的3D黑洞、光线轨迹和空间弯曲可视化
支持交互式控制和立体视觉效果
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.colors as mcolors
from matplotlib import cm
import math
import json
import os

class BlackHole3DRenderer:
    """黑洞3D可视化渲染器"""
    
    def __init__(self, figsize=(12, 10)):
        """
        初始化3D渲染器
        
        参数:
            figsize: 图像大小 (宽度, 高度)
        """
        self.fig = None
        self.ax = None
        self.current_params = {
            'mass': 1.0,
            'rotation': 30,
            'elevation': 20,
            'photon_sphere': 1.5,
            'time_steps': 100,
            'ray_count': 50,
            'accretion_disk_inner': 2.0,
            'accretion_disk_outer': 5.0
        }
        
        # 物理常数
        self.G = 6.67430e-11  # 引力常数
        self.c = 299792458    # 光速
        self.schwarzschild_radius = 2 * self.G / (self.c**2)  # 史瓦西半径
        
        # 初始化图形
        self._setup_figure(figsize)
        
    def _setup_figure(self, figsize):
        """设置图形窗口和控件"""
        self.fig = plt.figure(figsize=figsize)
        
        # 创建主3D轴
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.ax.set_title('黑洞3D可视化 - 重力透镜效应', fontsize=14, fontweight='bold')
        
        # 设置3D坐标轴
        self.ax.set_xlim([-10, 10])
        self.ax.set_ylim([-10, 10])
        self.ax.set_zlim([-10, 10])
        self.ax.set_xlabel('X (史瓦西半径单位)')
        self.ax.set_ylabel('Y (史瓦西半径单位)')
        self.ax.set_zlabel('Z (史瓦西半径单位)')
        
        # 添加颜色条位置
        plt.subplots_adjust(bottom=0.25, left=0.1, right=0.9, top=0.9)
        
        # 添加控件
        self._setup_controls()
        
    def _setup_controls(self):
        """设置交互控件"""
        # 质量滑块
        ax_mass = plt.axes([0.15, 0.15, 0.3, 0.03])
        self.slider_mass = Slider(ax_mass, '质量', 0.1, 5.0, 
                                 valinit=self.current_params['mass'])
        
        # 光线数量滑块
        ax_rays = plt.axes([0.15, 0.10, 0.3, 0.03])
        self.slider_rays = Slider(ax_rays, '光线数量', 10, 100, 
                                 valinit=self.current_params['ray_count'], 
                                 valstep=5)
        
        # 时间步长滑块
        ax_time = plt.axes([0.55, 0.15, 0.3, 0.03])
        self.slider_time = Slider(ax_time, '时间步长', 50, 200, 
                                 valinit=self.current_params['time_steps'])
        
        # 更新按钮
        ax_update = plt.axes([0.55, 0.10, 0.1, 0.03])
        self.btn_update = Button(ax_update, '更新渲染')
        
        # 保存按钮
        ax_save = plt.axes([0.70, 0.10, 0.1, 0.03])
        self.btn_save = Button(ax_save, '保存图像')
        
        # 连接事件
        self.slider_mass.on_changed(self._update_params)
        self.slider_rays.on_changed(self._update_params)
        self.slider_time.on_changed(self._update_params)
        self.btn_update.on_clicked(self._update_visualization)
        self.btn_save.on_clicked(self._save_visualization)
        
    def _update_params(self, val):
        """更新参数"""
        self.current_params['mass'] = self.slider_mass.val
        self.current_params['ray_count'] = int(self.slider_rays.val)
        self.current_params['time_steps'] = int(self.slider_time.val)
        
    def _update_visualization(self, event):
        """更新可视化"""
        self.render_black_hole()
        
    def _save_visualization(self, event):
        """保存可视化结果"""
        filename = f"blackhole_3d_{self.current_params['mass']:.1f}Msun.png"
        self.fig.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"图像已保存为: {filename}")
        
    def render_black_hole(self):
        """渲染黑洞3D可视化"""
        # 清除当前图形
        self.ax.clear()
        
        # 重新设置坐标轴
        self.ax.set_xlim([-10, 10])
        self.ax.set_ylim([-10, 10])
        self.ax.set_zlim([-10, 10])
        self.ax.set_xlabel('X (史瓦西半径单位)')
        self.ax.set_ylabel('Y (史瓦西半径单位)')
        self.ax.set_zlabel('Z (史瓦西半径单位)')
        
        mass = self.current_params['mass']
        
        # 1. 渲染事件视界
        self._render_event_horizon(mass)
        
        # 2. 渲染吸积盘
        self._render_accretion_disk(mass)
        
        # 3. 渲染光线轨迹
        self._render_light_rays(mass)
        
        # 4. 渲染空间网格弯曲
        self._render_space_curvature(mass)
        
        # 5. 渲染引力透镜效应
        self._render_gravitational_lensing(mass)
        
        # 6. 渲染光子球
        self._render_photon_sphere(mass)
        
        # 设置视角
        self.ax.view_init(elev=self.current_params['elevation'], 
                         azim=self.current_params['rotation'])
        
        plt.draw()
        
    def _render_event_horizon(self, mass):
        """渲染事件视界"""
        r_s = 2 * mass  # 史瓦西半径（无量纲化）
        
        # 创建球面网格
        phi = np.linspace(0, 2*np.pi, 50)
        theta = np.linspace(0, np.pi, 25)
        Phi, Theta = np.meshgrid(phi, theta)
        
        # 球面坐标
        X = r_s * np.sin(Theta) * np.cos(Phi)
        Y = r_s * np.sin(Theta) * np.sin(Phi)
        Z = r_s * np.cos(Theta)
        
        # 绘制事件视界（黑色球体）
        self.ax.plot_surface(X, Y, Z, color='black', alpha=0.8, 
                           linewidth=0, antialiased=True)
        
    def _render_accretion_disk(self, mass):
        """渲染吸积盘"""
        r_in = self.current_params['accretion_disk_inner']
        r_out = self.current_params['accretion_disk_outer']
        
        # 内盘（高温，蓝色）
        self._create_disk_sector(r_in, r_out, color='cyan', alpha=0.3)
        
        # 外盘（低温，红色）
        self._create_disk_sector(r_out, r_out*1.5, color='red', alpha=0.2)
        
    def _create_disk_sector(self, r_inner, r_outer, color, alpha):
        """创建盘状结构"""
        # 简化的盘状结构（z=0平面上的环）
        theta_disk = np.linspace(0, 2*np.pi, 100)
        
        # 内外半径
        x_outer = r_outer * np.cos(theta_disk)
        y_outer = r_outer * np.sin(theta_disk)
        x_inner = r_inner * np.cos(theta_disk)
        y_inner = r_inner * np.sin(theta_disk)
        
        # 绘制盘状结构
        for i in range(len(theta_disk)-1):
            # 创建四边形面片
            vertices = [
                [x_inner[i], y_inner[i], 0],
                [x_outer[i], y_outer[i], 0],
                [x_outer[i+1], y_outer[i+1], 0],
                [x_inner[i+1], y_inner[i+1], 0]
            ]
            
            poly = Poly3DCollection([vertices], alpha=alpha, 
                                  facecolors=color, edgecolors=color)
            self.ax.add_collection3d(poly)
            
    def _render_light_rays(self, mass):
        """渲染光线轨迹"""
        num_rays = self.current_params['ray_count']
        time_steps = self.current_params['time_steps']
        
        colors = cm.plasma(np.linspace(0, 1, num_rays))
        
        for i in range(num_rays):
            # 初始光线位置（围绕黑洞的圆轨道）
            r0 = 3.0 * mass
            angle = 2 * np.pi * i / num_rays
            x0 = r0 * np.cos(angle)
            y0 = r0 * np.sin(angle)
            z0 = 0
            
            # 计算光线轨迹
            trajectory = self._calculate_light_trajectory([x0, y0, z0], time_steps)
            
            if trajectory is not None:
                x, y, z = trajectory.T
                
                # 只绘制未被黑洞吞噬的光线
                r_min = np.sqrt(x**2 + y**2 + z**2)
                if np.min(r_min) > 2 * mass:  # 大于事件视界
                    # 渐变颜色表示时间演化
                    self.ax.plot(x, y, z, color=colors[i], alpha=0.7, 
                               linewidth=1.5, label=f'光线 {i+1}' if i == 0 else "")
                
    def _calculate_light_trajectory(self, initial_pos, time_steps):
        """计算光线在黑洞引力场中的轨迹"""
        try:
            # 简化的光线追踪（使用有效势能方法）
            x, y, z = initial_pos
            
            trajectory = np.zeros((time_steps, 3))
            dt = 0.01
            
            for t in range(time_steps):
                # 当前径向距离
                r = np.sqrt(x**2 + y**2 + z**2)
                
                # 如果光线进入事件视界，停止计算
                if r <= 2 * self.current_params['mass']:
                    return None
                
                # 引力加速度（简化）
                a = -self.current_params['mass'] * np.array([x, y, z]) / (r**3)
                
                # 更新位置（欧拉法）
                x += 0
                y += 0
                z += 0
                
                # 更精确的轨迹计算
                if r > 0:
                    # 使用牛顿近似
                    v_factor = min(0.1, 1.0/r**2)  # 防止数值爆炸
                    x += a[0] * v_factor * dt
                    y += a[1] * v_factor * dt
                    z += a[2] * v_factor * dt
                
                trajectory[t] = [x, y, z]
            
            return trajectory
            
        except:
            return None
            
    def _render_space_curvature(self, mass):
        """渲染空间弯曲网格"""
        # 创建空间网格
        x_grid = np.linspace(-8, 8, 15)
        y_grid = np.linspace(-8, 8, 15)
        z_grid = np.linspace(-8, 8, 15)
        
        X, Y, Z = np.meshgrid(x_grid, y_grid, z_grid)
        
        # 计算空间弯曲（距离中心的引力效应）
        R = np.sqrt(X**2 + Y**2 + Z**2)
        
        # 避免除零
        R = np.where(R < 0.1, 0.1, R)
        
        # 空间弯曲因子（引力场强度）
        curvature = mass / R**2
        
        # 只显示较强的弯曲区域
        mask = curvature > 0.01
        
        # 绘制空间弯曲强度
        colors = curvature[mask]
        positions = np.column_stack([X[mask], Y[mask], Z[mask]])
        
        if len(positions) > 0:
            self.ax.scatter(positions[:, 0], positions[:, 1], positions[:, 2],
                          c=colors, cmap='viridis', s=20, alpha=0.6)
            
    def _render_gravitational_lensing(self, mass):
        """渲染引力透镜效应"""
        # 创建多个光源来演示引力透镜
        light_sources = [
            [-5, 0, 3],
            [5, 0, 3],
            [0, -5, 3],
            [0, 5, 3]
        ]
        
        for source in light_sources:
            # 从光源到观察者的光线
            self._trace_lens_ray(source, mass)
            
    def _trace_lens_ray(self, source, mass):
        """追踪透镜光线"""
        # 简化的引力透镜光线追踪
        steps = 50
        path = np.zeros((steps, 3))
        
        # 起点（光源）
        path[0] = source
        
        # 终点（远场观察点）
        target = [source[0], source[1], -10]
        
        for i in range(1, steps):
            t = i / (steps - 1)
            # 线性插值路径
            current = [
                source[0] + t * (target[0] - source[0]),
                source[1] + t * (target[1] - source[1]),
                source[2] + t * (target[2] - source[2])
            ]
            
            # 计算黑洞引力对光线的偏折
            r = np.sqrt(current[0]**2 + current[1]**2 + current[2]**2)
            if r > 2 * mass:  # 在事件视界外
                deflection = mass / (r**2) * 0.1  # 偏折强度
                current[0] += deflection * current[0] / r
                current[1] += deflection * current[1] / r
                current[2] += deflection * current[2] / r
                
            path[i] = current
            
        # 绘制光线轨迹
        self.ax.plot(path[:, 0], path[:, 1], path[:, 2], 
                    'yellow', alpha=0.5, linewidth=1, linestyle='--')
        
    def _render_photon_sphere(self, mass):
        """渲染光子球"""
        r_ph = 1.5 * mass  # 光子球半径
        
        # 创建光子球环
        theta_ph = np.linspace(0, 2*np.pi, 100)
        x_ph = r_ph * np.cos(theta_ph)
        y_ph = r_ph * np.sin(theta_ph)
        z_ph = np.zeros_like(x_ph)
        
        # 绘制光子球
        self.ax.plot(x_ph, y_ph, z_ph, 'gold', linewidth=3, alpha=0.8,
                    label='光子球')
        
        # 添加光子球标注
        self.ax.text(0, 0, r_ph + 1, f'光子球\nr = {r_ph:.1f} Rs', 
                    fontsize=10, ha='center')
        
    def set_view_angle(self, elevation, azimuth):
        """设置观察角度"""
        self.current_params['elevation'] = elevation
        self.current_params['rotation'] = azimuth
        self.ax.view_init(elev=elevation, azim=azimuth)
        plt.draw()
        
    def export_parameters(self, filename):
        """导出当前参数到JSON文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.current_params, f, ensure_ascii=False, indent=2)
        print(f"参数已导出到: {filename}")
        
    def import_parameters(self, filename):
        """从JSON文件导入参数"""
        with open(filename, 'r', encoding='utf-8') as f:
            params = json.load(f)
        self.current_params.update(params)
        print(f"参数已从 {filename} 导入")
        
    def create_stereo_view(self):
        """创建立体视图"""
        fig_stereo = plt.figure(figsize=(15, 6))
        
        # 左眼视图
        ax_left = fig_stereo.add_subplot(121, projection='3d')
        self._copy_axes_content(ax_left, offset=-0.1)
        ax_left.view_init(elev=20, azim=30)
        ax_left.set_title('左眼视角 (立体效果)', fontsize=12)
        
        # 右眼视图
        ax_right = fig_stereo.add_subplot(122, projection='3d')
        self._copy_axes_content(ax_right, offset=0.1)
        ax_right.view_init(elev=20, azim=30)
        ax_right.set_title('右眼视角 (立体效果)', fontsize=12)
        
        plt.tight_layout()
        return fig_stereo
        
    def _copy_axes_content(self, target_ax, offset=0):
        """复制当前轴的内容到目标轴（带偏移）"""
        # 这是一个简化版本，实际实现需要复制所有的绘制对象
        target_ax.set_xlim([-10+offset, 10+offset])
        target_ax.set_ylim([-10+offset, 10+offset])
        target_ax.set_zlim([-10+offset, 10+offset])
        
    def run_interactive(self):
        """运行交互式可视化"""
        self.render_black_hole()
        plt.show()


def create_demo_scene():
    """创建演示场景"""
    print("正在创建黑洞3D可视化...")
    
    # 创建渲染器
    renderer = BlackHole3DRenderer(figsize=(14, 10))
    
    # 运行交互式可视化
    renderer.run_interactive()
    
    return renderer


if __name__ == "__main__":
    # 运行演示
    demo_renderer = create_demo_scene()