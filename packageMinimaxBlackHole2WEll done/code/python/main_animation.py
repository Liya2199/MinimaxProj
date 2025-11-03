"""
Python光线轨迹动画系统 - 主程序
整合所有模块，提供完整的光线轨迹动画系统
"""

import os
import sys
import argparse
import numpy as np
from typing import List, Dict, Any, Optional
import time

# 导入自定义模块
from config import Config
from ray_tracer import SchwarzschildRayTracer, RayTrajectory
from animation_renderer import RayAnimationRenderer
from export_utils import ExportManager

class RayAnimationSystem:
    """光线轨迹动画系统主类"""
    
    def __init__(self, config: Config = None):
        """初始化动画系统"""
        self.config = config or Config()
        self.ray_tracer = SchwarzschildRayTracer(self.config)
        self.renderer = RayAnimationRenderer(self.config)
        self.exporter = ExportManager(self.config)
        
        # 系统状态
        self.trajectories: List[RayTrajectory] = []
        self.system_initialized = False
    
    def initialize_system(self) -> bool:
        """初始化系统"""
        try:
            print("初始化光线轨迹动画系统...")
            print(f"史瓦西半径: {self.config.SCHWARZSCHILD_RADIUS}")
            print(f"质量: {self.config.MASS}")
            print(f"光速: {self.config.C}")
            self.system_initialized = True
            print("系统初始化完成!")
            return True
        except Exception as e:
            print(f"系统初始化失败: {e}")
            return False
    
    def create_sample_rays(self, num_rays: int = 20) -> List[RayTrajectory]:
        """创建示例光线"""
        if not self.system_initialized:
            raise RuntimeError("系统未初始化")
        
        print(f"生成 {num_rays} 条示例光线...")
        
        # 生成撞击参数
        impact_parameters = np.linspace(0.5, 15.0, num_rays)
        
        # 生成初始条件
        initial_conditions = self.ray_tracer.generate_initial_rays(
            num_rays=num_rays,
            source_distance=25.0,
            impact_parameters=impact_parameters
        )
        
        # 追踪光线
        start_time = time.time()
        trajectories = self.ray_tracer.trace_multiple_rays(
            initial_conditions, 
            max_steps=self.config.MAX_STEPS,
            step_size=self.config.STEP_SIZE
        )
        end_time = time.time()
        
        print(f"光线追踪完成，耗时: {end_time - start_time:.2f} 秒")
        
        # 统计分析
        self._print_trajectory_statistics(trajectories)
        
        self.trajectories = trajectories
        return trajectories
    
    def create_custom_rays(self, initial_conditions: List) -> List[RayTrajectory]:
        """创建自定义光线"""
        if not self.system_initialized:
            raise RuntimeError("系统未初始化")
        
        print(f"追踪 {len(initial_conditions)} 条自定义光线...")
        
        start_time = time.time()
        trajectories = self.ray_tracer.trace_multiple_rays(
            initial_conditions,
            max_steps=self.config.MAX_STEPS,
            step_size=self.config.STEP_SIZE
        )
        end_time = time.time()
        
        print(f"光线追踪完成，耗时: {end_time - start_time:.2f} 秒")
        
        self.trajectories = trajectories
        return trajectories
    
    def run_animation(self, fps: int = None, duration: float = None) -> None:
        """运行动画"""
        if not self.trajectories:
            print("没有可用的轨迹数据，请先生成光线")
            return
        
        fps = fps or self.config.DEFAULT_FPS
        duration = duration or self.config.DEFAULT_DURATION
        
        print(f"启动动画: {fps} FPS, {duration} 秒")
        print("关闭动画窗口以继续...")
        
        self.renderer.show_animation(self.trajectories, fps, duration)
    
    def save_animation(self, filename: str, format_type: str = 'gif', 
                      fps: int = None, duration: float = None) -> bool:
        """保存动画"""
        if not self.trajectories:
            print("没有可用的轨迹数据，无法保存")
            return False
        
        print(f"保存动画为 {filename} (格式: {format_type})")
        
        success = False
        if format_type.lower() == 'gif':
            success = self.exporter.export_animation_gif(
                self.trajectories, filename, fps, duration
            )
        elif format_type.lower() == 'mp4':
            success = self.exporter.export_animation_mp4(
                self.trajectories, filename, fps, duration
            )
        elif format_type.lower() == 'avi':
            success = self.exporter.export_animation_avi(
                self.trajectories, filename, fps, duration
            )
        else:
            print(f"不支持的格式: {format_type}")
        
        return success
    
    def save_static_image(self, filename: str) -> bool:
        """保存静态图像"""
        if not self.trajectories:
            print("没有可用的轨迹数据，无法保存")
            return False
        
        print(f"保存静态图像为 {filename}")
        return self.exporter.export_static_image(self.trajectories, filename)
    
    def export_all(self, base_filename: str, export_formats: List[str] = None,
                  fps: int = None, duration: float = None) -> Dict[str, bool]:
        """导出所有格式"""
        if not self.trajectories:
            print("没有可用的轨迹数据，无法导出")
            return {}
        
        print(f"批量导出到 {base_filename}")
        return self.exporter.batch_export(
            self.trajectories, base_filename, export_formats, fps, duration
        )
    
    def show_static_plot(self) -> None:
        """显示静态图"""
        if not self.trajectories:
            print("没有可用的轨迹数据，无法显示")
            return
        
        print("生成静态轨迹图...")
        self.renderer.create_static_plot(self.trajectories, "光线轨迹分析")
    
    def get_system_info(self) -> Dict[str, Any]:
        """获取系统信息"""
        info = {
            'config': {
                'schwarzschild_radius': self.config.SCHWARZSCHILD_RADIUS,
                'mass': self.config.MASS,
                'c': self.config.C,
                'default_fps': self.config.DEFAULT_FPS,
                'default_duration': self.config.DEFAULT_DURATION
            },
            'trajectories': len(self.trajectories),
            'statistics': self.renderer.get_statistics() if self.trajectories else {}
        }
        return info
    
    def _print_trajectory_statistics(self, trajectories: List[RayTrajectory]) -> None:
        """打印轨迹统计信息"""
        if not trajectories:
            return
        
        print("\n=== 轨迹统计信息 ===")
        
        # 类型统计
        type_counts = {}
        for traj in trajectories:
            ray_type = traj.ray_type.value
            type_counts[ray_type] = type_counts.get(ray_type, 0) + 1
        
        print("光线类型分布:")
        for ray_type, count in type_counts.items():
            percentage = (count / len(trajectories)) * 100
            print(f"  {ray_type}: {count} 条 ({percentage:.1f}%)")
        
        # 其他统计
        total_points = sum(len(traj.states) for traj in trajectories)
        avg_points = total_points / len(trajectories)
        total_distance = sum(traj.total_distance for traj in trajectories)
        
        print(f"\n总数据点: {total_points}")
        print(f"平均轨迹长度: {avg_points:.1f} 点")
        print(f"总追踪距离: {total_distance:.1f}")
        print("=" * 25)

