#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
导出功能模块
支持多种格式的3D可视化导出和报告生成
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from matplotlib.patches import Circle, Ellipse
import json
import csv
import os
from datetime import datetime
from typing import Dict, List, Optional, Union, Tuple
import base64
from io import BytesIO

class ExportManager:
    """导出管理器"""
    
    def __init__(self, renderer, output_dir="exports"):
        """
        初始化导出管理器
        
        参数:
            renderer: 3D渲染器对象
            output_dir: 输出目录
        """
        self.renderer = renderer
        self.output_dir = output_dir
        
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        # 导出格式支持
        self.supported_formats = {
            'image': ['png', 'jpg', 'jpeg', 'svg', 'pdf', 'eps'],
            'animation': ['gif', 'mp4', 'avi'],
            'data': ['json', 'csv', 'txt'],
            'report': ['html', 'md', 'pdf']
        }
        
        # 模板文件
        self.templates = {
            'html_report': self._get_html_template(),
            'markdown_report': self._get_markdown_template(),
            'csv_data': self._get_csv_template()
        }
        
    def export_image(self, filename=None, format='png', dpi=300, 
                    quality=95, transparent=False):
        """
        导出图像
        
        参数:
            filename: 文件名（不含扩展名）
            format: 图像格式
            dpi: 分辨率
            quality: 质量（0-100）
            transparent: 是否透明背景
        """
        if format not in self.supported_formats['image']:
            raise ValueError(f"不支持的图像格式: {format}")
            
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"blackhole_3d_{timestamp}"
            
        filepath = os.path.join(self.output_dir, f"{filename}.{format}")
        
        # 保存图像
        save_kwargs = {
            'format': format,
            'dpi': dpi,
            'transparent': transparent,
            'bbox_inches': 'tight'
        }
        
        # 只有JPEG格式支持quality参数
        if format.lower() in ['jpg', 'jpeg']:
            save_kwargs['quality'] = quality
            
        self.renderer.fig.savefig(filepath, **save_kwargs)
        
        print(f"图像已导出: {filepath}")
        return filepath
        
    def export_animation(self, filename=None, format='gif', duration=10, 
                        fps=20, quality=85):
        """
        导出动画
        
        参数:
            filename: 文件名（不含扩展名）
            format: 动画格式 ('gif', 'mp4', 'avi')
            duration: 动画时长（秒）
            fps: 帧率
            quality: 质量（0-100）
        """
        if format not in self.supported_formats['animation']:
            raise ValueError(f"不支持的动画格式: {format}")
            
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"blackhole_animation_{timestamp}"
            
        filepath = os.path.join(self.output_dir, f"{filename}.{format}")
        
        # 创建动画
        frames = duration * fps
        anim = self._create_animation(frames, fps)
        
        if format == 'gif':
            anim.save(filepath, writer='pillow', fps=fps, quality=quality)
        elif format in ['mp4', 'avi']:
            anim.save(filepath, writer='ffmpeg', fps=fps, bitrate=quality*1000)
            
        print(f"动画已导出: {filepath}")
        return filepath
        
    def _create_animation(self, frames, fps):
        """创建动画对象"""
        def animate(frame):
            # 旋转角度
            angle = frame * 360 / frames
            self.renderer.ax.view_init(elev=20, azim=angle)
            
            # 可选：动态调整参数
            if frame % (frames // 4) == 0:
                # 周期性变化某些参数
                pass
                
            return []
            
        anim = animation.FuncAnimation(
            self.renderer.fig, animate, frames=frames, 
            interval=1000/fps, blit=False, repeat=True
        )
        
        return anim
        
    def export_data(self, filename=None, format='json', include_trajectories=True):
        """
        导出数据
        
        参数:
            filename: 文件名（不含扩展名）
            format: 数据格式 ('json', 'csv', 'txt')
            include_trajectories: 是否包含轨迹数据
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"blackhole_data_{timestamp}"
            
        filepath = os.path.join(self.output_dir, f"{filename}.{format}")
        
        if format == 'json':
            self._export_json(filepath, include_trajectories)
        elif format == 'csv':
            self._export_csv(filepath, include_trajectories)
        elif format == 'txt':
            self._export_txt(filepath)
        else:
            raise ValueError(f"不支持的数据格式: {format}")
            
        print(f"数据已导出: {filepath}")
        return filepath
        
    def _export_json(self, filepath, include_trajectories):
        """导出JSON格式数据"""
        data = {
            'metadata': {
                'export_time': datetime.now().isoformat(),
                'renderer_version': '1.0',
                'parameters': self.renderer.current_params.copy()
            },
            'physics_data': self._calculate_physics_data(),
            'visualization_data': {
                'event_horizon': self._get_event_horizon_data(),
                'photon_sphere': self._get_photon_sphere_data(),
                'accretion_disk': self._get_accretion_disk_data()
            }
        }
        
        if include_trajectories:
            data['light_rays'] = self._get_light_ray_trajectories()
            
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
    def _export_csv(self, filepath, include_trajectories):
        """导出CSV格式数据"""
        # 基本参数数据
        basic_data = [
            ['参数', '值', '单位'],
            ['质量', self.renderer.current_params['mass'], '太阳质量'],
            ['史瓦西半径', 2*self.renderer.current_params['mass'], '史瓦西半径单位'],
            ['光子球半径', 1.5*self.renderer.current_params['mass'], '史瓦西半径单位'],
            ['光线数量', self.renderer.current_params['ray_count'], '条'],
            ['时间步长', self.renderer.current_params['time_steps'], '步']
        ]
        
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # 写入基本数据
            writer.writerows(basic_data)
            writer.writerow([])  # 空行
            
            # 如果包含轨迹数据，添加轨迹信息
            if include_trajectories:
                writer.writerow(['光线轨迹数据'])
                writer.writerow(['光线ID', '状态', '偏折角', '碰撞参数'])
                
                # 这里应该包含实际的光线追踪数据
                # 由于简化，这里使用示例数据
                for i in range(min(self.renderer.current_params['ray_count'], 10)):
                    writer.writerow([i+1, '逃逸', f'{np.random.uniform(1, 10):.2f}°', f'{np.random.uniform(2, 5):.2f}'])
                    
    def _export_txt(self, filepath):
        """导出文本格式报告"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("黑洞3D可视化数据报告\n")
            f.write("="*50 + "\n\n")
            
            # 基本信息
            f.write(f"导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"当前参数:\n")
            for key, value in self.renderer.current_params.items():
                f.write(f"  {key}: {value}\n")
            f.write("\n")
            
            # 物理计算结果
            f.write("物理计算结果:\n")
            physics_data = self._calculate_physics_data()
            for key, value in physics_data.items():
                f.write(f"  {key}: {value}\n")
                
    def _calculate_physics_data(self):
        """计算物理数据"""
        mass = self.renderer.current_params['mass']
        return {
            'mass_msun': mass,
            'schwarzschild_radius': 2 * mass,
            'photon_sphere_radius': 1.5 * mass,
            'isco_radius': 3 * mass,
            'event_horizon_surface_area': 16 * np.pi * mass**2,
            'gravitational_binding_energy': 0.057 * mass * 9e16,  # J
        }
        
    def _get_event_horizon_data(self):
        """获取事件视界数据"""
        r_s = 2 * self.renderer.current_params['mass']
        phi = np.linspace(0, 2*np.pi, 100)
        theta = np.linspace(0, np.pi, 50)
        
        return {
            'radius': r_s,
            'surface_points': len(phi) * len(theta),
            'coordinates': 'spherical'
        }
        
    def _get_photon_sphere_data(self):
        """获取光子球数据"""
        r_ph = 1.5 * self.renderer.current_params['mass']
        return {
            'radius': r_ph,
            'stability': 'marginally stable',
            'orbital_frequency': np.sqrt(self.G * mass / r_ph**3) if hasattr(self, 'G') else 'N/A'
        }
        
    def _get_accretion_disk_data(self):
        """获取吸积盘数据"""
        inner = self.renderer.current_params.get('accretion_disk_inner', 2.0)
        outer = self.renderer.current_params.get('accretion_disk_outer', 5.0)
        
        return {
            'inner_radius': inner,
            'outer_radius': outer,
            'thickness': 0.1,
            'temperature_range': '10^4 - 10^7 K'
        }
        
    def _get_light_ray_trajectories(self):
        """获取光线轨迹数据（模拟）"""
        trajectories = []
        
        for i in range(min(self.renderer.current_params['ray_count'], 20)):
            # 模拟轨迹数据
            trajectory = {
                'ray_id': i+1,
                'initial_position': [3*np.cos(2*np.pi*i/20), 3*np.sin(2*np.pi*i/20), 0],
                'final_position': [np.random.uniform(-8, 8), np.random.uniform(-8, 8), np.random.uniform(-2, 2)],
                'captured': np.random.choice([True, False], p=[0.3, 0.7]),
                'deflection_angle': np.random.uniform(0, 180),
                'impact_parameter': np.random.uniform(1, 5)
            }
            trajectories.append(trajectory)
            
        return trajectories
        
    def export_comprehensive_report(self, filename=None, include_images=True, 
                                  include_animations=False, include_data=True):
        """
        导出综合报告
        
        参数:
            filename: 报告文件名
            include_images: 是否包含图像
            include_animations: 是否包含动画
            include_data: 是否包含数据
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"blackhole_report_{timestamp}"
            
        # 生成报告内容
        report_content = self._generate_report_content(
            include_images, include_animations, include_data
        )
        
        # 保存报告
        report_path = os.path.join(self.output_dir, f"{filename}.html")
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report_content)
            
        print(f"综合报告已导出: {report_path}")
        return report_path
        
    def _generate_report_content(self, include_images, include_animations, include_data):
        """生成报告内容"""
        html_template = self.templates['html_report']
        
        # 替换模板变量
        content = html_template.format(
            title="黑洞3D可视化报告",
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            parameters=json.dumps(self.renderer.current_params, indent=2),
            physics_data=json.dumps(self._calculate_physics_data(), indent=2),
            has_images='true' if include_images else 'false',
            has_animations='true' if include_animations else 'false',
            has_data='true' if include_data else 'false'
        )
        
        return content
        
    def _get_html_template(self):
        """获取HTML报告模板"""
        return """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #2c3e50; text-align: center; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #34495e; border-left: 4px solid #3498db; padding-left: 15px; }}
        .metadata {{ background-color: #ecf0f1; padding: 15px; border-radius: 5px; margin: 20px 0; }}
        .parameters, .physics {{ background-color: #f8f9fa; padding: 20px; border-radius: 5px; margin: 20px 0; }}
        pre {{ background-color: #2c3e50; color: #ecf0f1; padding: 15px; border-radius: 5px; overflow-x: auto; }}
        .section {{ margin: 30px 0; }}
        .export-info {{ background-color: #d5f4e6; padding: 15px; border-radius: 5px; margin: 20px 0; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{title}</h1>
        
        <div class="metadata">
            <h2>报告信息</h2>
            <p><strong>生成时间:</strong> {timestamp}</p>
            <p><strong>生成工具:</strong> 黑洞3D可视化渲染器 v1.0</p>
        </div>
        
        <div class="export-info">
            <h2>导出内容</h2>
            <ul>
                <li>图像: {has_images}</li>
                <li>动画: {has_animations}</li>
                <li>数据: {has_data}</li>
            </ul>
        </div>
        
        <div class="section">
            <h2>当前参数</h2>
            <div class="parameters">
                <pre>{parameters}</pre>
            </div>
        </div>
        
        <div class="section">
            <h2>物理计算结果</h2>
            <div class="physics">
                <pre>{physics_data}</pre>
            </div>
        </div>
        
        <div class="section">
            <h2>可视化说明</h2>
            <p>本报告展示了黑洞的3D可视化结果，包括：</p>
            <ul>
                <li><strong>事件视界:</strong> 黑洞的边界，任何物质和光线都无法逃脱</li>
                <li><strong>吸积盘:</strong> 围绕黑洞旋转的高温物质盘</li>
                <li><strong>光线轨迹:</strong> 展示引力透镜效应的光线弯曲</li>
                <li><strong>空间弯曲:</strong> 黑洞周围的时空弯曲效应</li>
                <li><strong>光子球:</strong> 光线可以稳定绕行的区域</li>
            </ul>
        </div>
        
        <div class="section">
            <h2>科学背景</h2>
            <p>黑洞是爱因斯坦广义相对论预言的天体，具有极强的引力场。光线在黑洞附近会因引力透镜效应而弯曲，
            这种效应已经在观测中得到证实。本可视化工具基于广义相对论的理论框架，
            展示了黑洞周围的时空几何结构及其对光线传播的影响。</p>
        </div>
    </div>
</body>
</html>
        """
        
    def _get_markdown_template(self):
        """获取Markdown报告模板"""
        return """# 黑洞3D可视化报告

**生成时间**: {timestamp}
**生成工具**: 黑洞3D可视化渲染器 v1.0

## 参数配置

```json
{parameters}
```

## 物理计算结果

```json
{physics_data}
```

## 可视化说明

本报告展示了黑洞的3D可视化结果。

### 主要组件

- **事件视界**: 黑洞的边界
- **吸积盘**: 围绕黑洞的高温物质盘
- **光线轨迹**: 展示引力透镜效应
- **空间弯曲**: 时空几何结构
- **光子球**: 稳定光子轨道

### 科学背景

黑洞是广义相对论预言的天体，具有极强的引力场。
        """
        
    def _get_csv_template(self):
        """获取CSV数据模板"""
        return "参数,值,单位\n"
        
    def batch_export(self, formats=['png', 'json', 'html'], include_animations=True):
        """
        批量导出
        
        参数:
            formats: 导出格式列表
            include_animations: 是否包含动画
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        exported_files = []
        
        # 导出静态图像
        if 'png' in formats:
            img_file = self.export_image(f"blackhole_{timestamp}", format='png')
            exported_files.append(img_file)
            
        if 'svg' in formats:
            img_file = self.export_image(f"blackhole_{timestamp}", format='svg')
            exported_files.append(img_file)
            
        # 导出数据
        if 'json' in formats:
            data_file = self.export_data(f"blackhole_data_{timestamp}", format='json')
            exported_files.append(data_file)
            
        if 'csv' in formats:
            csv_file = self.export_data(f"blackhole_data_{timestamp}", format='csv')
            exported_files.append(csv_file)
            
        # 导出报告
        if 'html' in formats:
            report_file = self.export_comprehensive_report(f"blackhole_report_{timestamp}")
            exported_files.append(report_file)
            
        # 导出动画
        if include_animations:
            anim_file = self.export_animation(f"blackhole_anim_{timestamp}", format='gif')
            exported_files.append(anim_file)
            
        print(f"\n批量导出完成！共导出 {len(exported_files)} 个文件:")
        for file in exported_files:
            print(f"  - {file}")
            
        return exported_files
        
    def create_presentation_slides(self, num_slides=10):
        """
        创建演示幻灯片
        
        参数:
            num_slides: 幻灯片数量
        """
        slides_dir = os.path.join(self.output_dir, "presentation")
        os.makedirs(slides_dir, exist_ok=True)
        
        slide_files = []
        
        for i in range(num_slides):
            # 创建不同的视角
            angle = 360 * i / num_slides
            
            # 临时调整视角
            original_view = (self.renderer.ax.elev, self.renderer.ax.azim)
            self.renderer.ax.view_init(elev=20, azim=angle)
            
            # 导出幻灯片
            slide_file = os.path.join(slides_dir, f"slide_{i+1:02d}.png")
            self.renderer.fig.savefig(slide_file, dpi=300, bbox_inches='tight')
            slide_files.append(slide_file)
            
            # 恢复原始视角
            self.renderer.ax.view_init(elev=original_view[0], azim=original_view[1])
            
        print(f"演示幻灯片已创建: {len(slide_files)} 个文件")
        return slide_files


def test_export_manager():
    """测试导出管理器"""
    print("测试导出管理器...")
    
    # 导入必要的模块
    from blackhole_3d_renderer import BlackHole3DRenderer
    
    # 创建渲染器和导出管理器
    renderer = BlackHole3DRenderer(figsize=(12, 10))
    renderer.render_black_hole()
    
    export_manager = ExportManager(renderer, output_dir="test_exports")
    
    # 测试各种导出功能
    print("\n1. 测试图像导出...")
    img_file = export_manager.export_image("test_blackhole", format='png')
    
    print("\n2. 测试数据导出...")
    data_file = export_manager.export_data("test_data", format='json')
    
    print("\n3. 测试综合报告...")
    report_file = export_manager.export_comprehensive_report("test_report")
    
    print("\n4. 测试批量导出...")
    batch_files = export_manager.batch_export(formats=['png', 'json', 'html'], include_animations=False)
    
    print("\n5. 测试演示幻灯片...")
    slide_files = export_manager.create_presentation_slides(num_slides=5)
    
    return export_manager


if __name__ == "__main__":
    test_export_manager()