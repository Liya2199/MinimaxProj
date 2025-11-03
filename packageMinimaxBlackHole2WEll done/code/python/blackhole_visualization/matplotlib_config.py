"""
Matplotlib配置模块
实现非交互模式配置和最佳实践设置
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional


class MatplotlibConfig:
    """Matplotlib配置管理类"""
    
    def __init__(self, dpi: int = 300, figsize: tuple = (12, 8)):
        """
        初始化matplotlib配置
        
        Args:
            dpi: 图片分辨率，默认300 DPI
            figsize: 图片尺寸，默认(12, 8)英寸
        """
        self.dpi = dpi
        self.figsize = figsize
        self._configure_backend()
        self._setup_directories()
    
    def _configure_backend(self):
        """配置matplotlib后端为非交互模式"""
        # 设置Agg后端用于非交互模式图像生成
        matplotlib.use('Agg')
        
        # 禁用交互式功能
        plt.ioff()
        
        # 设置警告处理
        matplotlib.set_loglevel('WARNING')
    
    def _setup_directories(self):
        """创建输出目录"""
        self.output_dir = Path("output")
        self.output_dir.mkdir(exist_ok=True)
        
        # 设置matplotlib缓存目录
        cache_dir = Path.home() / ".matplotlib"
        cache_dir.mkdir(exist_ok=True)
    
    def get_system_fonts(self) -> Dict[str, str]:
        """获取系统可用字体"""
        import platform
        
        system = platform.system().lower()
        font_families = {
            'DejaVu Sans': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
            'Liberation Sans': '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
            'Arial': 'C:/Windows/Fonts/arial.ttf' if system == 'windows' else '/usr/share/fonts/truetype/arial.ttf',
            'Times New Roman': 'C:/Windows/Fonts/times.ttf' if system == 'windows' else '/usr/share/fonts/truetype/times.ttf'
        }
        
        available_fonts = {}
        for font_name, font_path in font_families.items():
            if os.path.exists(font_path):
                available_fonts[font_name] = font_path
        
        # 添加matplotlib默认字体
        available_fonts['Matplotlib Default'] = 'matplotlib'
        
        return available_fonts
    
    def configure_fonts(self, 
                       main_font: str = 'DejaVu Sans',
                       math_font: str = 'stix',
                       size: int = 12) -> None:
        """
        配置字体设置
        
        Args:
            main_font: 主字体名称
            math_font: 数学字体
            size: 字体大小
        """
        # 获取可用的matplotlib字体
        available_fonts = self.get_system_fonts()
        
        if main_font in available_fonts and available_fonts[main_font] != 'matplotlib':
            # 使用系统字体
            font_path = available_fonts[main_font]
            font_prop = matplotlib.font_manager.FontProperties(fname=font_path)
            matplotlib.rcParams['font.family'] = font_prop.get_name()
        else:
            # 使用matplotlib默认字体
            matplotlib.rcParams['font.family'] = 'DejaVu Sans'
        
        # 数学字体设置
        matplotlib.rcParams['mathtext.fontset'] = math_font
        matplotlib.rcParams['mathtext.default'] = 'regular'
        
        # 字体大小
        matplotlib.rcParams['font.size'] = size
        matplotlib.rcParams['axes.titlesize'] = size + 2
        matplotlib.rcParams['axes.labelsize'] = size
        matplotlib.rcParams['xtick.labelsize'] = size - 1
        matplotlib.rcParams['ytick.labelsize'] = size - 1
        matplotlib.rcParams['legend.fontsize'] = size - 1
        
        # 设置全局字体属性
        matplotlib.rcParams['font.sans-serif'] = [
            'DejaVu Sans', 'Liberation Sans', 'Arial', 'Helvetica'
        ]
    
    def configure_quality(self,
                         dpi: Optional[int] = None,
                         figure_format: str = 'png',
                         transparent: bool = False) -> None:
        """
        配置高质量渲染参数
        
        Args:
            dpi: 分辨率
            figure_format: 图片格式
            transparent: 是否透明背景
        """
        if dpi is not None:
            self.dpi = dpi
        
        # 高质量设置
        matplotlib.rcParams['figure.dpi'] = self.dpi
        matplotlib.rcParams['savefig.dpi'] = self.dpi
        matplotlib.rcParams['savefig.format'] = figure_format
        matplotlib.rcParams['savefig.bbox'] = 'tight'
        matplotlib.rcParams['savefig.transparent'] = transparent
        
        # 抗锯齿设置
        matplotlib.rcParams['text.antialiased'] = True
        matplotlib.rcParams['lines.antialiased'] = True
        matplotlib.rcParams['patch.antialiased'] = True
        matplotlib.rcParams['image.interpolation'] = 'bilinear'
        matplotlib.rcParams['image.cmap'] = 'viridis'
        
        # 高质量渲染
        matplotlib.rcParams['figure.facecolor'] = 'white'
        matplotlib.rcParams['axes.facecolor'] = 'white'
        matplotlib.rcParams['axes.grid'] = True
        matplotlib.rcParams['grid.alpha'] = 0.3
        matplotlib.rcParams['grid.linewidth'] = 0.5
        
        # 改进的线条和标记
        matplotlib.rcParams['lines.linewidth'] = 1.5
        matplotlib.rcParams['lines.markersize'] = 6
        matplotlib.rcParams['patch.linewidth'] = 1.0
        matplotlib.rcParams['axes.linewidth'] = 1.0
    
    def create_figure(self, figsize: Optional[tuple] = None, **kwargs) -> plt.Figure:
        """
        创建高质量图形
        
        Args:
            figsize: 图形尺寸
            **kwargs: 其他参数
            
        Returns:
            matplotlib Figure对象
        """
        if figsize is None:
            figsize = self.figsize
        
        # 创建图形
        fig = plt.figure(figsize=figsize, dpi=self.dpi, **kwargs)
        
        # 设置图形背景
        fig.patch.set_facecolor('white')
        
        return fig
    
    def save_figure(self, fig: plt.Figure, filename: str, **kwargs) -> str:
        """
        保存图形到文件
        
        Args:
            fig: matplotlib Figure对象
            filename: 文件名
            **kwargs: 保存参数
            
        Returns:
            保存的文件路径
        """
        # 确保文件扩展名
        if not filename.endswith(('.png', '.pdf', '.svg', '.jpg', '.jpeg')):
            filename += '.png'
        
        filepath = self.output_dir / filename
        
        # 保存参数
        save_kwargs = {
            'dpi': self.dpi,
            'bbox_inches': 'tight',
            'facecolor': 'white',
            'edgecolor': 'none',
            'format': None  # 根据文件名自动检测
        }
        save_kwargs.update(kwargs)
        
        # 保存图形
        fig.savefig(filepath, **save_kwargs)
        plt.close(fig)
        
        return str(filepath)
    
    def get_config_info(self) -> Dict[str, Any]:
        """获取当前配置信息"""
        return {
            'backend': matplotlib.get_backend(),
            'dpi': self.dpi,
            'figure_size': self.figsize,
            'font_family': matplotlib.rcParams['font.family'],
            'math_fontset': matplotlib.rcParams['mathtext.fontset'],
            'output_directory': str(self.output_dir),
            'available_fonts': self.get_system_fonts(),
            'quality_settings': {
                'antialiased': matplotlib.rcParams['text.antialiased'],
                'interpolation': matplotlib.rcParams['image.interpolation'],
                'save_format': matplotlib.rcParams['savefig.format']
            }
        }


def setup_matplotlib(dpi: int = 300, 
                    figsize: tuple = (12, 8),
                    main_font: str = 'DejaVu Sans',
                    math_font: str = 'stix',
                    font_size: int = 12) -> MatplotlibConfig:
    """
    快速设置matplotlib
    
    Args:
        dpi: 分辨率
        figsize: 图形尺寸
        main_font: 主字体
        math_font: 数学字体
        font_size: 字体大小
        
    Returns:
        MatplotlibConfig对象
    """
    config = MatplotlibConfig(dpi=dpi, figsize=figsize)
    config.configure_fonts(main_font=main_font, math_font=math_font, size=font_size)
    config.configure_quality(dpi=dpi)
    
    return config


# 使用示例
if __name__ == "__main__":
    # 配置matplotlib
    config = setup_matplotlib(dpi=300, figsize=(10, 8))
    
    # 创建测试图形
    fig = config.create_figure()
    ax = fig.add_subplot(111)
    
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    ax.plot(x, y, linewidth=2, label='sin(x)')
    ax.set_title('测试图形 - Matplotlib配置')
    ax.set_xlabel('X轴')
    ax.set_ylabel('Y轴')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # 保存图形
    filepath = config.save_figure(fig, 'test_config.png')
    print(f"图形已保存到: {filepath}")
    
    # 输出配置信息
    config_info = config.get_config_info()
    print("\n当前Matplotlib配置:")
    for key, value in config_info.items():
        print(f"{key}: {value}")