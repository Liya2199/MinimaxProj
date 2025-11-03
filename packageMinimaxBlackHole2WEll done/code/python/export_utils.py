"""
导出功能模块
支持将动画和静态图像导出为多种格式
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from typing import List, Dict, Any, Optional
import json
from datetime import datetime

from ray_tracer import RayTrajectory
from animation_renderer import RayAnimationRenderer
from config import Config

class ExportManager:
    """导出管理器"""
    
    def __init__(self, config: Config = None):
        """初始化导出管理器"""
        self.config = config or Config()
        self.renderer = RayAnimationRenderer(config)
    
    def export_animation_gif(self, trajectories: List[RayTrajectory], 
                           filename: str, fps: int = None, 
                           duration: float = None) -> bool:
        """导出为GIF动画"""
        try:
            # 使用渲染器创建并保存动画
            return self.renderer.save_animation(
                filename, trajectories, fps, duration, 'gif'
            )
        except Exception as e:
            print(f"导出GIF时出错: {e}")
            return False
    
    def export_animation_mp4(self, trajectories: List[RayTrajectory], 
                           filename: str, fps: int = None, 
                           duration: float = None) -> bool:
        """导出为MP4动画"""
        try:
            return self.renderer.save_animation(
                filename, trajectories, fps, duration, 'mp4'
            )
        except Exception as e:
            print(f"导出MP4时出错: {e}")
            return False
    
    def export_animation_avi(self, trajectories: List[RayTrajectory], 
                           filename: str, fps: int = None, 
                           duration: float = None) -> bool:
        """导出为AVI动画"""
        try:
            return self.renderer.save_animation(
                filename, trajectories, fps, duration, 'avi'
            )
        except Exception as e:
            print(f"导出AVI时出错: {e}")
            return False
    
    def export_static_image(self, trajectories: List[RayTrajectory], 
                          filename: str, dpi: int = 300, 
                          format_type: str = 'png') -> bool:
        """导出静态图像"""
        try:
            # 准备数据
            self.renderer.prepare_ray_data(trajectories)
            
            # 创建静态图
            self.renderer.setup_figure()
            self.renderer.draw_black_hole()
            
            # 绘制所有轨迹
            for ray_data in self.renderer.rays_data:
                positions = ray_data['positions']
                ray_type = ray_data['type']
                
                if len(positions) > 1:
                    color = self.renderer.get_trail_color(ray_type)
                    
                    # 绘制轨迹
                    self.renderer.ax.plot(
                        positions[:, 0], positions[:, 1], 
                        color=color, linewidth=self.config.LINE_WIDTH, 
                        alpha=self.config.TRAIL_OPACITY
                    )
                    
                    # 标记起点和终点
                    start_pos = positions[0]
                    end_pos = positions[-1]
                    self.renderer.ax.scatter(
                        start_pos[0], start_pos[1], 
                        s=20, color=color, marker='o', zorder=5
                    )
                    self.renderer.ax.scatter(
                        end_pos[0], end_pos[1], 
                        s=20, color=color, marker='s', zorder=5
                    )
            
            # 添加图例
            legend_elements = []
            for ray_type, color in [
                (RayType.WEAK_DEFLECTION, self.config.RAY_COLORS['weak_deflection']),
                (RayType.STRONG_DEFLECTION, self.config.RAY_COLORS['strong_deflection']),
                (RayType.CAPTURED, self.config.RAY_COLORS['captured']),
                (RayType.ESCAPED, self.config.RAY_COLORS['escaped'])
            ]:
                legend_elements.append(
                    plt.Line2D([0], [0], color=color, label=ray_type.value)
                )
            
            self.renderer.ax.legend(
                handles=legend_elements, loc='upper right',
                facecolor='black', edgecolor='white', labelcolor='white'
            )
            
            self.renderer.ax.set_title(
                '黑洞光线轨迹', color='white', fontsize=16
            )
            
            # 保存图像
            plt.tight_layout()
            plt.savefig(filename, dpi=dpi, bbox_inches='tight', 
                       facecolor='black', edgecolor='none')
            plt.close()
            
            print(f"静态图像已保存到 {filename}")
            return True
            
        except Exception as e:
            print(f"导出静态图像时出错: {e}")
            return False
    
    def export_data_json(self, trajectories: List[RayTrajectory], 
                        filename: str) -> bool:
        """导出轨迹数据为JSON格式"""
        try:
            data = {
                'export_time': datetime.now().isoformat(),
                'config': {
                    'schwarzschild_radius': self.config.SCHWARZSCHILD_RADIUS,
                    'mass': self.config.MASS,
                    'c': self.config.C
                },
                'trajectories': []
            }
            
            for i, trajectory in enumerate(trajectories):
                traj_data = {
                    'id': i,
                    'ray_type': trajectory.ray_type.value,
                    'start_position': trajectory.start_position.tolist(),
                    'start_direction': trajectory.start_direction.tolist(),
                    'total_time': trajectory.total_time,
                    'total_distance': trajectory.total_distance,
                    'is_finite': trajectory.is_finite,
                    'points': []
                }
                
                for state in trajectory.states:
                    point_data = {
                        'position': state.position.tolist(),
                        'velocity': state.velocity.tolist(),
                        'acceleration': state.acceleration.tolist(),
                        'time': state.time
                    }
                    traj_data['points'].append(point_data)
                
                data['trajectories'].append(traj_data)
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"轨迹数据已导出到 {filename}")
            return True
            
        except Exception as e:
            print(f"导出JSON数据时出错: {e}")
            return False
    
    def export_analysis_report(self, trajectories: List[RayTrajectory], 
                             filename: str) -> bool:
        """导出分析报告"""
        try:
            # 计算统计数据
            stats = self._calculate_statistics(trajectories)
            
            # 生成报告内容
            report = f"""
