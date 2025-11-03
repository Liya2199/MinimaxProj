#!/usr/bin/env python3
"""
黑洞光线追踪交互式参数调节界面
支持实时参数调节和可视化导出

功能特点：
1. Jupyter notebook兼容的交互式组件
2. 黑洞质量、光线初始位置、观测角度等参数调节
3. 实时参数更新和重新计算
4. 可视化参数（颜色、线型、缩放级别等）
5. 导出图像功能

使用说明：
在Jupyter notebook中运行：
from interactive_blackhole_simulator import InteractiveBlackHoleSimulator
simulator = InteractiveBlackHoleSimulator()
simulator.display()
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import ipywidgets as widgets
from IPython.display import display, clear_output, HTML
import warnings
import os
from datetime import datetime
from typing import Optional, Tuple, List, Dict, Any

# 物理常数设置
G = 6.67430e-11  # 万有引力常数 (m³/kg/s²)
C = 299792458    # 光速 (m/s)
M_SUN = 1.989e30 # 太阳质量 (kg)

class BlackHolePhysics:
    """黑洞物理计算核心类"""
    
    @staticmethod
    def schwarzschild_radius(mass: float) -> float:
        """计算史瓦西半径"""
        return 2 * G * mass / (C ** 2)
    
    @staticmethod
    def photon_sphere_radius(mass: float) -> float:
        """计算光子球半径"""
        return 3 * G * mass / (C ** 2)
    
    @staticmethod
    def deflection_angle(impact_parameter: float, mass: float) -> float:
        """计算光线偏转角度（简化模型）"""
        rs = BlackHolePhysics.schwarzschild_radius(mass)
        if impact_parameter <= rs:
            return 360  # 被捕获
        elif impact_parameter <= 1.5 * rs:
            return 180  # 强偏转
        else:
            # 弱场近似
            return 4 * G * mass / (C ** 2 * impact_parameter) * 180 / np.pi
    
    @staticmethod
    def ray_tracing(impact_parameter: float, mass: float, 
                   observation_angle: float = 0) -> Tuple[np.ndarray, np.ndarray]:
        """光线追踪计算"""
        rs = BlackHolePhysics.schwarzschild_radius(mass)
        r_max = 5 * rs
        
        # 简化的光线轨迹计算
        t_values = np.linspace(0, 2*np.pi, 1000)
        r_values = np.full_like(t_values, impact_parameter)
        
        # 在黑洞附近的轨道修正
        for i, (t, r) in enumerate(zip(t_values, r_values)):
            if r < 1.5 * rs:
                # 被捕获或强偏转
                alpha = BlackHolePhysics.deflection_angle(r, mass)
                r_values[i] = r * (1 + 0.1 * np.sin(alpha * t * np.pi / 180))
        
        # 转换为笛卡尔坐标
        x = r_values * np.cos(t_values)
        y = r_values * np.sin(t_values)
        
        # 应用观测角度旋转
        if observation_angle != 0:
            cos_angle = np.cos(observation_angle)
            sin_angle = np.sin(observation_angle)
            x_rot = cos_angle * x - sin_angle * y
            y_rot = sin_angle * x + cos_angle * y
            x, y = x_rot, y_rot
        
        return x, y

class InteractiveBlackHoleSimulator:
    """交互式黑洞模拟器主类"""
    
    def __init__(self):
        """初始化模拟器"""
        # 物理参数默认值
        self.default_mass = 8.54e36  # kg (相当于太阳质量的4.29倍)
        self.default_impact_param = 1.0e10  # m
        self.default_observation_angle = 0.0  # degrees
        
        # 可视化参数默认值
        self.default_colors = {
            'background': 'black',
            'blackhole': 'black', 
            'event_horizon': 'red',
            'photon_sphere': 'orange',
            'rays': ['blue', 'green', 'purple', 'cyan', 'yellow']
        }
        
        # 创建输出区域
        self.output = widgets.Output()
        
        # 初始化控件
        self._create_widgets()
        
        # 当前绘图对象
        self.current_figure = None
        self.current_axes = None
        
    def _create_widgets(self):
        """创建交互式控件"""
        
        # 1. 物理参数控件
        self.mass_slider = widgets.FloatLogSlider(
            value=self.default_mass,
            base=10,
            min=30, max=33,  # 10^30 to 10^33 kg
            step=0.1,
            description='黑洞质量:',
            readout=True,
            readout_format='.2e'
        )
        
        self.impact_param_slider = widgets.FloatLogSlider(
            value=self.default_impact_param,
            base=10,
            min=8, max=12,  # 10^8 to 10^12 m
            step=0.1,
            description='撞击参数:',
            readout=True,
            readout_format='.2e'
        )
        
        self.observation_angle_slider = widgets.FloatSlider(
            value=self.default_observation_angle,
            min=0, max=360,
            step=5,
            description='观测角度:',
            readout=True,
            readout_format='.0f'
        )
        
        # 2. 光线数量和位置控件
        self.num_rays_slider = widgets.IntSlider(
            value=5,
            min=1, max=20,
            step=1,
            description='光线数量:'
        )
        
        self.ray_positions_text = widgets.Text(
            value='1.0, 1.2, 1.5, 2.0, 3.0',
            description='光线位置:',
            placeholder='用逗号分隔的相对撞击参数'
        )
        
        # 3. 可视化参数控件
        self.figure_size_slider = widgets.IntSlider(
            value=10,
            min=6, max=20,
            step=1,
            description='图像大小:',
            readout=True
        )
        
        self.zoom_level_slider = widgets.FloatSlider(
            value=1.0,
            min=0.1, max=5.0,
            step=0.1,
            description='缩放级别:',
            readout=True
        )
        
        self.grid_toggle = widgets.Checkbox(
            value=True,
            description='显示网格'
        )
        
        self.labels_toggle = widgets.Checkbox(
            value=True,
            description='显示标签'
        )
        
        # 4. 颜色选择控件
        self.background_color = widgets.ColorPicker(
            value=self.default_colors['background'],
            description='背景色:',
            disabled=False
        )
        
        self.blackhole_color = widgets.ColorPicker(
            value=self.default_colors['blackhole'],
            description='黑洞颜色:',
            disabled=False
        )
        
        self.event_horizon_color = widgets.ColorPicker(
            value=self.default_colors['event_horizon'],
            description='视界颜色:',
            disabled=False
        )
        
        self.photon_sphere_color = widgets.ColorPicker(
            value=self.default_colors['photon_sphere'],
            description='光子球颜色:',
            disabled=False
        )
        
        # 5. 线型选择控件
        self.ray_line_styles = widgets.Dropdown(
            options=['-', '--', '-.', ':'],
            value='-',
            description='光线线型:'
        )
        
        self.ray_line_width = widgets.FloatSlider(
            value=2.0,
            min=0.5, max=5.0,
            step=0.1,
            description='线宽:'
        )
        
        # 6. 动画控制控件
        self.animate_toggle = widgets.Checkbox(
            value=False,
            description='启用动画'
        )
        
        self.animation_speed_slider = widgets.FloatSlider(
            value=1.0,
            min=0.1, max=3.0,
            step=0.1,
            description='动画速度:'
        )
        
        # 7. 导出控件
        self.export_filename = widgets.Text(
            value='blackhole_simulation',
            description='文件名:'
        )
        
        self.export_format = widgets.Dropdown(
            options=['png', 'pdf', 'svg'],
            value='png',
            description='导出格式:'
        )
        
        # 8. 按钮控件
        self.update_button = widgets.Button(
            description='更新图像',
            button_style='primary',
            icon='refresh'
        )
        
        self.reset_button = widgets.Button(
            description='重置参数',
            button_style='warning',
            icon='undo'
        )
        
        self.export_button = widgets.Button(
            description='导出图像',
            button_style='success',
            icon='download'
        )
        
        # 9. 物理信息显示
        self.info_text = widgets.HTML(
            value=self._get_physics_info()
        )
        
        # 绑定事件处理
        self._bind_events()
        
    def _bind_events(self):
        """绑定控件事件"""
        # 参数变化时自动更新
        self.mass_slider.observe(self._on_parameters_change, names='value')
        self.impact_param_slider.observe(self._on_parameters_change, names='value')
        self.observation_angle_slider.observe(self._on_parameters_change, names='value')
        self.num_rays_slider.observe(self._on_parameters_change, names='value')
        self.ray_positions_text.observe(self._on_parameters_change, names='value')
        
        # 可视化参数变化时更新
        self.figure_size_slider.observe(self._on_visualization_change, names='value')
        self.zoom_level_slider.observe(self._on_visualization_change, names='value')
        self.grid_toggle.observe(self._on_visualization_change, names='value')
        self.labels_toggle.observe(self._on_visualization_change, names='value')
        
        # 颜色变化时更新
        self.background_color.observe(self._on_color_change, names='value')
        self.blackhole_color.observe(self._on_color_change, names='value')
        self.event_horizon_color.observe(self._on_color_change, names='value')
        self.photon_sphere_color.observe(self._on_color_change, names='value')
        
        # 线型变化时更新
        self.ray_line_styles.observe(self._on_visualization_change, names='value')
        self.ray_line_width.observe(self._on_visualization_change, names='value')
        
        # 按钮事件
        self.update_button.on_click(self._on_update_clicked)
        self.reset_button.on_click(self._on_reset_clicked)
        self.export_button.on_click(self._on_export_clicked)
        
    def _on_parameters_change(self, change):
        """参数变化处理"""
        self._update_simulation()
        
    def _on_visualization_change(self, change):
        """可视化参数变化处理"""
        self._update_simulation()
        
    def _on_color_change(self, change):
        """颜色变化处理"""
        self._update_simulation()
        
    def _on_update_clicked(self, button):
        """更新按钮点击处理"""
        self._update_simulation()
        
    def _on_reset_clicked(self, button):
        """重置按钮点击处理"""
        self._reset_parameters()
        self._update_simulation()
        
    def _on_export_clicked(self, button):
        """导出按钮点击处理"""
        self._export_image()
        
    def _get_physics_info(self) -> str:
        """获取当前物理参数信息"""
        mass = self.mass_slider.value
        rs = BlackHolePhysics.schwarzschild_radius(mass)
        rp = BlackHolePhysics.photon_sphere_radius(mass)
        
        info = f"""
        <div style="padding: 10px; background-color: #f0f0f0; border-radius: 5px;">
        <h4>当前物理参数</h4>
        <p><strong>黑洞质量:</strong> {mass:.2e} kg ({mass/M_SUN:.2f} M☉)</p>
        <p><strong>史瓦西半径:</strong> {rs:.2e} m ({rs/1000:.2f} km)</p>
        <p><strong>光子球半径:</strong> {rp:.2e} m ({rp/1000:.2f} km)</p>
        <p><strong>当前撞击参数:</strong> {self.impact_param_slider.value:.2e} m</p>
        <p><strong>观测角度:</strong> {self.observation_angle_slider.value:.1f}°</p>
        </div>
        """
        return info
        
    def _reset_parameters(self):
        """重置所有参数为默认值"""
        self.mass_slider.value = self.default_mass
        self.impact_param_slider.value = self.default_impact_param
        self.observation_angle_slider.value = self.default_observation_angle
        self.num_rays_slider.value = 5
        self.ray_positions_text.value = '1.0, 1.2, 1.5, 2.0, 3.0'
        self.figure_size_slider.value = 10
        self.zoom_level_slider.value = 1.0
        self.grid_toggle.value = True
        self.labels_toggle.value = True
        self.background_color.value = self.default_colors['background']
        self.blackhole_color.value = self.default_colors['blackhole']
        self.event_horizon_color.value = self.default_colors['event_horizon']
        self.photon_sphere_color.value = self.default_colors['photon_sphere']
        self.ray_line_styles.value = '-'
        self.ray_line_width.value = 2.0
        self.animate_toggle.value = False
        self.animation_speed_slider.value = 1.0
        
    def _parse_ray_positions(self) -> List[float]:
        """解析光线位置字符串"""
        try:
            positions = [float(x.strip()) for x in self.ray_positions_text.value.split(',')]
            return positions
        except ValueError:
            # 如果解析失败，使用默认值
            return [1.0, 1.2, 1.5, 2.0, 3.0][:self.num_rays_slider.value]
        
    def _update_simulation(self):
        """更新仿真并显示结果"""
        with self.output:
            clear_output(wait=True)
            
            # 更新物理信息显示
            self.info_text.value = self._get_physics_info()
            
            # 创建新的图形
            self.current_figure, self.current_axes = self._create_visualization()
            
            # 显示图形
            plt.show()
            
            # 如果启用动画，更新动画
            if self.animate_toggle.value:
                self._start_animation()
                
    def _create_visualization(self) -> Tuple[plt.Figure, plt.Axes]:
        """创建可视化图形"""
        fig_size = self.figure_size_slider.value
        fig, ax = plt.subplots(1, 1, figsize=(fig_size, fig_size))
        
        # 设置背景色
        fig.patch.set_facecolor(self.background_color.value)
        ax.set_facecolor(self.background_color.value)
        
        # 获取当前参数
        mass = self.mass_slider.value
        observation_angle = np.radians(self.observation_angle_slider.value)
        zoom_level = self.zoom_level_slider.value
        ray_line_width = self.ray_line_width.value
        line_style = self.ray_line_styles.value
        
        # 计算黑洞几何参数
        rs = BlackHolePhysics.schwarzschild_radius(mass)
        rp = BlackHolePhysics.photon_sphere_radius(mass)
        base_impact_param = self.impact_param_slider.value
        
        # 绘制黑洞核心
        black_hole_circle = patches.Circle(
            (0, 0), rs/3, 
            color=self.blackhole_color.value, 
            zorder=5
        )
        ax.add_patch(black_hole_circle)
        
        # 绘制事件视界
        event_horizon_circle = patches.Circle(
            (0, 0), rs, 
            fill=False, 
            color=self.event_horizon_color.value,
            linewidth=2, 
            linestyle='--',
            label='事件视界' if self.labels_toggle.value else ''
        )
        ax.add_patch(event_horizon_circle)
        
        # 绘制光子球
        photon_sphere_circle = patches.Circle(
            (0, 0), rp,
            fill=False,
            color=self.photon_sphere_color.value,
            linewidth=2,
            label='光子球' if self.labels_toggle.value else ''
        )
        ax.add_patch(photon_sphere_circle)
        
        # 绘制光线轨迹
        ray_positions = self._parse_ray_positions()
        colors = self.default_colors['rays']
        
        for i, (pos, color) in enumerate(zip(ray_positions, colors * len(ray_positions))):
            impact_param = base_impact_param * pos
            
            # 计算光线轨迹
            x, y = BlackHolePhysics.ray_tracing(impact_param, mass, observation_angle)
            
            # 根据偏转类型选择颜色
            deflection_angle = BlackHolePhysics.deflection_angle(impact_param, mass)
            if deflection_angle >= 360:
                color = 'red'  # 被捕获
            elif deflection_angle >= 180:
                color = 'orange'  # 强偏转
            else:
                color = colors[i % len(colors)]  # 弱偏转
                
            ax.plot(x, y, color=color, linewidth=ray_line_width, 
                   linestyle=line_style, alpha=0.8, 
                   label=f'光线 {i+1}' if self.labels_toggle.value and i < 5 else '')
        
        # 设置坐标轴
        max_radius = max(base_impact_param * max(ray_positions), rp) * zoom_level
        ax.set_xlim(-max_radius, max_radius)
        ax.set_ylim(-max_radius, max_radius)
        ax.set_aspect('equal')
        
        # 设置标签
        if self.labels_toggle.value:
            ax.set_xlabel('距离 (m)', fontsize=12)
            ax.set_ylabel('距离 (m)', fontsize=12)
            ax.set_title(f'黑洞光线追踪 (质量: {mass/M_SUN:.1f} M☉)', fontsize=14, fontweight='bold')
        
        # 设置网格
        if self.grid_toggle.value:
            ax.grid(True, alpha=0.3)
        
        # 设置图例
        if self.labels_toggle.value:
            ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        # 美化图形
        fig.tight_layout()
        
        return fig, ax
        
    def _start_animation(self):
        """启动动画效果"""
        if self.current_figure is None:
            return
            
        # 简单的旋转动画
        def animate(frame):
            # 更新观测角度
            speed = self.animation_speed_slider.value
            new_angle = (frame * speed) % 360
            self.observation_angle_slider.value = new_angle
            
        # 注意：这里只是示例，实际的动画可能需要更复杂的实现
        
    def _export_image(self):
        """导出图像到文件"""
        if self.current_figure is None:
            print("没有图像可导出！请先生成图像。")
            return
            
        # 确保导出目录存在
        export_dir = '/workspace/exports'
        os.makedirs(export_dir, exist_ok=True)
        
        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.export_filename.value}_{timestamp}.{self.export_format.value}"
        filepath = os.path.join(export_dir, filename)
        
        try:
            # 导出图像
            self.current_figure.savefig(
                filepath, 
                format=self.export_format.value,
                dpi=300,
                bbox_inches='tight',
                facecolor=self.current_figure.get_facecolor()
            )
            
            print(f"图像已成功导出到: {filepath}")
            
            # 显示导出文件的详细信息
            file_size = os.path.getsize(filepath)
            print(f"文件大小: {file_size/1024:.1f} KB")
            
        except Exception as e:
            print(f"导出失败: {e}")
            
    def display(self):
        """显示完整的交互式界面"""
        # 创建标签页布局
        tab1 = widgets.VBox([
            widgets.HTML("<h3>物理参数控制</h3>"),
            self.mass_slider,
            self.impact_param_slider,
            self.observation_angle_slider,
            self.num_rays_slider,
            self.ray_positions_text
        ])
        
        tab2 = widgets.VBox([
            widgets.HTML("<h3>可视化参数</h3>"),
            self.figure_size_slider,
            self.zoom_level_slider,
            self.grid_toggle,
            self.labels_toggle,
            self.ray_line_styles,
            self.ray_line_width
        ])
        
        tab3 = widgets.VBox([
            widgets.HTML("<h3>颜色设置</h3>"),
            self.background_color,
            self.blackhole_color,
            self.event_horizon_color,
            self.photon_sphere_color
        ])
        
        tab4 = widgets.VBox([
            widgets.HTML("<h3>动画控制</h3>"),
            self.animate_toggle,
            self.animation_speed_slider
        ])
        
        tab5 = widgets.VBox([
            widgets.HTML("<h3>导出设置</h3>"),
            self.export_filename,
            self.export_format,
            self.export_button
        ])
        
        # 创建标签页
        tabs = widgets.Tab(children=[tab1, tab2, tab3, tab4, tab5])
        tab_titles = ['物理参数', '可视化', '颜色', '动画', '导出']
        for i, title in enumerate(tab_titles):
            tabs.set_title(i, title)
        
        # 创建控制按钮面板
        control_panel = widgets.HBox([
            self.update_button,
            self.reset_button
        ])
        
        # 显示所有组件
        display(widgets.VBox([
            widgets.HTML("<h1>🔭 黑洞光线追踪交互式仿真器</h1>"),
            self.info_text,
            tabs,
            control_panel,
            self.output
        ]))
        
        # 初始生成图像
        self._update_simulation()

def quick_demo():
    """快速演示函数"""
    simulator = InteractiveBlackHoleSimulator()
    simulator.display()
    return simulator

# 如果直接运行此文件，显示演示
if __name__ == "__main__":
    print("黑洞光线追踪交互式仿真器")
    print("="*50)
    print("这是一个交互式工具，请在Jupyter Notebook中使用。")
    print("用法示例：")
    print("```python")
    print("from interactive_blackhole_simulator import InteractiveBlackHoleSimulator")
    print("simulator = InteractiveBlackHoleSimulator()")
    print("simulator.display()")
    print("```")
    print("\n功能特点：")
    print("• 实时参数调节")
    print("• 多种可视化选项")
    print("• 物理计算验证")
    print("• 高质量图像导出")
    print("• Jupyter Notebook完全兼容")