def create_demo_scene(num_rays: int = 30) -> np.ndarray:
    """创建演示场景的初始条件"""
    # 生成多个不同角度的光线束
    source_positions = []
    for angle in np.linspace(-30, 30, 5):  # 5个不同角度
        for impact_param in np.linspace(1, 10, num_rays // 5):
            # 光源位置
            start_x = -20
            start_y = impact_param
            # 旋转角度
            angle_rad = np.radians(angle)
            direction = np.array([np.cos(angle_rad), np.sin(angle_rad)])
            
            source_positions.append((
                np.array([start_x, start_y]),
                direction
            ))
    
    return source_positions

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='黑洞光线轨迹动画系统')
    parser.add_argument('--rays', type=int, default=20, help='光线数量')
    parser.add_argument('--fps', type=int, default=20, help='动画帧率')
    parser.add_argument('--duration', type=float, default=8.0, help='动画时长(秒)')
    parser.add_argument('--output', type=str, default='animation', help='输出文件名')
    parser.add_argument('--format', type=str, default='gif', choices=['gif', 'mp4', 'avi'], help='输出格式')
    parser.add_argument('--mode', type=str, default='demo', choices=['demo', 'custom', 'static'], help='运行模式')
    parser.add_argument('--show', action='store_true', help='显示动画')
    parser.add_argument('--export-all', action='store_true', help='导出所有格式')
    
    args = parser.parse_args()
    
    # 创建系统
    system = RayAnimationSystem()
    
    # 初始化
    if not system.initialize_system():
        sys.exit(1)
    
    # 创建光线
    if args.mode == 'demo':
        print("创建演示场景...")
        trajectories = system.create_sample_rays(args.rays)
    elif args.mode == 'custom':
        print("创建自定义场景...")
        custom_conditions = create_demo_scene(args.rays)
        trajectories = system.create_custom_rays(custom_conditions)
    elif args.mode == 'static':
        print("创建静态轨迹图...")
        trajectories = system.create_sample_rays(args.rays)
        system.show_static_plot()
        return
    
    # 显示动画
    if args.show:
        system.run_animation(args.fps, args.duration)
    
    # 保存动画
    output_filename = f"{args.output}.{args.format}"
    if args.export_all:
        # 导出所有格式
        export_formats = ['gif', 'mp4', 'png', 'json', 'md']
        results = system.export_all(args.output, export_formats, args.fps, args.duration)
        print("\n导出结果:")
        for fmt, success in results.items():
            status = "✓" if success else "✗"
            print(f"  {fmt}: {status}")
    else:
        # 导出指定格式
        success = system.save_animation(output_filename, args.format, args.fps, args.duration)
        if success:
            print(f"动画已保存到: {output_filename}")
        else:
            print("保存失败")
    
    # 显示系统信息
    info = system.get_system_info()
    print(f"\n系统信息: {len(info['trajectories'])} 条轨迹")

if __name__ == "__main__":
    main()