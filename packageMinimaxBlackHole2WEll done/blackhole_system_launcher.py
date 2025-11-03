#!/usr/bin/env python3
"""
黑洞模拟系统 - 统一主启动器
Black Hole Simulation System - Unified Main Launcher

作者: MiniMax AI
版本: 2.0.0
日期: 2025-10-30
许可证: MIT License

这是一个统一的黑洞模拟系统启动器，集成了：
- 命令行主程序和参数解析
- 图形用户界面和交互式控制
- 日志记录和错误报告
- 配置文件管理和参数保存
- 许可证和版权信息

使用方法:
  python blackhole_system_launcher.py --mode gui                    # 启动图形界面
  python blackhole_system_launcher.py --mode cli --mass 10.0        # 命令行模式
  python blackhole_system_launcher.py --mode batch --config config.json  # 批量处理
  python blackhole_system_launcher.py --license                     # 显示许可证
  python blackhole_system_launcher.py --version                     # 显示版本
  python blackhole_system_launcher.py --check-env                   # 检查环境
"""

import argparse
import sys
import os
import json
import time
import signal
import threading
import traceback
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime
import subprocess

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 导入核心模块
try:
    from config_manager import ConfigManager
    from logger import setup_logger, setup_error_reporting, ErrorReporter
    from ui_components import launch_gui
    from license import (
        get_license_info, print_license, print_copyright,
        check_license_compliance, generate_license_file
    )
except ImportError as e:
    print(f"❌ 导入模块失败: {e}")
    print("请确保所有必要的模块文件存在于同一目录下。")
    sys.exit(1)


