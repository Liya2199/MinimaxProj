#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞3D可视化主程序
整合所有模块，提供完整的3D黑洞渲染和交互功能
"""

import sys
import os
import argparse
from datetime import datetime
import numpy as np

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入所有模块
from blackhole_3d_renderer import BlackHole3DRenderer
from light_ray_tracer import LightRayTracer
from black_hole_physics import BlackHolePhysics
from interactive_controller import InteractiveController
from export_manager import ExportManager

class BlackHoleVisualizationSuite:
    """黑洞可视化套件主类"""
    
    def __init__(self):
        """初始化可视化套件"""
        self.renderer = None
        self.tracer = None
        self.physics = None
        self.controller = None
        self.exporter = None
        
        # 预定义的黑洞配置
        self.black_hole_configs = {
            'sagittarius_a': {
                'mass': 4.3e6,
                'description': '人马座A* (银河系中心黑洞)',
                'distance': '8.15 kpc',
                'characteristics': '超大质量黑洞，质量相当于430万太阳'
            },
            'm87': {
                'mass': 6.5e9,
                'description': 'M87* (室女座星系团中心黑洞)',
                'distance': '53.5 Mly',
                'characteristics': '第一个被直接成像的黑洞，质量相当于65亿太阳'
            },
            'cygnus_x1': {
                'mass': 21.2,
                'description': '天鹅座X-1 (双星系统黑洞)',
                'distance': '1.86 kpc',
                'characteristics': '第一个被确认的恒星质量黑洞'
            },
            'stellar_bh': {
                'mass': 10.0,
                'description': '典型恒星质量黑洞',
                'distance': 'variable',
                'characteristics': '恒星坍缩形成的黑洞'
            },
            'intermediate_bh': {
                'mass': 1e4,
                'description': '中等质量黑洞',
                'distance': 'galactic centers',
                'characteristics': '质量介于恒星和超大质量黑洞之间'
            },
            'supermassive_bh': {
                'mass': 1e9,
                'description': '典型超大质量黑洞',
                'distance': 'galactic centers',
                'characteristics': '存在于大多数星系中心'
            },
            'educational': {
                'mass': 1.0,
                'description': '教学演示用黑洞',
                'distance': 'theoretical',
                'characteristics': '简化的标准黑洞，用于教育演示'
            }
        }
        
    def initialize_components(self, mass=1.0):
        """初始化所有组件"""
        print(f"正在初始化组件 (质量: {mass} M☉)...")
        
        # 初始化物理计算器
        self.physics = BlackHolePhysics()
        
        # 初始化渲染器
        self.renderer = BlackHole3DRenderer(figsize=(14, 10))
        self.renderer.current_params['mass'] = mass
        
        # 初始化光线追踪器
        self.tracer = LightRayTracer(mass=mass)
        
        # 初始化导出管理器
        self.exporter = ExportManager(self.renderer)
        
        print("组件初始化完成!")
        
    def create_basic_visualization(self, mass=1.0, show=True):
        """创建基础可视化"""
        print(f"创建基础可视化 (质量: {mass} M☉)...")
        
        # 初始化组件
        self.initialize_components(mass)
        
        # 渲染基础可视化
        self.renderer.render_black_hole()
        
        if show:
            print("显示基础可视化...")
            self.renderer.run_interactive()
            
        return self.renderer
        
    def create_interactive_visualization(self, mass=1.0):
        """创建交互式可视化"""
        print(f"创建交互式可视化 (质量: {mass} M☉)...")
        
        # 初始化组件
        self.initialize_components(mass)
        
        # 创建控制器
        self.controller = InteractiveController(self.renderer)
        
        # 运行交互式模式
        self.controller.run_interactive()
        
        return self.controller
        
    def create_light_ray_analysis(self, mass=1.0, num_rays=50, ray_radius=5.0):
        """创建光线分析"""
        print(f"创建光线分析 (质量: {mass} M☉, 光线数: {num_rays})...")
        
        # 初始化组件
        self.initialize_components(mass)
        
        # 追踪光线
        rays_data = self.tracer.trace_multiple_rays(num_rays, ray_radius)
        
        # 分析结果
        self.tracer.analyze_lensing_effects(rays_data)
        
        # 可视化结果
        fig, ax = self.tracer.visualize_rays(rays_data, 
                                            save_path=f'light_rays_analysis_m{mass}.png')
        
        # 显示结果
        import matplotlib.pyplot as plt
        plt.show()
        
        return rays_data
        
    def create_physics_comparison(self):
        """创建物理参数比较"""
        print("创建物理参数比较...")
        
        # 初始化物理计算器
        self.physics = BlackHolePhysics()
        
        # 比较不同黑洞
        print("\n=== 黑洞物理参数比较 ===")
        for name, config in self.black_hole_configs.items():
            info = self.physics.get_black_hole_info(name)
            if info:
                print(f"\n{info['name']}:")
                print(f"  质量: {self.physics.format_scientific_number(info['mass_msun'])} M☉")
                print(f"  史瓦西半径: {self.physics.format_scientific_number(info['schwarzschild_radius_m']/1000)} km")
                print(f"  光子球: {self.physics.format_scientific_number(info['photon_sphere_m']/1000)} km")
                print(f"  霍金温度: {self.physics.format_scientific_number(info['hawking_temperature_k'])} K")
                
        # 创建质量尺度比较
        print("\n=== 质量尺度比较 ===")
        comparison = self.physics.create_mass_scale_comparison()
        
        for mass_msun, data in comparison.items():
            if mass_msun in [1, 10, 1000, 1e6, 1e9]:  # 选择几个典型质量
                print(f"{mass_msun:.0e} M☉: 半径 {data['radius_km']:.2e} km, "
                      f"温度 {data['temperature_k']:.2e} K")
                      
        return comparison
        
    def create_stereo_visualization(self, mass=1.0):
        """创建立体视图"""
        print(f"创建立体视图 (质量: {mass} M☉)...")
        
        # 初始化组件
        self.initialize_components(mass)
        
        # 创建立体视图
        stereo_fig = self.renderer.create_stereo_view()
        
        # 显示立体视图
        import matplotlib.pyplot as plt
        plt.show()
        
        return stereo_fig
        
    def export_comprehensive_simulation(self, mass=1.0, black_hole_type='educational', 
                                      include_analysis=True):
        """导出综合仿真结果"""
        print(f"导出综合仿真 (质量: {mass} M☉, 类型: {black_hole_type})...")
        
        # 初始化组件
        self.initialize_components(mass)
        
        # 创建渲染
        self.renderer.render_black_hole()
        
        # 导出多种格式
        exported_files = []
        
        # 1. 导出高质量图像
        img_file = self.exporter.export_image(
            f"blackhole_{black_hole_type}_m{mass}", 
            format='png', 
            dpi=300
        )
        exported_files.append(img_file)
        
        # 2. 导出矢量图像
        svg_file = self.exporter.export_image(
            f"blackhole_{black_hole_type}_m{mass}", 
            format='svg'
        )
        exported_files.append(svg_file)
        
        # 3. 导出数据
        data_file = self.exporter.export_data(
            f"blackhole_data_{black_hole_type}_m{mass}", 
            format='json', 
            include_trajectories=True
        )
        exported_files.append(data_file)
        
        # 4. 导出综合报告
        report_file = self.exporter.export_comprehensive_report(
            f"blackhole_report_{black_hole_type}_m{mass}",
            include_images=True,
            include_animations=False,
            include_data=True
        )
        exported_files.append(report_file)
        
        # 5. 如果需要光线分析
        if include_analysis:
            rays_data = self.tracer.trace_multiple_rays(num_rays=30, ray_radius=4.0)
            analysis_file = self.exporter.export_data(
                f"light_ray_analysis_{black_hole_type}_m{mass}",
                format='csv'
            )
            exported_files.append(analysis_file)
            
        # 6. 创建演示幻灯片
        slides = self.exporter.create_presentation_slides(num_slides=12)
        exported_files.extend(slides)
        
        print(f"\n综合仿真导出完成！共导出 {len(exported_files)} 个文件")
        return exported_files
        
    def run_comprehensive_demo(self):
        """运行综合演示"""
        print("=== 黑洞3D可视化综合演示 ===")
        print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        demo_results = {}
        
        # 1. 基础可视化演示
        print("\n1. 基础可视化演示...")
        basic_renderer = self.create_basic_visualization(mass=1.0, show=False)
        demo_results['basic'] = basic_renderer
        
        # 2. 物理参数比较
        print("\n2. 物理参数比较...")
        comparison = self.create_physics_comparison()
        demo_results['comparison'] = comparison
        
        # 3. 光线分析演示
        print("\n3. 光线分析演示...")
        rays_data = self.create_light_ray_analysis(mass=1.0, num_rays=20, ray_radius=4.0)
        demo_results['light_rays'] = rays_data
        
        # 4. 立体视图演示
        print("\n4. 立体视图演示...")
        stereo_fig = self.create_stereo_visualization(mass=1.0)
        demo_results['stereo'] = stereo_fig
        
        # 5. 预定义黑洞类型演示
        print("\n5. 预定义黑洞类型演示...")
        for bh_type in ['educational', 'sagittarius_a', 'stellar_bh']:
            if bh_type in self.black_hole_configs:
                config = self.black_hole_configs[bh_type]
                print(f"  演示 {config['description']}...")
                files = self.export_comprehensive_simulation(
                    mass=config['mass'], 
                    black_hole_type=bh_type,
                    include_analysis=False
                )
                demo_results[bh_type] = files
        
        print(f"\n=== 演示完成 ===")
        print(f"结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("所有演示结果已生成并保存到相应目录")
        
        return demo_results


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='黑洞3D可视化工具')
    
    parser.add_argument('--mode', choices=['basic', 'interactive', 'rays', 'physics', 
                                         'stereo', 'export', 'demo'], 
                       default='demo',
                       help='运行模式')
    
    parser.add_argument('--mass', type=float, default=1.0,
                       help='黑洞质量 (太阳质量单位)')
    
    parser.add_argument('--black-hole-type', 
                       choices=list(BlackHoleVisualizationSuite().black_hole_configs.keys()),
                       default='educational',
                       help='黑洞类型')
    
    parser.add_argument('--num-rays', type=int, default=50,
                       help='光线追踪数量')
    
    parser.add_argument('--output-dir', type=str, default='blackhole_exports',
                       help='输出目录')
    
    parser.add_argument('--export-formats', nargs='+', 
                       default=['png', 'json', 'html'],
                       help='导出格式')
    
    parser.add_argument('--no-show', action='store_true',
                       help='不显示图形窗口')
    
    return parser.parse_args()


def main():
    """主函数"""
    args = parse_arguments()
    
    # 创建可视化套件
    suite = BlackHoleVisualizationSuite()
    
    # 根据模式执行相应功能
    if args.mode == 'basic':
        suite.create_basic_visualization(mass=args.mass, show=not args.no_show)
        
    elif args.mode == 'interactive':
        suite.create_interactive_visualization(mass=args.mass)
        
    elif args.mode == 'rays':
        suite.create_light_ray_analysis(mass=args.mass, num_rays=args.num_rays)
        
    elif args.mode == 'physics':
        suite.create_physics_comparison()
        
    elif args.mode == 'stereo':
        suite.create_stereo_visualization(mass=args.mass)
        
    elif args.mode == 'export':
        config = suite.black_hole_configs[args.black_hole_type]
        suite.export_comprehensive_simulation(
            mass=config['mass'],
            black_hole_type=args.black_hole_type
        )
        
    elif args.mode == 'demo':
        suite.run_comprehensive_demo()


if __name__ == "__main__":
    main()