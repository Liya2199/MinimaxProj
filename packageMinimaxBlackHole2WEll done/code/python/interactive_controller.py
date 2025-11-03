#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
交互控制器模块
实现3D可视化的交互式控制和用户界面
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button, RadioButtons, CheckButtons
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from matplotlib.patches import Circle
import json
import os
from typing import Dict, List, Tuple, Optional, Callable

class InteractiveController:
    """交互式控制器"""
    
    def __init__(self, renderer, figsize=(16, 12)):
        """
        初始化交互控制器
        
        参数:
            renderer: 3D渲染器对象
            figsize: 图形大小
        """
        self.renderer = renderer
        self.fig = None
        self.main_ax = None
        self.control_panels = {}
        self.animation_obj = None
        self.is_animating = False
        
        # 控制参数
        self.params = {
            'mass': 1.0,
            'rotation_speed': 1.0,
            'zoom_level': 1.0,
            'show_light_rays': True,
            'show_accretion_disk': True,
            'show_curvature': True,
            'show_lensing': True,
            'show_photon_sphere': True,
            'ray_count': 50,
            'time_steps': 100,
            'quality_level': 'medium'
        }
        
        # 预设配置
        self.presets = {
            'sagittarius_a': {
                'mass': 4.3e6,
                'ray_count': 80,
                'time_steps': 150,
                'description': '银河系中心黑洞'
            },
            'm87': {
                'mass': 6.5e9,
                'ray_count': 100,
                'time_steps': 200,
                'description': 'M87星系中心黑洞'
            },
            'stellar_bh': {
                'mass': 10.0,
                'ray_count': 30,
                'time_steps': 80,
                'description': '恒星质量黑洞'
            },
            'educational': {
                'mass': 1.0,
                'ray_count': 40,
                'time_steps': 100,
                'description': '教学演示用'
            }
        }
        
        # 动画状态
        self.animation_state = {
            'current_frame': 0,
            'total_frames': 360,
            'auto_rotate': False,
            'auto_zoom': False
        }
        
    def create_interactive_interface(self):
        """创建交互式界面"""
        self.fig = plt.figure(figsize=(16, 12))
        
        # 主3D显示区域
        self.main_ax = self.fig.add_subplot(2, 3, (1, 4), projection='3d')
        self._setup_main_axes()
        
        # 控制面板
        self._create_control_panels()
        
        # 状态信息面板
        self._create_status_panel()
        
        # 预设选择面板
        self._create_preset_panel()
        
        # 连接事件处理器
        self._connect_events()
        
        # 初始化显示
        self.update_display()
        
    def _setup_main_axes(self):
        """设置主3D坐标轴"""
        self.main_ax.set_title('黑洞3D交互式可视化', fontsize=14, fontweight='bold')
        self.main_ax.set_xlabel('X (史瓦西半径)')
        self.main_ax.set_ylabel('Y (史瓦西半径)')
        self.main_ax.set_zlabel('Z (史瓦西半径)')
        
        # 设置初始视角
        self.main_ax.view_init(elev=20, azim=45)
        
    def _create_control_panels(self):
        """创建控制面板"""
        # 质量控制滑块
        ax_mass = plt.axes([0.65, 0.75, 0.25, 0.03])
        self.sliders['mass'] = Slider(ax_mass, '质量(M☉)', 0.1, 1000, 
                                     valinit=self.params['mass'], valstep=0.1)
        
        # 光线数量滑块
        ax_rays = plt.axes([0.65, 0.65, 0.25, 0.03])
        self.sliders['ray_count'] = Slider(ax_rays, '光线数', 10, 200, 
                                         valinit=self.params['ray_count'], valstep=10)
        
        # 时间步长滑块
        ax_steps = plt.axes([0.65, 0.55, 0.25, 0.03])
        self.sliders['time_steps'] = Slider(ax_steps, '时间步', 50, 500, 
                                          valinit=self.params['time_steps'], valstep=25)
        
        # 旋转速度滑块
        ax_rotation = plt.axes([0.65, 0.45, 0.25, 0.03])
        self.sliders['rotation_speed'] = Slider(ax_rotation, '旋转速度', 0.1, 5.0, 
                                              valinit=self.params['rotation_speed'], valstep=0.1)
        
        # 缩放级别滑块
        ax_zoom = plt.axes([0.65, 0.35, 0.25, 0.03])
        self.sliders['zoom_level'] = Slider(ax_zoom, '缩放级别', 0.1, 3.0, 
                                          valinit=self.params['zoom_level'], valstep=0.1)
        
        # 质量级别选择
        ax_quality = plt.axes([0.65, 0.25, 0.25, 0.08])
        self.radio_buttons['quality'] = RadioButtons(ax_quality, 
                                                   ['低质量', '中质量', '高质量'], 
                                                   active=1)
        
        # 显示选项复选框
        ax_checkboxes = plt.axes([0.65, 0.05, 0.25, 0.18])
        labels = ['光线轨迹', '吸积盘', '空间弯曲', '引力透镜', '光子球']
        self.check_buttons['display'] = CheckButtons(ax_checkboxes, labels, 
                                                   [self.params['show_light_rays'],
                                                    self.params['show_accretion_disk'],
                                                    self.params['show_curvature'],
                                                    self.params['show_lensing'],
                                                    self.params['show_photon_sphere']])
        
    def _create_status_panel(self):
        """创建状态信息面板"""
        ax_status = plt.axes([0.1, 0.02, 0.5, 0.15])
        ax_status.axis('off')
        
        # 状态文本
        self.status_text = ax_status.text(0.05, 0.9, '状态: 就绪', 
                                        fontsize=10, transform=ax_status.transAxes)
        self.info_text = ax_status.text(0.05, 0.7, '', 
                                      fontsize=9, transform=ax_status.transAxes)
        
    def _create_preset_panel(self):
        """创建预设选择面板"""
        ax_preset = plt.axes([0.05, 0.6, 0.15, 0.35])
        self.radio_buttons['presets'] = RadioButtons(ax_preset, 
                                                   list(self.presets.keys()), 
                                                   active=3)
        
        # 预设描述
        ax_preset_desc = plt.axes([0.25, 0.6, 0.15, 0.35])
        ax_preset_desc.axis('off')
        self.preset_desc_text = ax_preset_desc.text(0.05, 0.9, '', 
                                                  fontsize=8, 
                                                  transform=ax_preset_desc.transAxes)
        
    def _create_control_buttons(self):
        """创建控制按钮"""
        buttons = {
            'update': {'pos': [0.92, 0.8, 0.06, 0.04], 'label': '更新'},
            'reset': {'pos': [0.92, 0.74, 0.06, 0.04], 'label': '重置'},
            'play_pause': {'pos': [0.92, 0.68, 0.06, 0.04], 'label': '播放'},
            'save_image': {'pos': [0.92, 0.62, 0.06, 0.04], 'label': '保存'},
            'export_params': {'pos': [0.92, 0.56, 0.06, 0.04], 'label': '导出'},
            'load_params': {'pos': [0.92, 0.5, 0.06, 0.04], 'label': '导入'},
            'stereo_view': {'pos': [0.92, 0.44, 0.06, 0.04], 'label': '立体'}
        }
        
        for name, config in buttons.items():
            ax_btn = plt.axes(config['pos'])
            self.buttons[name] = Button(ax_btn, config['label'])
            
    def _connect_events(self):
        """连接事件处理器"""
        # 滑块事件
        for slider_name, slider in self.sliders.items():
            slider.on_changed(self._on_slider_change)
            
        # 单选按钮事件
        for radio_name, radio in self.radio_buttons.items():
            radio.on_clicked(self._on_radio_change)
            
        # 复选框事件
        self.check_buttons['display'].on_clicked(self._on_checkbox_change)
        
        # 按钮事件
        for name, button in self.buttons.items():
            button.on_clicked(lambda event, n=name: self._on_button_click(n))
            
        # 键盘事件
        self.fig.canvas.mpl_connect('key_press_event', self._on_key_press)
        
    def _on_slider_change(self, val):
        """滑块变化处理"""
        slider_name = None
        for name, slider in self.sliders.items():
            if slider.val == val and hasattr(slider, 'valinit'):
                slider_name = name
                break
        
        if slider_name:
            self.params[slider_name] = val
            self.update_status(f"调整 {slider_name}: {val:.2f}")
            
    def _on_radio_change(self, label):
        """单选按钮变化处理"""
        if label in ['低质量', '中质量', '高质量']:
            quality_map = {'低质量': 'low', '中质量': 'medium', '高质量': 'high'}
            self.params['quality_level'] = quality_map[label]
            self.update_status(f"质量级别: {label}")
            
        elif label in self.presets:
            self._apply_preset(label)
            
    def _on_checkbox_change(self, label):
        """复选框变化处理"""
        if label == '光线轨迹':
            self.params['show_light_rays'] = not self.params['show_light_rays']
        elif label == '吸积盘':
            self.params['show_accretion_disk'] = not self.params['show_accretion_disk']
        elif label == '空间弯曲':
            self.params['show_curvature'] = not self.params['show_curvature']
        elif label == '引力透镜':
            self.params['show_lensing'] = not self.params['show_lensing']
        elif label == '光子球':
            self.params['show_photon_sphere'] = not self.params['show_photon_sphere']
            
        self.update_status(f"显示选项更新: {label}")
        
    def _on_button_click(self, button_name):
        """按钮点击处理"""
        if button_name == 'update':
            self.update_display()
        elif button_name == 'reset':
            self.reset_parameters()
        elif button_name == 'play_pause':
            self.toggle_animation()
        elif button_name == 'save_image':
            self.save_current_image()
        elif button_name == 'export_params':
            self.export_parameters()
        elif button_name == 'load_params':
            self.import_parameters()
        elif button_name == 'stereo_view':
            self.show_stereo_view()
            
    def _on_key_press(self, event):
        """键盘事件处理"""
        if event.key == ' ':
            self.toggle_animation()
        elif event.key == 'r':
            self.reset_parameters()
        elif event.key == 's':
            self.save_current_image()
        elif event.key == 'up':
            self.rotate_view(5, 0)
        elif event.key == 'down':
            self.rotate_view(-5, 0)
        elif event.key == 'left':
            self.rotate_view(0, -5)
        elif event.key == 'right':
            self.rotate_view(0, 5)
        elif event.key == '+':
            self.params['zoom_level'] = min(3.0, self.params['zoom_level'] + 0.1)
            self.update_display()
        elif event.key == '-':
            self.params['zoom_level'] = max(0.1, self.params['zoom_level'] - 0.1)
            self.update_display()
            
    def _apply_preset(self, preset_name):
        """应用预设配置"""
        if preset_name in self.presets:
            preset = self.presets[preset_name]
            self.params.update(preset)
            
            # 更新滑块
            if 'mass' in preset:
                self.sliders['mass'].set_val(preset['mass'])
            if 'ray_count' in preset:
                self.sliders['ray_count'].set_val(preset['ray_count'])
            if 'time_steps' in preset:
                self.sliders['time_steps'].set_val(preset['time_steps'])
                
            # 更新描述
            self.preset_desc_text.set_text(preset.get('description', ''))
            
            self.update_status(f"应用预设: {preset_name}")
            self.update_display()
            
    def update_display(self):
        """更新显示"""
        # 更新渲染器参数
        self.renderer.current_params.update(self.params)
        
        # 重新渲染
        self.renderer.render_black_hole()
        
        # 更新视角
        elevation = 20 * self.params['zoom_level']
        azimuth = 45 + self.animation_state['current_frame'] * self.params['rotation_speed']
        self.main_ax.view_init(elev=elevation, azim=azimuth)
        
        # 更新状态信息
        self.update_info_text()
        
        plt.draw()
        
    def update_status(self, message):
        """更新状态信息"""
        self.status_text.set_text(f'状态: {message}')
        plt.draw()
        
    def update_info_text(self):
        """更新详细信息"""
        info = f"""当前参数:
质量: {self.params['mass']:.2f} M☉
光线数: {self.params['ray_count']}
时间步: {self.params['time_steps']}
缩放: {self.params['zoom_level']:.2f}x
质量级别: {self.params['quality_level']}"""
        
        self.info_text.set_text(info)
        
    def reset_parameters(self):
        """重置参数"""
        default_params = {
            'mass': 1.0,
            'ray_count': 50,
            'time_steps': 100,
            'rotation_speed': 1.0,
            'zoom_level': 1.0,
            'show_light_rays': True,
            'show_accretion_disk': True,
            'show_curvature': True,
            'show_lensing': True,
            'show_photon_sphere': True,
            'quality_level': 'medium'
        }
        
        self.params.update(default_params)
        
        # 重置滑块
        self.sliders['mass'].set_val(default_params['mass'])
        self.sliders['ray_count'].set_val(default_params['ray_count'])
        self.sliders['time_steps'].set_val(default_params['time_steps'])
        self.sliders['rotation_speed'].set_val(default_params['rotation_speed'])
        self.sliders['zoom_level'].set_val(default_params['zoom_level'])
        
        # 重置复选框
        self.check_buttons['display'].set_active(0)
        
        self.update_status("参数已重置")
        self.update_display()
        
    def toggle_animation(self):
        """切换动画播放"""
        if not self.is_animating:
            self.start_animation()
        else:
            self.stop_animation()
            
    def start_animation(self):
        """开始动画"""
        if not self.is_animating:
            self.is_animating = True
            self.animation_state['current_frame'] = 0
            self.buttons['play_pause'].label.set_text('暂停')
            self.animate()
            
    def stop_animation(self):
        """停止动画"""
        self.is_animating = False
        self.buttons['play_pause'].label.set_text('播放')
        if self.animation_obj:
            self.animation_obj.event_source.stop()
            
    def animate(self):
        """动画函数"""
        def update_frame(frame):
            if not self.is_animating:
                return
                
            self.animation_state['current_frame'] = frame % self.animation_state['total_frames']
            
            # 自动旋转
            if self.params['rotation_speed'] > 0:
                azimuth = 45 + self.animation_state['current_frame'] * self.params['rotation_speed']
                self.main_ax.view_init(elev=20, azim=azimuth)
                
            # 自动缩放
            if self.animation_state['auto_zoom']:
                zoom_factor = 1.0 + 0.3 * np.sin(frame * 0.1)
                elevation = 20 * zoom_factor
                self.main_ax.view_init(elev=elevation)
                
            plt.draw()
            
        self.animation_obj = animation.FuncAnimation(
            self.fig, update_frame, 
            frames=self.animation_state['total_frames'],
            interval=50, repeat=True
        )
        
    def rotate_view(self, elev_change=0, azim_change=0):
        """旋转视角"""
        current_elev = self.main_ax.elev
        current_azim = self.main_ax.azim
        
        new_elev = current_elev + elev_change
        new_azim = current_azim + azim_change
        
        self.main_ax.view_init(elev=new_elev, azim=new_azim)
        plt.draw()
        
    def save_current_image(self, filename=None):
        """保存当前图像"""
        if filename is None:
            timestamp = str(int(plt.time.time()))
            filename = f"blackhole_interactive_{timestamp}.png"
            
        self.fig.savefig(filename, dpi=300, bbox_inches='tight')
        self.update_status(f"图像已保存: {filename}")
        
    def export_parameters(self, filename=None):
        """导出参数"""
        if filename is None:
            filename = "blackhole_params.json"
            
        # 添加时间戳和统计信息
        export_data = {
            'timestamp': str(plt.time.time()),
            'parameters': self.params,
            'animation_state': self.animation_state,
            'statistics': self._generate_statistics()
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
            
        self.update_status(f"参数已导出: {filename}")
        
    def import_parameters(self, filename=None):
        """导入参数"""
        if filename is None:
            filename = "blackhole_params.json"
            
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            if 'parameters' in data:
                self.params.update(data['parameters'])
                
                # 更新控件
                for param, value in data['parameters'].items():
                    if param in self.sliders:
                        self.sliders[param].set_val(value)
                        
                self.update_status(f"参数已导入: {filename}")
                self.update_display()
            else:
                self.update_status("文件格式错误")
                
        except FileNotFoundError:
            self.update_status("文件不存在")
        except Exception as e:
            self.update_status(f"导入失败: {str(e)}")
            
    def show_stereo_view(self):
        """显示立体视图"""
        # 创建立体视图
        stereo_fig = plt.figure(figsize=(15, 6))
        
        # 左眼视图
        ax_left = stereo_fig.add_subplot(121, projection='3d')
        self._copy_main_view_to_ax(ax_left, offset=-0.5)
        
        # 右眼视图
        ax_right = stereo_fig.add_subplot(122, projection='3d')
        self._copy_main_view_to_ax(ax_right, offset=0.5)
        
        plt.tight_layout()
        plt.show()
        
    def _copy_main_view_to_ax(self, target_ax, offset=0):
        """复制主视图到目标轴"""
        # 简化的复制方法
        target_ax.view_init(elev=self.main_ax.elev, azim=self.main_ax.azim)
        
    def _generate_statistics(self):
        """生成统计信息"""
        return {
            'total_frames_rendered': self.animation_state['current_frame'],
            'current_quality': self.params['quality_level'],
            'active_components': sum([
                self.params['show_light_rays'],
                self.params['show_accretion_disk'],
                self.params['show_curvature'],
                self.params['show_lensing'],
                self.params['show_photon_sphere']
            ])
        }
        
    def run_interactive(self):
        """运行交互式模式"""
        self.create_interactive_interface()
        plt.show()
        

def create_interactive_demo():
    """创建交互式演示"""
    print("创建交互式黑洞可视化...")
    
    # 导入渲染器
    from blackhole_3d_renderer import BlackHole3DRenderer
    
    # 创建渲染器和控制器
    renderer = BlackHole3DRenderer(figsize=(16, 12))
    controller = InteractiveController(renderer)
    
    # 运行交互式模式
    controller.run_interactive()
    
    return controller


if __name__ == "__main__":
    demo_controller = create_interactive_demo()