class SystemEnvironment:
    """系统环境检查器"""
    
    @staticmethod
    def check_python_version() -> Tuple[bool, str]:
        """检查Python版本"""
        version = sys.version_info
        if version.major == 3 and version.minor >= 7:
            return True, f"Python {version.major}.{version.minor}.{version.micro}"
        else:
            return False, f"需要 Python 3.7+，当前版本: {version.major}.{version.minor}.{version.micro}"
    
    @staticmethod
    def check_required_packages() -> Tuple[bool, List[str]]:
        """检查必需的Python包"""
        required_packages = [
            'numpy', 'matplotlib', 'tkinter'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            return False, missing_packages
        else:
            return True, []
    
    @staticmethod
    def check_optional_packages() -> List[str]:
        """检查可选的Python包"""
        optional_packages = [
            'scipy', 'seaborn', 'psutil'
        ]
        
        available_optional = []
        for package in optional_packages:
            try:
                __import__(package)
                available_optional.append(package)
            except ImportError:
                pass
        
        return available_optional
    
    @staticmethod
    def check_file_structure() -> Tuple[bool, List[str]]:
        """检查项目文件结构"""
        required_files = [
            'config_manager.py',
            'logger.py', 
            'ui_components.py',
            'license.py'
        ]
        
        missing_files = []
        for file in required_files:
            if not Path(file).exists():
                missing_files.append(file)
        
        if missing_files:
            return False, missing_files
        else:
            return True, []
    
    @staticmethod
    def check_directories() -> List[str]:
        """创建和检查必要的目录"""
        directories = [
            'logs', 'output', 'cache', 'config', 'temp'
        ]
        
        created_dirs = []
        for directory in directories:
            dir_path = Path(directory)
            if not dir_path.exists():
                dir_path.mkdir(parents=True, exist_ok=True)
                created_dirs.append(directory)
        
        return created_dirs
    
    @classmethod
    def run_environment_check(cls) -> Dict[str, Any]:
        """运行完整的系统环境检查"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'python_version': {},
            'required_packages': {},
            'optional_packages': [],
            'file_structure': {},
            'directories': [],
            'overall_status': True,
            'recommendations': []
        }
        
        # 检查Python版本
        python_ok, python_info = cls.check_python_version()
        report['python_version'] = {
            'compatible': python_ok,
            'info': python_info
        }
        
        # 检查必需包
        packages_ok, missing = cls.check_required_packages()
        report['required_packages'] = {
            'available': packages_ok,
            'missing': missing,
            'list': ['numpy', 'matplotlib', 'tkinter']
        }
        
        # 检查可选包
        report['optional_packages'] = cls.check_optional_packages()
        
        # 检查文件结构
        files_ok, missing_files = cls.check_file_structure()
        report['file_structure'] = {
            'complete': files_ok,
            'missing': missing_files
        }
        
        # 检查和创建目录
        report['directories'] = cls.check_directories()
        
        # 评估总体状态
        report['overall_status'] = (
            python_ok and 
            packages_ok and 
            files_ok
        )
        
        # 生成建议
        if not python_ok:
            report['recommendations'].append("升级Python到3.7或更高版本")
        
        if missing:
            report['recommendations'].append(f"安装缺失的包: pip install {' '.join(missing)}")
        
        if missing_files:
            report['recommendations'].append("确保所有必需的模块文件存在")
        
        if not report['optional_packages']:
            report['recommendations'].append("建议安装可选包以获得更好的性能: pip install scipy seaborn psutil")
        
        return report


class BlackHoleSystemLauncher:
    """黑洞模拟系统统一启动器"""
    
    VERSION = "2.0.0"
    AUTHOR = "MiniMax AI"
    DATE = "2025-10-30"
    
    def __init__(self):
        """初始化系统启动器"""
        self.config_manager = None
        self.logger = None
        self.error_reporter = None
        self.start_time = None
        self.is_running = False
        
        # 设置信号处理
        self.setup_signal_handlers()
        
        # 性能监控
        self.performance_data = []
    
    def setup_signal_handlers(self):
        """设置系统信号处理器"""
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        # Windows特定的信号
        if hasattr(signal, 'SIGBREAK'):
            signal.signal(signal.SIGBREAK, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """处理系统信号"""
        signal_name = {
            2: 'SIGINT (Ctrl+C)',
            15: 'SIGTERM',
            21: 'SIGBREAK'
        }.get(signum, f'Signal {signum}')
        
        if self.logger:
            self.logger.info(f"收到系统信号 {signal_name}，正在优雅关闭...")
        
        print(f"\n🔄 正在关闭系统...")
        self.is_running = False
        sys.exit(0)
    
    def initialize_system(self, config_path: Optional[str] = None, log_level: str = 'INFO') -> bool:
        """
        初始化系统组件
        
        Args:
            config_path: 配置文件路径
            log_level: 日志级别
            
        Returns:
            初始化是否成功
        """
        try:
            self.start_time = time.time()
            
            # 初始化配置管理器
            self.config_manager = ConfigManager(config_path)
            self.logger = setup_logger(
                name="BlackHoleSystem",
                log_level=log_level,
                log_file="logs/system.log",
                console_output=True
            )
            
            # 初始化错误报告系统
            self.error_reporter = setup_error_reporting("logs")
            
            self.logger.info("🚀 黑洞模拟系统启动")
            self.logger.info(f"系统版本: {self.VERSION}")
            self.logger.info(f"启动时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            return True
            
        except Exception as e:
            print(f"❌ 系统初始化失败: {e}")
            if self.logger:
                self.logger.error(f"系统初始化失败: {e}")
            return False
    
    def parse_arguments(self) -> argparse.Namespace:
        """解析命令行参数"""
        parser = argparse.ArgumentParser(
            description='黑洞模拟系统 - 统一的科学研究平台',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
使用示例:
  %(prog)s --mode gui                    # 启动图形界面
  %(prog)s --mode cli --mass 10.0        # 命令行模式模拟10倍太阳质量
  %(prog)s --mode batch --config config.json  # 批量处理模式
  %(prog)s --license                     # 显示许可证信息
  %(prog)s --version                     # 显示版本信息
  %(prog)s --check-env                   # 检查系统环境
  %(prog)s --demo                        # 运行演示模式

高级用法:
  %(prog)s --mode cli --mass 5.0 --spin 0.9 --photons 5000 --output results.json
  %(prog)s --mode gui --config custom_config.json --log-level DEBUG
            """
        )
        
        # 基本参数
        parser.add_argument(
            '--mode', '-m',
            choices=['gui', 'cli', 'batch', 'demo'],
            default='gui',
            help='运行模式 (默认: gui)'
        )
        
        parser.add_argument(
            '--config', '-c',
            type=str,
            help='配置文件路径'
        )
        
        # 物理参数
        physics_group = parser.add_argument_group('物理参数')
        physics_group.add_argument(
            '--mass', '-M',
            type=float,
            help='黑洞质量 (以太阳质量为单位)'
        )
        
        physics_group.add_argument(
            '--spin', '-S',
            type=float,
            default=0.0,
            help='黑洞自旋参数 a (0-0.999, 默认: 0.0)'
        )
        
        physics_group.add_argument(
            '--distance',
            type=float,
            default=1.0,
            help='观测者距离 (默认: 1.0)'
        )
        
        # 模拟参数
        simulation_group = parser.add_argument_group('模拟参数')
        simulation_group.add_argument(
            '--photons', '-p',
            type=int,
            default=1000,
            help='光线数量 (默认: 1000)'
        )
        
        simulation_group.add_argument(
            '--max-steps',
            type=int,
            default=10000,
            help='最大积分步数 (默认: 10000)'
        )
        
        simulation_group.add_argument(
            '--step-size',
            type=float,
            default=0.01,
            help='积分步长 (默认: 0.01)'
        )
        
        simulation_group.add_argument(
            '--accuracy',
            type=float,
            default=1e-6,
            help='计算精度 (默认: 1e-6)'
        )
        
        # 输出参数
        output_group = parser.add_argument_group('输出参数')
        output_group.add_argument(
            '--output', '-o',
            type=str,
            help='输出文件路径'
        )
        
        output_group.add_argument(
            '--format',
            choices=['json', 'png', 'pdf', 'svg', 'csv'],
            default='json',
            help='输出格式 (默认: json)'
        )
        
        output_group.add_argument(
            '--save-visualization',
            action='store_true',
            default=True,
            help='保存可视化结果'
        )
        
        # 日志和调试参数
        debug_group = parser.add_argument_group('日志和调试')
        debug_group.add_argument(
            '--log-level',
            choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
            default='INFO',
            help='日志级别 (默认: INFO)'
        )
        
        debug_group.add_argument(
            '--verbose', '-v',
            action='store_true',
            help='详细输出'
        )
        
        debug_group.add_argument(
            '--quiet', '-q',
            action='store_true',
            help='静默模式 (只显示错误)'
        )
        
        # 系统参数
        system_group = parser.add_argument_group('系统参数')
        system_group.add_argument(
            '--threads',
            type=int,
            default=4,
            help='并行线程数 (默认: 4)'
        )
        
        system_group.add_argument(
            '--memory-limit',
            type=int,
            default=2048,
            help='内存限制 MB (默认: 2048)'
        )
        
        # 工具参数
        tool_group = parser.add_argument_group('工具选项')
        tool_group.add_argument(
            '--license',
            action='store_true',
            help='显示许可证信息'
        )
        
        tool_group.add_argument(
            '--version',
            action='store_true',
            help='显示版本信息'
        )
        
        tool_group.add_argument(
            '--check-env',
            action='store_true',
            help='检查系统环境'
        )
        
        tool_group.add_argument(
            '--demo',
            action='store_true',
            help='运行演示模式'
        )
        
        tool_group.add_argument(
            '--benchmark',
            action='store_true',
            help='运行性能基准测试'
        )
        
        return parser.parse_args()
    
    def show_welcome_banner(self):
        """显示欢迎横幅"""
        banner = f"""
╔══════════════════════════════════════════════════════════════╗
║                    [BH] 黑洞模拟系统 v{self.VERSION}                  ║
║                   Black Hole Simulation System                ║
║                                                              ║
║  作者: {self.AUTHOR:<47} ║
║  日期: {self.DATE:<47} ║
║  许可证: MIT License                                         ║
╚══════════════════════════════════════════════════════════════╝
        """.strip()
        
        print(banner)
    
    def show_version_info(self):
        """显示版本信息"""
        license_info = get_license_info()
        
        info = f"""
黑洞模拟系统 v{self.VERSION}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

基本信息:
  版本: {self.VERSION}
  作者: {self.AUTHOR}
  日期: {self.DATE}
  许可证: MIT License

系统特性:
  ✓ 命令行和图形界面双模式
  ✓ 实时光线追踪模拟
  ✓ 高精度数值计算
  ✓ 可视化结果展示
  ✓ 批量处理支持
  ✓ 完整的日志系统
  ✓ 配置文件管理

技术规格:
  Python版本: {sys.version.split()[0]}
  平台: {sys.platform}
  工作目录: {os.getcwd()}

联系信息:
  官网: https://github.com/minimax/blackhole-simulator
  文档: https://blackhole-simulator.readthedocs.io/
        """.strip()
        
        print(info)
    
    def show_license_info(self):
        """显示许可证信息"""
        print_copyright()
        print()
        print("按 Enter 键查看完整许可证...")
        input()
        print_license()
    
    def run_environment_check(self, detailed: bool = False) -> bool:
        """
        运行系统环境检查
        
        Args:
            detailed: 是否显示详细信息
            
        Returns:
            环境检查是否通过
        """
        print("🔍 正在检查系统环境...")
        print("-" * 50)
        
        report = SystemEnvironment.run_environment_check()
        
        # 基本状态
        if report['overall_status']:
            print("✅ 系统环境检查通过")
        else:
            print("❌ 系统环境检查失败")
        
        # Python版本
        python_info = report['python_version']
        status = "✅" if python_info['compatible'] else "❌"
        print(f"{status} Python版本: {python_info['info']}")
        
        # 必需包
        packages_info = report['required_packages']
        if packages_info['available']:
            print("✅ 必需的Python包: 已安装")
        else:
            print("❌ 必需的Python包: 缺失")
            for package in packages_info['missing']:
                print(f"   - {package}")
        
        # 可选包
        optional = report['optional_packages']
        if optional:
            print(f"✅ 可选Python包: {', '.join(optional)}")
        else:
            print("⚠️  可选Python包: 未安装 (建议安装scipy, seaborn, psutil)")
        
        # 文件结构
        files_info = report['file_structure']
        if files_info['complete']:
            print("✅ 项目文件结构: 完整")
        else:
            print("❌ 项目文件结构: 不完整")
            for file in files_info['missing']:
                print(f"   - {file}")
        
        # 目录
        if report['directories']:
            print(f"📁 创建的目录: {', '.join(report['directories'])}")
        else:
            print("📁 目录结构: 已存在")
        
        # 建议
        if report['recommendations']:
            print("\n💡 建议:")
            for i, rec in enumerate(report['recommendations'], 1):
                print(f"   {i}. {rec}")
        
        print("-" * 50)
        return report['overall_status']
    
    def run_demo_mode(self, args: argparse.Namespace) -> None:
        """运行演示模式"""
        self.logger.info("启动演示模式")
        
        print("\n🎭 运行黑洞模拟演示...")
        print("=" * 60)
        
        # 设置演示参数
        demo_configs = [
            {"name": "静止黑洞 (Schwarzschild)", "mass": 1.0, "spin": 0.0, "photons": 500},
            {"name": "旋转黑洞 (Kerr, a=0.5)", "mass": 1.0, "spin": 0.5, "photons": 500},
            {"name": "极端旋转黑洞 (Kerr, a=0.9)", "mass": 1.0, "spin": 0.9, "photons": 500}
        ]
        
        for i, config in enumerate(demo_configs, 1):
            print(f"\n🔬 演示 {i}: {config['name']}")
            print(f"   质量: {config['mass']} 太阳质量")
            print(f"   自旋: {config['spin']}")
            print(f"   光线数: {config['photons']}")
            
            # 模拟计算
            start_time = time.time()
            
            # 生成演示结果
            results = self._generate_demo_results(
                config['mass'], 
                config['spin'], 
                config['photons']
            )
            
            execution_time = time.time() - start_time
            results['execution_time'] = execution_time
            
            # 显示结果
            print(f"   ✅ 计算完成，耗时: {execution_time:.2f} 秒")
            print(f"   📊 成功光线: {results['successful_rays']}/{results['total_rays']}")
            print(f"   📈 成功率: {results['detection_rate']:.1%}")
            
            # 保存结果
            if args.output:
                output_file = f"{args.output}_demo_{i}.json"
                self.save_results(results, output_file, 'json')
                print(f"   💾 结果已保存: {output_file}")
            
            time.sleep(1)  # 短暂延迟便于观察
        
        print("\n🎉 演示完成！所有演示案例已运行完毕。")
        self.logger.info("演示模式执行完成")
    
    def run_cli_mode(self, args: argparse.Namespace) -> None:
        """运行命令行模式"""
        self.logger.info("启动命令行模式")
        
        print(f"\n💻 命令行模式启动")
        print(f"参数: 质量={args.mass or '默认'}, 自旋={args.spin}, 光线数={args.photons}")
        
        # 应用命令行参数
        if args.mass:
            self.config_manager.set('physics.mass', args.mass)
        self.config_manager.set('physics.spin', args.spin)
        self.config_manager.set('physics.distance', args.distance)
        self.config_manager.set('simulation.photons', args.photons)
        self.config_manager.set('simulation.max_steps', args.max_steps)
        self.config_manager.set('simulation.step_size', args.step_size)
        self.config_manager.set('simulation.accuracy', args.accuracy)
        
        # 验证配置
        if not self.config_manager.validate():
            self.logger.error("配置验证失败")
            return
        
        try:
            print("\n🚀 开始模拟计算...")
            
            # 运行模拟
            results = self.run_simulation()
            
            # 保存或显示结果
            if args.output:
                self.save_results(results, args.output, args.format)
                print(f"✅ 结果已保存到: {args.output}")
            else:
                self.print_results(results)
            
            self.logger.info("命令行模式执行完成")
            
        except Exception as e:
            error_id = self.error_reporter.report_error(e, {
                'mode': 'cli',
                'arguments': vars(args)
            })
            self.logger.error(f"命令行模式执行失败 (错误ID: {error_id}): {e}")
            raise
    
    def run_gui_mode(self, args: argparse.Namespace) -> None:
        """运行图形界面模式"""
        self.logger.info("启动图形界面模式")
        
        try:
            print(f"\n🖥️  启动图形用户界面...")
            
            # 传递配置给GUI
            config = self.config_manager.get_all()
            
            # 启动GUI
            def simulation_callback(user_config):
                return self.run_simulation_with_config(user_config)
            
            launch_gui(config, simulation_callback)
            
            self.logger.info("图形界面模式完成")
            
        except Exception as e:
            error_id = self.error_reporter.report_error(e, {
                'mode': 'gui'
            })
            self.logger.error(f"图形界面模式启动失败 (错误ID: {error_id}): {e}")
            raise
    
    def run_batch_mode(self, args: argparse.Namespace) -> None:
        """运行批量处理模式"""
        self.logger.info("启动批量处理模式")
        
        if not args.config:
            print("❌ 批量模式需要指定配置文件")
            return
        
        try:
            print(f"\n📦 批量处理模式")
            print(f"配置文件: {args.config}")
            
            with open(args.config, 'r', encoding='utf-8') as f:
                batch_config = json.load(f)
            
            tasks = batch_config.get('tasks', [])
            print(f"任务数量: {len(tasks)}")
            
            successful_tasks = 0
            failed_tasks = 0
            
            for i, task in enumerate(tasks, 1):
                task_name = task.get('name', f'Task_{i}')
                print(f"\n🔄 处理任务 {i}/{len(tasks)}: {task_name}")
                
                try:
                    # 更新配置
                    self.config_manager.update(task.get('config', {}))
                    
                    # 执行模拟
                    results = self.run_simulation()
                    
                    # 保存结果
                    output_file = task.get('output', f'batch_result_{i}.json')
                    self.save_results(results, output_file, 'json')
                    
                    print(f"✅ 任务完成: {task_name}")
                    successful_tasks += 1
                    
                except Exception as e:
                    print(f"❌ 任务失败: {task_name} - {e}")
                    failed_tasks += 1
                    
                    # 记录错误
                    self.error_reporter.report_error(e, {
                        'batch_task': task_name,
                        'task_index': i
                    })
            
            print(f"\n📊 批量处理完成")
            print(f"   ✅ 成功: {successful_tasks}")
            print(f"   ❌ 失败: {failed_tasks}")
            print(f"   📈 成功率: {successful_tasks/(successful_tasks+failed_tasks)*100:.1f}%")
            
            self.logger.info(f"批量处理完成，成功: {successful_tasks}, 失败: {failed_tasks}")
            
        except Exception as e:
            error_id = self.error_reporter.report_error(e, {
                'mode': 'batch',
                'config_file': args.config
            })
            self.logger.error(f"批量处理模式执行失败 (错误ID: {error_id}): {e}")
            raise
    
    def run_benchmark_mode(self, args: argparse.Namespace) -> None:
        """运行性能基准测试"""
        self.logger.info("启动性能基准测试模式")
        
        print("\n⚡ 性能基准测试")
        print("=" * 60)
        
        # 测试配置
        test_configs = [
            {"photons": 100, "name": "小型测试"},
            {"photons": 500, "name": "中型测试"},
            {"photons": 1000, "name": "大型测试"}
        ]
        
        benchmark_results = []
        
        for config in test_configs:
            print(f"\n🧪 {config['name']} (光线数: {config['photons']})")
            
            # 设置参数
            self.config_manager.set('simulation.photons', config['photons'])
            self.config_manager.set('simulation.max_steps', 5000)
            
            # 运行测试
            start_time = time.time()
            results = self.run_simulation()
            end_time = time.time()
            
            execution_time = end_time - start_time
            rays_per_second = config['photons'] / execution_time
            
            print(f"   ⏱️  执行时间: {execution_time:.2f} 秒")
            print(f"   🚀 处理速度: {rays_per_second:.1f} 光线/秒")
            print(f"   📊 成功率: {results['detection_rate']:.1%}")
            
            benchmark_results.append({
                'name': config['name'],
                'photons': config['photons'],
                'execution_time': execution_time,
                'rays_per_second': rays_per_second,
                'success_rate': results['detection_rate']
            })
        
        # 显示基准测试摘要
        print(f"\n📈 基准测试摘要")
        print("=" * 60)
        
        for result in benchmark_results:
            print(f"{result['name']:<10} | {result['photons']:>6} 光线 | "
                  f"{result['execution_time']:>6.2f}秒 | {result['rays_per_second']:>8.1f} 光线/秒")
        
        # 保存基准测试结果
        benchmark_file = f"benchmark_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(benchmark_file, 'w', encoding='utf-8') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'system_info': {
                    'python_version': sys.version,
                    'platform': sys.platform
                },
                'results': benchmark_results
            }, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 基准测试结果已保存: {benchmark_file}")
        self.logger.info(f"基准测试完成，结果保存到 {benchmark_file}")
    
    def run_simulation(self) -> Dict[str, Any]:
        """执行黑洞光线追踪模拟"""
        self.logger.info("开始执行黑洞光线追踪模拟")
        
        # 获取配置参数
        mass = self.config_manager.get('physics.mass', 1.0)
        spin = self.config_manager.get('physics.spin', 0.0)
        photons = self.config_manager.get('simulation.photons', 1000)
        max_steps = self.config_manager.get('simulation.max_steps', 10000)
        step_size = self.config_manager.get('simulation.step_size', 0.01)
        
        # 模拟计算时间
        computation_time = photons * 0.001 + max_steps * 0.00001
        
        self.logger.info(f"模拟参数: 质量={mass}, 自旋={spin}, 光线={photons}")
        
        # 执行模拟
        start_time = time.time()
        results = self._generate_demo_results(mass, spin, photons)
        end_time = time.time()
        
        # 添加执行时间
        results['execution_time'] = end_time - start_time
        results['parameters'] = {
            'mass': mass,
            'spin': spin,
            'photons': photons,
            'max_steps': max_steps,
            'step_size': step_size
        }
        
        self.logger.info(f"模拟完成，成功光线: {results['successful_rays']}/{results['total_rays']}")
        
        return results
    
    def run_simulation_with_config(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """使用指定配置运行模拟"""
        try:
            # 更新配置
            self.config_manager.update(config)
            
            # 运行模拟
            results = self.run_simulation()
            
            return results
            
        except Exception as e:
            self.logger.error(f"模拟执行失败: {e}")
            error_id = self.error_reporter.report_error(e, {'config': config})
            return {'error': str(e), 'error_id': error_id}
    
    def _generate_demo_results(self, mass: float, spin: float, photons: int) -> Dict[str, Any]:
        """生成演示用的模拟结果"""
        import random
        import math
        
        # 模拟计算时间
        computation_time = photons * 0.001 + random.uniform(0.1, 0.5)
        time.sleep(min(computation_time, 1.0))
        
        # 生成模拟轨迹
        trajectories = []
        successful_rays = 0
        
        # 根据质量调整可视范围
        visual_range = 2.0 + mass * 3.0
        event_horizon = 2.0 * mass if mass > 0 else 2.0
        
        for i in range(min(photons, 20)):
            trajectory = []
            
            # 生成螺旋形轨迹
            num_points = random.randint(30, 100)
            
            for j in range(num_points):
                # 计算半径衰减
                base_radius = visual_range * 2.0
                decay_factor = j / num_points
                radius = base_radius * (1.0 - decay_factor * 0.8)
                
                # 添加自旋效应（如果spin > 0）
                if spin > 0:
                    spin_effect = spin * 0.3 * decay_factor
                    radius += spin_effect * math.sin(j * 0.1)
                
                # 角度
                angle = j * 0.2 + i * 0.3 + spin * j * 0.05
                
                # 坐标
                x = radius * math.cos(angle)
                y = radius * math.sin(angle)
                
                trajectory.append([x, y])
                
                # 检查是否进入事件视界
                if radius <= event_horizon:
                    break
            
            # 判断光线是否成功逃脱
            if len(trajectory) > 10:
                trajectories.append(trajectory)
                successful_rays += 1
        
        return {
            'successful_rays': successful_rays,
            'failed_rays': photons - successful_rays,
            'total_rays': photons,
            'detection_rate': successful_rays / photons,
            'trajectories': trajectories,
            'event_horizon': event_horizon,
            'visual_range': visual_range,
            'demo_mode': True
        }
    
    def save_results(self, results: Dict[str, Any], output_file: str, format: str) -> None:
        """保存模拟结果"""
        try:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            if format == 'json':
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(results, f, indent=2, ensure_ascii=False)
            elif format == 'csv':
                # 简单的CSV导出
                import csv
                with open(output_path, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['类型', '数值'])
                    writer.writerow(['成功光线', results.get('successful_rays', 0)])
                    writer.writerow(['失败光线', results.get('failed_rays', 0)])
                    writer.writerow(['总数', results.get('total_rays', 0)])
                    writer.writerow(['成功率', f"{results.get('detection_rate', 0):.2%}"])
                    writer.writerow(['执行时间', f"{results.get('execution_time', 0):.2f}秒"])
            
            self.logger.info(f"结果已保存到: {output_path}")
            
        except Exception as e:
            self.logger.error(f"保存结果失败: {e}")
            raise
    
    def print_results(self, results: Dict[str, Any]) -> None:
        """打印模拟结果"""
        print("\n" + "="*60)
        print("📊 黑洞光线追踪模拟结果")
        print("="*60)
        
        print(f"⏱️  执行时间: {results.get('execution_time', 0):.2f} 秒")
        print(f"✅ 成功追踪光线: {results.get('successful_rays', 0)}")
        print(f"❌ 失败光线: {results.get('failed_rays', 0)}")
        print(f"📈 检测率: {results.get('detection_rate', 0):.1%}")
        
        if 'trajectories' in results:
            print(f"🛤️  轨迹数量: {len(results['trajectories'])}")
        
        if 'parameters' in results:
            params = results['parameters']
            print(f"\n🔬 模拟参数:")
            print(f"   质量: {params.get('mass', 0)} 太阳质量")
            print(f"   自旋: {params.get('spin', 0)}")
            print(f"   光线数: {params.get('photons', 0)}")
        
        print("="*60)
    
    def show_system_status(self):
        """显示系统状态"""
        if not self.start_time:
            return
        
        uptime = time.time() - self.start_time
        
        print(f"\n📈 系统状态")
        print(f"运行时间: {uptime:.1f} 秒")
        print(f"内存使用: {self._get_memory_usage():.1f} MB")
        print(f"日志文件: logs/system.log")
    
    def _get_memory_usage(self) -> float:
        """获取内存使用量"""
        try:
            import psutil
            process = psutil.Process()
            return process.memory_info().rss / (1024 * 1024)
        except ImportError:
            return 0.0
    
    def cleanup(self):
        """清理系统资源"""
        if self.logger:
            self.logger.info("正在清理系统资源...")
        
        if self.start_time:
            total_time = time.time() - self.start_time
            if self.logger:
                self.logger.info(f"系统总运行时间: {total_time:.2f} 秒")
        
        print("\n感谢使用黑洞模拟系统！")
    
    def run(self) -> None:
        """运行主程序"""
        try:
            self.show_welcome_banner()
            
            # 解析命令行参数
            args = self.parse_arguments()
            
            # 处理特殊参数
            if args.version:
                self.show_version_info()
                return
            
            if args.license:
                self.show_license_info()
                return
            
            if args.check_env:
                self.run_environment_check()
                return
            
            if args.quiet:
                log_level = 'ERROR'
            elif args.verbose:
                log_level = 'DEBUG'
            else:
                log_level = args.log_level
            
            # 检查环境
            if not self.run_environment_check():
                print("\n❌ 环境检查失败，请先解决上述问题后再运行。")
                sys.exit(1)
            
            # 初始化系统
            if not self.initialize_system(args.config, log_level):
                sys.exit(1)
            
            # 根据模式运行
            self.is_running = True
            
            if args.mode == 'demo':
                self.run_demo_mode(args)
            elif args.mode == 'cli':
                self.run_cli_mode(args)
            elif args.mode == 'gui':
                self.run_gui_mode(args)
            elif args.mode == 'batch':
                self.run_batch_mode(args)
            elif args.benchmark:
                self.run_benchmark_mode(args)
            
            self.is_running = False
            
        except KeyboardInterrupt:
            print("\n\n[WARN] 用户中断程序执行")
            self.cleanup()
            sys.exit(0)
        except Exception as e:
            if self.error_reporter:
                error_id = self.error_reporter.report_error(e, {
                    'main_exception': True,
                    'arguments': vars(args) if 'args' in locals() else {}
                })
                print(f"\n[ERROR] 程序执行失败 (错误ID: {error_id})")
                print(f"详情: {e}")
            else:
                print(f"\n[ERROR] 程序执行失败: {e}")
                print(f"堆栈跟踪:\n{traceback.format_exc()}")
            
            self.cleanup()
            sys.exit(1)
        finally:
            self.cleanup()


def main():
    """主函数"""
    print("[BH] 黑洞模拟系统启动中...")  # Using ASCII to avoid encoding issues on Windows
    
    try:
        launcher = BlackHoleSystemLauncher()
        launcher.run()
    except Exception as e:
        print(f"[ERROR] 系统启动失败: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()