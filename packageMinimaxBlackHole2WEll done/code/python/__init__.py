#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞3D可视化模块
Black Hole 3D Visualization Module

一个基于Python和matplotlib的完整黑洞3D可视化系统
支持黑洞渲染、光线轨迹追踪和交互式控制功能

主要模块:
- blackhole_3d_renderer: 3D可视化渲染引擎
- light_ray_tracer: 光线轨迹追踪计算
- black_hole_physics: 黑洞物理参数计算
- interactive_controller: 交互式控制界面
- export_manager: 多格式导出功能

使用方法:
    from blackhole_3d_renderer import BlackHole3DRenderer
    renderer = BlackHole3DRenderer()
    renderer.run_interactive()

版本: 1.0.0
作者: 黑洞可视化团队
许可证: MIT
"""

__version__ = "1.0.0"
__author__ = "黑洞可视化团队"
__email__ = "blackhole-viz@example.com"
__license__ = "MIT"

# 导入主要类和函数
from .blackhole_3d_renderer import BlackHole3DRenderer
from .light_ray_tracer import LightRayTracer
from .black_hole_physics import BlackHolePhysics
from .interactive_controller import InteractiveController
from .export_manager import ExportManager
from .main import BlackHoleVisualizationSuite

# 定义可导出的公共API
__all__ = [
    'BlackHole3DRenderer',
    'LightRayTracer', 
    'BlackHolePhysics',
    'InteractiveController',
    'ExportManager',
    'BlackHoleVisualizationSuite',
    '__version__',
    '__author__',
    '__license__'
]

# 模块信息
MODULE_INFO = {
    'name': '黑洞3D可视化模块',
    'version': __version__,
    'description': '基于Python和matplotlib的黑洞3D可视化系统',
    'features': [
        '3D黑洞渲染',
        '光线轨迹追踪',
        '物理参数计算',
        '交互式控制',
        '多格式导出',
        '立体视觉效果'
    ],
    'dependencies': [
        'numpy',
        'matplotlib', 
        'scipy',
        'ipywidgets (可选)'
    ]
}

def get_module_info():
    """获取模块信息"""
    return MODULE_INFO.copy()

def quick_start():
    """快速开始示例"""
    print("=== 黑洞3D可视化快速开始 ===")
    
    try:
        # 基础导入测试
        print("1. 测试核心模块导入...")
        from .blackhole_3d_renderer import BlackHole3DRenderer
        from .black_hole_physics import BlackHolePhysics
        
        print("✓ 模块导入成功")
        
        # 创建简单示例
        print("\n2. 创建基础渲染器...")
        renderer = BlackHole3DRenderer()
        print("✓ 渲染器创建成功")
        
        # 物理计算示例
        print("\n3. 测试物理计算...")
        physics = BlackHolePhysics()
        sag_info = physics.get_black_hole_info('sagittarius_a')
        if sag_info:
            print(f"✓ 人马座A*计算成功，史瓦西半径: {physics.format_scientific_number(sag_info['schwarzschild_radius_m']/1000)} km")
        
        print("\n=== 快速开始测试完成 ===")
        print("您现在可以开始使用黑洞3D可视化模块了！")
        print("\n推荐使用方式:")
        print("1. 运行示例: python examples.py")
        print("2. 交互模式: python main.py --mode interactive")
        print("3. 综合演示: python main.py --mode demo")
        
        return True
        
    except ImportError as e:
        print(f"✗ 模块导入失败: {e}")
        print("请确保已安装所需依赖:")
        print("pip install numpy matplotlib scipy")
        return False
    except Exception as e:
        print(f"✗ 测试过程中出错: {e}")
        return False

def check_dependencies():
    """检查依赖包是否已安装"""
    print("=== 依赖包检查 ===")
    
    required_packages = {
        'numpy': 'NumPy - 数值计算基础',
        'matplotlib': 'Matplotlib - 图形绘制',
        'scipy': 'SciPy - 科学计算'
    }
    
    optional_packages = {
        'ipywidgets': 'IPywidgets - Jupyter交互控件',
        'pandas': 'Pandas - 数据处理',
        'seaborn': 'Seaborn - 统计可视化',
        'plotly': 'Plotly - 交互式图表'
    }
    
    all_good = True
    
    # 检查必需依赖
    print("检查必需依赖:")
    for package, description in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {package}: {description}")
        except ImportError:
            print(f"✗ {package}: {description} - 未安装")
            all_good = False
    
    # 检查可选依赖
    print("\n检查可选依赖:")
    for package, description in optional_packages.items():
        try:
            __import__(package)
            print(f"✓ {package}: {description}")
        except ImportError:
            print(f"- {package}: {description} - 未安装 (可选)")
    
    if all_good:
        print("\n✓ 所有必需依赖已安装，可以正常使用")
    else:
        print("\n✗ 部分依赖未安装，请运行:")
        print("pip install numpy matplotlib scipy")
    
    return all_good

# 在模块导入时自动检查依赖
try:
    check_dependencies()
except:
    pass  # 忽略检查失败，不影响模块导入