"""
黑洞可视化核心模块
使用matplotlib最佳实践实现的Python黑洞可视化系统

主要功能：
1. 黑洞渲染系统（事件视界、奇点、光子球）
2. matplotlib非交互模式配置
3. 字体设置和跨平台兼容
4. 高质量渲染和色彩方案
5. 核心可视化类和接口

作者: 黑洞可视化系统
版本: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "黑洞可视化团队"

# 导入核心类和函数
from .matplotlib_config import MatplotlibConfig, setup_matplotlib
from .black_hole_renderer import (
    BlackHoleRenderer, 
    BlackHoleParams, 
    ColorScheme
)
from .color_schemes import (
    ColorSchemes, 
    ScientificColormaps,
    ColorSchemeConfig
)
from .visualization_core import BlackHoleVisualization

# 版本信息
__all__ = [
    'MatplotlibConfig',
    'setup_matplotlib',
    'BlackHoleRenderer',
    'BlackHoleParams', 
    'ColorScheme',
    'ColorSchemes',
    'ScientificColormaps',
    'ColorSchemeConfig',
    'BlackHoleVisualization'
]

# 模块元数据
module_info = {
    'version': __version__,
    'author': __author__,
    'description': '专业黑洞可视化系统',
    'features': [
        '黑洞物理特征渲染',
        '高质量matplotlib配置',
        '跨平台字体支持',
        '专业科学色彩方案',
        '统一API接口',
        '3D可视化支持',
        '时间演化动画',
        '参数导入导出'
    ],
    'requirements': [
        'numpy>=1.20.0',
        'matplotlib>=3.5.0',
        'pathlib'
    ],
    'compatibility': {
        'python': '>=3.8',
        'platforms': ['Windows', 'macOS', 'Linux'],
        'backends': ['Agg (推荐)', 'SVG', 'PDF']
    }
}

def get_version():
    """获取版本号"""
    return __version__

def get_module_info():
    """获取模块信息"""
    return module_info

def check_dependencies():
    """检查依赖项"""
    import sys
    missing_deps = []
    
    try:
        import numpy
        numpy_version = numpy.__version__
    except ImportError:
        missing_deps.append('numpy')
    
    try:
        import matplotlib
        mpl_version = matplotlib.__version__
    except ImportError:
        missing_deps.append('matplotlib')
    
    return {
        'all_installed': len(missing_deps) == 0,
        'missing_dependencies': missing_deps,
        'numpy_version': numpy.__version__ if 'numpy' not in missing_deps else None,
        'matplotlib_version': matplotlib.__version__ if 'matplotlib' not in missing_deps else None,
        'python_version': f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    }

# 使用示例函数
def quick_start_example():
    """
    快速开始示例
    
    Returns:
        dict: 示例结果
    """
    # 导入模块
    from visualization_core import BlackHoleVisualization
    
    # 创建可视化系统
    vis = BlackHoleVisualization()
    
    # 生成可视化
    results = vis.create_comprehensive_visualization(
        mass=1.0,
        save_output=True,
        filename_prefix="quick_start"
    )
    
    return {
        'success': True,
        'files_created': list(results.keys()),
        'visualization': vis
    }

def demo_all_features():
    """
    演示所有功能
    
    Returns:
        dict: 演示结果
    """
    from visualization_core import BlackHoleVisualization
    
    vis = BlackHoleVisualization()
    
    results = {}
    
    # 1. 基本可视化
    print("1. 生成基本黑洞可视化...")
    results['basic'] = vis.create_comprehensive_visualization(
        mass=1.0,
        save_output=True,
        filename_prefix="demo_basic"
    )
    
    # 2. 不同质量比较
    print("2. 生成质量比较图...")
    results['comparison'] = vis.create_comparison_plot(
        masses=[0.5, 1.0, 2.0, 5.0],
        save_output=True
    )
    
    # 3. 导出参数
    print("3. 导出参数...")
    results['parameters'] = vis.export_parameters("demo_parameters.json")
    
    # 4. 展示系统信息
    print("4. 系统信息:")
    info = vis.get_system_info()
    for key, value in info.items():
        print(f"   {key}: {type(value).__name__}")
    
    return {
        'success': True,
        'demo_results': results,
        'system_info': info
    }

# 模块初始化时的提示
if __name__ != "__main__":
    # 检查依赖
    dep_status = check_dependencies()
    if not dep_status['all_installed']:
        import warnings
        warnings.warn(
            f"缺少依赖项: {', '.join(dep_status['missing_dependencies'])}。"
            "请使用 pip install 安装这些依赖项。",
            UserWarning
        )
    
    # 设置模块信息
    __doc_info__ = f"""
黑洞可视化核心模块 v{__version__}

这是一个专业的黑洞物理可视化系统，使用matplotlib实现高质量的科学可视化。
支持黑洞的事件视界、光子球、吸积盘等物理特征的可视化。

主要特色：
- 物理精确的黑洞渲染
- 高质量图形输出（300 DPI+）
- 专业科学色彩方案
- 跨平台兼容性
- 统一的API接口

更多信息请查看模块文档或运行示例。
    """