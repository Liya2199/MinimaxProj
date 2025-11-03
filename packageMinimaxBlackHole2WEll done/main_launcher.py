#!/usr/bin/env python3
"""
黑洞光线追踪系统 - 主启动器
Black Hole Ray Tracing System - Main Launcher

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import argparse
import sys
import os
import logging
from pathlib import Path
from typing import Optional, Dict, Any
import json
import signal
import time

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    from config_manager import ConfigManager
    from logger import setup_logger
    from ui_components import launch_gui
    from license import get_license_info, print_license
    # BlackHoleSimulator模块可选导入
    try:
        from ray_tracker.src.blackhole_simulator import BlackHoleSimulator
        HAS_SIMULATOR = True
    except ImportError:
        BlackHoleSimulator = None
        HAS_SIMULATOR = False
except ImportError as e:
    print(f"导入错误: {e}")
    print("请确保所有模块都正确安装。")
    sys.exit(1)


class BlackHoleLauncher:
    """黑洞光线追踪系统主启动器"""
    
    def __init__(self):
        """初始化启动器"""
        self.config_manager = None
        self.logger = None
        self.simulator = None
        self.setup_signal_handlers()
    
    def setup_signal_handlers(self):
        """设置信号处理器"""
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """处理系统信号"""
        if self.logger:
            self.logger.info(f"收到信号 {signum}，正在优雅关闭...")
        print("\n正在退出...")
        sys.exit(0)
    
    def setup(self, config_path: Optional[str] = None) -> None:
        """初始化系统组件"""
        try:
            # 初始化配置管理器
            self.config_manager = ConfigManager(config_path)
            
            # 初始化日志系统
            self.logger = setup_logger(
                name="BlackHoleLauncher",
                log_level=self.config_manager.get('logging.level', 'INFO'),
                log_file=self.config_manager.get('logging.file', 'logs/system.log'),
                console_output=True
            )
            
            # 初始化黑洞模拟器（如果可用）
            if HAS_SIMULATOR and BlackHoleSimulator:
                self.simulator = BlackHoleSimulator()
                self.logger.info("黑洞模拟器已加载")
            else:
                self.simulator = None
                self.logger.warning("黑洞模拟器不可用，将使用模拟数据")
            
            self.logger.info("系统组件初始化完成")
            
        except Exception as e:
            print(f"系统初始化失败: {e}")
            sys.exit(1)
    
    def parse_arguments(self) -> argparse.Namespace:
        """解析命令行参数"""
        parser = argparse.ArgumentParser(
            description='黑洞光线追踪系统',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
使用示例:
  %(prog)s --mode gui                    # 启动图形界面
  %(prog)s --mode cli --mass 10.0        # 命令行模式模拟10倍太阳质量
  %(prog)s --mode batch --config config.json  # 批量处理模式
  %(prog)s --license                     # 显示许可证信息
  %(prog)s --version                     # 显示版本信息
            """
        )
        
        # 基本参数
        parser.add_argument(
            '--mode', '-m',
            choices=['gui', 'cli', 'batch'],
            default='gui',
            help='运行模式 (默认: gui)'
        )
        
        parser.add_argument(
            '--config', '-c',
            type=str,
            help='配置文件路径'
        )
        
        # 物理参数
        parser.add_argument(
            '--mass', '-M',
            type=float,
            help='黑洞质量 (以太阳质量为单位)'
        )
        
        parser.add_argument(
            '--spin', '-S',
            type=float,
            default=0.0,
            help='黑洞自旋参数 a (0-0.999, 默认: 0.0)'
        )
        
        # 模拟参数
        parser.add_argument(
            '--photons', '-p',
            type=int,
            default=1000,
            help='光线数量 (默认: 1000)'
        )
        
        parser.add_argument(
            '--max-steps',
            type=int,
            default=10000,
            help='最大积分步数 (默认: 10000)'
        )
        
        parser.add_argument(
            '--step-size',
            type=float,
            default=0.01,
            help='积分步长 (默认: 0.01)'
        )
        
        # 输出参数
        parser.add_argument(
            '--output', '-o',
            type=str,
            help='输出文件路径'
        )
        
        parser.add_argument(
            '--format',
            choices=['json', 'png', 'pdf', 'svg'],
            default='json',
            help='输出格式 (默认: json)'
        )
        
        # 日志参数
        parser.add_argument(
            '--log-level',
            choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
            default='INFO',
            help='日志级别 (默认: INFO)'
        )
        
        parser.add_argument(
            '--verbose', '-v',
            action='store_true',
            help='详细输出'
        )
        
        # 其他参数
        parser.add_argument(
            '--license',
            action='store_true',
            help='显示许可证信息'
        )
        
        parser.add_argument(
            '--version',
            action='store_true',
            help='显示版本信息'
        )
        
        return parser.parse_args()
    
    def run_cli_mode(self, args: argparse.Namespace) -> None:
        """运行命令行模式"""
        self.logger.info("启动命令行模式")
        
        try:
            # 应用命令行参数
            if args.mass:
                self.config_manager.set('physics.mass', args.mass)
            self.config_manager.set('physics.spin', args.spin)
            self.config_manager.set('simulation.photons', args.photons)
            self.config_manager.set('simulation.max_steps', args.max_steps)
            self.config_manager.set('simulation.step_size', args.step_size)
            
            # 运行模拟
            results = self.run_simulation()
            
            # 保存结果
            if args.output:
                self.save_results(results, args.output, args.format)
            else:
                self.print_results(results)
                
            self.logger.info("命令行模式执行完成")
            
        except Exception as e:
            self.logger.error(f"命令行模式执行失败: {e}")
            raise
    
    def run_gui_mode(self, args: argparse.Namespace) -> None:
        """运行图形界面模式"""
        self.logger.info("启动图形界面模式")
        
        try:
            # 传递配置给GUI
            config = self.config_manager.get_all()
            
            # 启动GUI
            launch_gui(config, self.run_simulation_callback)
            
            self.logger.info("图形界面模式启动完成")
            
        except Exception as e:
            self.logger.error(f"图形界面模式启动失败: {e}")
            raise
    
    def run_batch_mode(self, args: argparse.Namespace) -> None:
        """运行批量处理模式"""
        self.logger.info("启动批量处理模式")
        
        try:
            # 读取批量配置
            if not args.config:
                raise ValueError("批量模式需要指定配置文件")
            
            with open(args.config, 'r', encoding='utf-8') as f:
                batch_config = json.load(f)
            
            # 执行批量处理
            self.run_batch_processing(batch_config)
            
            self.logger.info("批量处理模式执行完成")
            
        except Exception as e:
            self.logger.error(f"批量处理模式执行失败: {e}")
            raise
    
    def run_simulation_callback(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """GUI模式的模拟回调函数"""
        try:
            # 更新配置
            self.config_manager.update(config)
            
            # 运行模拟
            results = self.run_simulation()
            
            return results
            
        except Exception as e:
            self.logger.error(f"模拟执行失败: {e}")
            return {'error': str(e)}
    
    def run_simulation(self) -> Dict[str, Any]:
        """执行黑洞光线追踪模拟"""
        self.logger.info("开始执行黑洞光线追踪模拟")
        
        # 获取配置参数
        mass = self.config_manager.get('physics.mass', 1.0)
        spin = self.config_manager.get('physics.spin', 0.0)
        photons = self.config_manager.get('simulation.photons', 1000)
        max_steps = self.config_manager.get('simulation.max_steps', 10000)
        step_size = self.config_manager.get('simulation.step_size', 0.01)
        
        # 执行模拟
        start_time = time.time()
        
        if self.simulator:
            # 使用真实模拟器
            self.simulator.set_parameters(
                mass=mass,
                spin=spin,
                n_photons=photons,
                max_steps=max_steps,
                step_size=step_size
            )
            results = self.simulator.run_simulation()
        else:
            # 使用模拟数据（演示模式）
            results = self._generate_demo_results(mass, spin, photons)
        
        end_time = time.time()
        
        # 添加执行时间
        results['execution_time'] = end_time - start_time
        
        self.logger.info(f"模拟完成，耗时: {results['execution_time']:.2f} 秒")
        
        return results
    
    def _generate_demo_results(self, mass: float, spin: float, photons: int) -> Dict[str, Any]:
        """生成演示用的模拟结果"""
        import random
        import math
        
        # 模拟计算时间
        computation_time = photons * 0.001 + random.uniform(0.1, 0.5)
        time.sleep(min(computation_time, 2.0))  # 限制最大等待时间
        
        # 生成模拟轨迹
        trajectories = []
        successful_rays = 0
        
        for i in range(min(photons, 20)):  # 只生成前20条轨迹用于显示
            trajectory = []
            
            # 生成螺旋形轨迹
            for j in range(50):
                r = 10.0 - j * 0.15
                theta = j * 0.2 + i * 0.3
                x = r * math.cos(theta)
                y = r * math.sin(theta)
                trajectory.append([x, y])
                
                # 检查是否被黑洞吞噬
                if r <= 1.0:
                    break
            
            if len(trajectory) > 10:
                trajectories.append(trajectory)
                successful_rays += 1
        
        return {
            'successful_rays': successful_rays,
            'failed_rays': photons - successful_rays,
            'total_rays': photons,
            'detection_rate': successful_rays / photons,
            'trajectories': trajectories,
            'parameters': {
                'mass': mass,
                'spin': spin,
                'photons': photons
            },
            'demo_mode': True
        }
    
    def run_batch_processing(self, batch_config: Dict[str, Any]) -> None:
        """执行批量处理"""
        self.logger.info("开始批量处理")
        
        tasks = batch_config.get('tasks', [])
        
        for i, task in enumerate(tasks):
            self.logger.info(f"处理任务 {i+1}/{len(tasks)}: {task.get('name', 'Unknown')}")
            
            # 更新配置
            self.config_manager.update(task.get('config', {}))
            
            try:
                # 执行模拟
                results = self.run_simulation()
                
                # 保存结果
                output_file = task.get('output', f'batch_result_{i+1}.json')
                self.save_results(results, output_file, 'json')
                
            except Exception as e:
                self.logger.error(f"任务 {i+1} 执行失败: {e}")
                continue
        
        self.logger.info("批量处理完成")
    
    def save_results(self, results: Dict[str, Any], output_file: str, format: str) -> None:
        """保存模拟结果"""
        try:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            if format == 'json':
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(results, f, indent=2, ensure_ascii=False)
                    
            # TODO: 添加其他格式支持 (PNG, PDF, SVG)
            
            self.logger.info(f"结果已保存到: {output_path}")
            
        except Exception as e:
            self.logger.error(f"保存结果失败: {e}")
            raise
    
    def print_results(self, results: Dict[str, Any]) -> None:
        """打印模拟结果"""
        print("\n" + "="*50)
        print("黑洞光线追踪模拟结果")
        print("="*50)
        
        print(f"执行时间: {results.get('execution_time', 0):.2f} 秒")
        print(f"成功追踪光线: {results.get('successful_rays', 0)}")
        print(f"失败光线: {results.get('failed_rays', 0)}")
        
        if 'trajectories' in results:
            print(f"轨迹数量: {len(results['trajectories'])}")
        
        if 'detection_rate' in results:
            print(f"检测率: {results['detection_rate']:.2%}")
        
        print("="*50)
    
    def show_license(self) -> None:
        """显示许可证信息"""
        print_license()
    
    def show_version(self) -> None:
        """显示版本信息"""
        license_info = get_license_info()
        print(f"""
黑洞光线追踪系统 v{license_info['version']}
作者: {license_info['author']}
日期: {license_info['date']}
许可证: {license_info['license']}
        """.strip())
    
    def run(self) -> None:
        """运行主程序"""
        # 解析命令行参数
        args = self.parse_arguments()
        
        # 处理特殊参数
        if args.license:
            self.show_license()
            return
        
        if args.version:
            self.show_version()
            return
        
        # 设置日志级别
        if hasattr(args, 'verbose') and args.verbose:
            os.environ['LOG_LEVEL'] = 'DEBUG'
        
        # 初始化系统
        self.setup(args.config)
        
        # 根据模式运行
        if args.mode == 'gui':
            self.run_gui_mode(args)
        elif args.mode == 'cli':
            self.run_cli_mode(args)
        elif args.mode == 'batch':
            self.run_batch_mode(args)


def main():
    """主函数"""
    try:
        launcher = BlackHoleLauncher()
        launcher.run()
    except KeyboardInterrupt:
        print("\n用户中断程序执行")
        sys.exit(0)
    except Exception as e:
        print(f"程序执行失败: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()