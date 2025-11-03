"""
动画渲染器模块
负责将光线轨迹转换为动画帧并处理动画播放
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle
import matplotlib.patches as patches
from typing import List, Dict, Any, Optional, Tuple
import time

from ray_tracer import RayTrajectory, RayType
from config import Config

class RayAnimationRenderer:
    """光线动画渲染器"""
    
    def __init__(self, config: Config = None):
        """初始化渲染器"""
        self.config = config or Config()
        self.fig = None
        self.ax = None
        self.rays_data = []
        self.animation_obj = None
        
        # 视觉设置
        self.colors = self.config.RAY_COLORS
        self.trail_length = self.config.TRAIL_LENGTH
        self.point_size = self.config.POINT_SIZE
        self.line_width = self.config.LINE_WIDTH
        
    def setup_figure(self, figsize: Tuple[int, int] = None) -> None:
        """设置图形"""
        if figsize is None:
            figsize = (12, 10)
            
        self.fig, self.ax = plt.subplots(figsize=figsize)
        self.fig.patch.set_facecolor('black')
        self.ax.set_facecolor('black')
        
        # 设置坐标轴
        self.ax.set_xlim(-30, 30)
        self.ax.set_ylim(-30, 30)
        self.ax.set_aspect('equal')
        self.ax.grid(True, alpha=0.3, color='gray')
        self.ax.set_title('黑洞光线轨迹动画', color='white', fontsize=16, pad=20)
        
        # 隐藏坐标轴标签
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        
        # 设置颜色
        self.ax.spines['bottom'].set_color('white')
        self.ax.spines['top'].set_color('white')
        self.ax.spines['right'].set_color('white')
        self.ax.spines['left'].set_color('white')
        
    def draw_black_hole(self) -> None:
        """绘制黑洞"""
        # 事件视界
        horizon = Circle((0, 0), self.config.SCHWARZSCHILD_RADIUS, 
                        color=self.colors['horizon'], alpha=0.8)
        self.ax.add_patch(horizon)
        
        # 阴影区域（光子球）
        shadow = Circle((0, 0), 2.5 * self.config.SCHWARZSCHILD_RADIUS, 
                       fill=False, color='white', linewidth=2, alpha=0.7)
        self.ax.add_patch(shadow)
        
        # 黑洞名称
        self.ax.text(0, -2, '黑洞', color='white', ha='center', va='top', 
                    fontsize=12, weight='bold')
    
    def get_trail_color(self, ray_type: RayType) -> str:
        """根据光线类型获取轨迹颜色"""
        color_map = {
            RayType.WEAK_DEFLECTION: self.colors['weak_deflection'],
            RayType.STRONG_DEFLECTION: self.colors['strong_deflection'],
            RayType.CAPTURED: self.colors['captured'],
            RayType.ESCAPED: self.colors['escaped']
        }
        return color_map.get(ray_type, self.colors['trail'])
    
    def prepare_ray_data(self, trajectories: List[RayTrajectory]) -> None:
        """准备光线数据用于动画"""
        self.rays_data = []
        
        for trajectory in trajectories:
            # 提取位置数据
            positions = np.array([state.position for state in trajectory.states])
            times = np.array([state.time for state in trajectory.states])
            
            ray_data = {
                'positions': positions,
                'times': times,
                'type': trajectory.ray_type,
                'start_position': trajectory.start_position,
                'total_steps': len(trajectory.states)
            }
            
            self.rays_data.append(ray_data)
    
    def create_frame(self, frame_num: int) -> List:
        """创建单个动画帧"""
        artists = []
        
        # 重新绘制背景（黑洞等）
        self.ax.clear()
        self.setup_figure()
        self.draw_black_hole()
        
        for ray_data in self.rays_data:
            positions = ray_data['positions']
            times = ray_data['times']
            ray_type = ray_data['type']
            total_steps = ray_data['total_steps']
            
            if total_steps == 0:
                continue
            
            # 确定当前帧应该显示的轨迹长度
            steps_per_frame = max(1, total_steps // 100)  # 调整播放速度
            current_step = min(frame_num * steps_per_frame, total_steps - 1)
            
            if current_step < 0:
                continue
            
            # 计算轨迹段
            start_idx = max(0, current_step - self.trail_length)
            end_idx = current_step + 1
            
            trail_positions = positions[start_idx:end_idx]
            
            if len(trail_positions) > 1:
                # 绘制轨迹
                color = self.get_trail_color(ray_type)
                self.ax.plot(trail_positions[:, 0], trail_positions[:, 1], 
                           color=color, linewidth=self.line_width, alpha=self.config.TRAIL_OPACITY)
                
                # 绘制当前光点
                current_pos = positions[current_step]
                self.ax.scatter(current_pos[0], current_pos[1], 
                              s=self.point_size, color=color, zorder=5)
                
                # 添加箭头显示方向（每隔一定距离）
                if current_step % 20 == 0 and current_step > 0:
                    prev_pos = positions[max(0, current_step - 10)]
                    direction = current_pos - prev_pos
                    if np.linalg.norm(direction) > 0.1:
                        direction = direction / np.linalg.norm(direction)
                        # 绘制方向箭头
                        arrow_scale = 0.5
                        self.ax.arrow(current_pos[0], current_pos[1], 
                                    direction[0] * arrow_scale, direction[1] * arrow_scale,
                                    head_width=0.2, head_length=0.2, 
                                    fc=color, ec=color, alpha=0.7)
        
        # 添加图例
        legend_elements = [
            plt.Line2D([0], [0], color=self.colors['weak_deflection'], label='弱偏转'),
            plt.Line2D([0], [0], color=self.colors['strong_deflection'], label='强偏转'),
            plt.Line2D([0], [0], color=self.colors['captured'], label='捕获'),
            plt.Line2D([0], [0], color=self.colors['escaped'], label='逃逸')
        ]
        
        self.ax.legend(handles=legend_elements, loc='upper right', 
                      facecolor='black', edgecolor='white', 
                      labelcolor='white')
        
        # 添加帧数信息
        self.ax.text(0.02, 0.98, f'帧: {frame_num}', transform=self.ax.transAxes,
                    color='white', ha='left', va='top', 
                    bbox=dict(boxstyle='round', facecolor='black', alpha=0.7))
        
        artists.append(self.ax)
        return artists
    
    def create_animation(self, trajectories: List[RayTrajectory], 
                        fps: int = None, duration: float = None) -> animation.FuncAnimation:
        """创建动画"""
        # 设置参数
        fps = fps or self.config.DEFAULT_FPS
        duration = duration or self.config.DEFAULT_DURATION
        
        # 准备数据
        self.prepare_ray_data(trajectories)
        
        # 设置图形
        self.setup_figure()
        self.draw_black_hole()
        
        # 计算总帧数
        max_steps = max([ray['total_steps'] for ray in self.rays_data]) if self.rays_data else 100
        frames = min(max_steps, int(fps * duration))
        
        print(f"创建动画: {frames} 帧, {fps} FPS")
        
        # 创建动画
        self.animation_obj = animation.FuncAnimation(
            self.fig, self.create_frame, frames=frames,
            interval=1000/fps, blit=False, repeat=True
        )
        
        return self.animation_obj
    
    def show_animation(self, trajectories: List[RayTrajectory], 
                      fps: int = None, duration: float = None) -> None:
        """显示动画"""
        print("创建动画...")
        self.create_animation(trajectories, fps, duration)
        print("显示动画窗口...")
        plt.show()
    
    def save_animation(self, filename: str, trajectories: List[RayTrajectory],
                      fps: int = None, duration: float = None, 
                      format_type: str = 'gif') -> bool:
        """保存动画"""
        try:
            # 创建动画
            self.create_animation(trajectories, fps, duration)
            
            print(f"保存动画为 {filename}...")
            
            if format_type.lower() == 'gif':
                self.animation_obj.save(filename, writer='pillow', 
                                      fps=fps or self.config.DEFAULT_FPS)
            elif format_type.lower() == 'mp4':
                # 使用ffmpeg保存为MP4
                self.animation_obj.save(filename, writer='ffmpeg', 
                                      fps=fps or self.config.DEFAULT_FPS,
                                      bitrate=self.config.MP4_BITRATE)
            elif format_type.lower() == 'avi':
                self.animation_obj.save(filename, writer='ffmpeg', 
                                      fps=fps or self.config.DEFAULT_FPS)
            else:
                raise ValueError(f"不支持的格式: {format_type}")
            
            print(f"动画已保存到 {filename}")
            return True
            
        except Exception as e:
            print(f"保存动画时出错: {e}")
            return False
    
    def create_static_plot(self, trajectories: List[RayTrajectory], 
                          title: str = "光线轨迹静态图") -> None:
        """创建静态轨迹图"""
        self.setup_figure()
        self.draw_black_hole()
        
        for ray_data in self.rays_data:
            positions = ray_data['positions']
            ray_type = ray_data['type']
            
            if len(positions) > 1:
                color = self.get_trail_color(ray_type)
                self.ax.plot(positions[:, 0], positions[:, 1], 
                           color=color, linewidth=self.line_width, 
                           alpha=self.config.TRAIL_OPACITY, label=ray_type.value)
                
                # 标记起点和终点
                start_pos = positions[0]
                end_pos = positions[-1]
                self.ax.scatter(start_pos[0], start_pos[1], 
                              s=20, color=color, marker='o', zorder=5)
                self.ax.scatter(end_pos[0], end_pos[1], 
                              s=20, color=color, marker='s', zorder=5)
        
        self.ax.set_title(title, color='white', fontsize=16)
        
        # 添加图例
        legend_elements = [
            plt.Line2D([0], [0], marker='o', color='w', markerfacecolor='white', 
                      markersize=8, label='起点'),
            plt.Line2D([0], [0], marker='s', color='w', markerfacecolor='white', 
                      markersize=8, label='终点')
        ]
        self.ax.legend(handles=legend_elements, loc='upper right',
                      facecolor='black', edgecolor='white', labelcolor='white')
        
        plt.tight_layout()
        plt.show()
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取动画统计信息"""
        if not self.rays_data:
            return {}
        
        stats = {
            'total_rays': len(self.rays_data),
            'ray_types': {},
            'avg_traj_length': 0,
            'total_points': 0
        }
        
        total_length = 0
        total_points = 0
        
        for ray_data in self.rays_data:
            ray_type = ray_data['type'].value
            if ray_type not in stats['ray_types']:
                stats['ray_types'][ray_type] = 0
            stats['ray_types'][ray_type] += 1
            
            total_length += ray_data['total_steps']
            total_points += ray_data['total_steps']
        
        stats['avg_traj_length'] = total_length / len(self.rays_data)
        stats['total_points'] = total_points
        
        return stats