# 黑洞光线轨迹分析报告

## 基本信息
- 导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 史瓦西半径: {self.config.SCHWARZSCHILD_RADIUS}
- 黑洞质量: {self.config.MASS}
- 光速: {self.config.C}

## 轨迹统计
- 总光线数量: {stats['total_rays']}
- 平均轨迹长度: {stats['avg_traj_length']:.2f} 点
- 总数据点: {stats['total_points']}

## 光线类型分布
"""
            
            for ray_type, count in stats['ray_types'].items():
                percentage = (count / stats['total_rays']) * 100
                report += f"- {ray_type}: {count} 条 ({percentage:.1f}%)\n"
            
            report += f"""
## 分类标准
- 弱偏转: 撞击参数 > 5 R_s
- 强偏转: 撞击参数在临界值和5 R_s之间
- 捕获: 撞击参数 < 临界值
- 逃逸: 超出边界半径的光线

## 物理说明
本分析基于广义相对论的史瓦西黑洞模型，光线在引力场中的传播遵循测地线方程。
临界撞击参数约为 3√3 R_s / 2，其中 R_s 为史瓦西半径。
"""
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
            
            print(f"分析报告已保存到 {filename}")
            return True
            
        except Exception as e:
            print(f"导出分析报告时出错: {e}")
            return False
    
    def _calculate_statistics(self, trajectories: List[RayTrajectory]) -> Dict[str, Any]:
        """计算统计数据"""
        if not trajectories:
            return {}
        
        stats = {
            'total_rays': len(trajectories),
            'ray_types': {},
            'total_points': 0,
            'avg_traj_length': 0,
            'avg_total_time': 0,
            'avg_total_distance': 0
        }
        
        total_length = 0
        total_time = 0
        total_distance = 0
        
        for trajectory in trajectories:
            ray_type = trajectory.ray_type.value
            if ray_type not in stats['ray_types']:
                stats['ray_types'][ray_type] = 0
            stats['ray_types'][ray_type] += 1
            
            stats['total_points'] += len(trajectory.states)
            total_length += len(trajectory.states)
            total_time += trajectory.total_time
            total_distance += trajectory.total_distance
        
        if len(trajectories) > 0:
            stats['avg_traj_length'] = total_length / len(trajectories)
            stats['avg_total_time'] = total_time / len(trajectories)
            stats['avg_total_distance'] = total_distance / len(trajectories)
        
        return stats
    
    def batch_export(self, trajectories: List[RayTrajectory], 
                    base_filename: str, export_formats: List[str] = None,
                    fps: int = None, duration: float = None) -> Dict[str, bool]:
        """批量导出多种格式"""
        if export_formats is None:
            export_formats = ['gif', 'png', 'json', 'md']
        
        results = {}
        base_path = os.path.splitext(base_filename)[0]
        
        # 导出动画
        if 'gif' in export_formats:
            gif_filename = f"{base_path}.gif"
            results['gif'] = self.export_animation_gif(trajectories, gif_filename, fps, duration)
        
        if 'mp4' in export_formats:
            mp4_filename = f"{base_path}.mp4"
            results['mp4'] = self.export_animation_mp4(trajectories, mp4_filename, fps, duration)
        
        # 导出静态图像
        if 'png' in export_formats:
            png_filename = f"{base_path}.png"
            results['png'] = self.export_static_image(trajectories, png_filename)
        
        # 导出数据
        if 'json' in export_formats:
            json_filename = f"{base_path}_data.json"
            results['json'] = self.export_data_json(trajectories, json_filename)
        
        # 导出报告
        if 'md' in export_formats:
            md_filename = f"{base_path}_report.md"
            results['md'] = self.export_analysis_report(trajectories, md_filename)
        
        return results

# 确保导入所需模块
from ray_tracer import RayType