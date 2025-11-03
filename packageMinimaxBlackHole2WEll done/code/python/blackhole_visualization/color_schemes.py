"""
专业科学可视化色彩方案
为黑洞和天体物理可视化设计的高质量色彩方案
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap, ListedColormap
from typing import Dict, List, Tuple, Optional, Union
from dataclasses import dataclass


@dataclass
class ColorSchemeConfig:
    """色彩方案配置"""
    name: str
    description: str
    primary_colors: List[str]
    accent_colors: List[str]
    background_color: str = '#000000'
    text_color: str = '#FFFFFF'


class ColorSchemes:
    """专业科学可视化色彩方案集合"""
    
    def __init__(self):
        """初始化色彩方案集合"""
        self.schemes = self._create_color_schemes()
    
    def _create_color_schemes(self) -> Dict[str, ColorSchemeConfig]:
        """创建所有色彩方案"""
        schemes = {}
        
        # 方案1: 深空主题 - 黑洞主题
        schemes['black_hole_deep_space'] = ColorSchemeConfig(
            name='black_hole_deep_space',
            description='深空黑洞主题 - 适合黑洞和宇宙现象可视化',
            primary_colors=[
                '#000000',  # 纯黑 - 事件视界
                '#0a0a0a',  # 极深灰
                '#1a1a2e',  # 深蓝灰
                '#16213e',  # 深蓝
                '#0f3460',  # 深蓝
                '#533483',  # 深紫
                '#7209b7',  # 紫色
                '#f72585',  # 洋红
                '#ff006e',  # 深粉红
                '#ffbe0b',  # 黄色
                '#fb5607',  # 橙色
                '#ffd60a'   # 金黄
            ],
            accent_colors=[
                '#ff6b35',  # 橙红 - 光子球
                '#4a90e2',  # 蓝色 - 吸积盘
                '#e74c3c',  # 红色 - 时空弯曲
                '#f39c12',  # 橙黄 - 高温区域
                '#9b59b6',  # 紫色 - 引力透镜
                '#1abc9c'   # 青色 - 磁场
            ],
            background_color='#000011',
            text_color='#FFFFFF'
        )
        
        # 方案2: 科学仪器主题
        schemes['scientific_instrument'] = ColorSchemeConfig(
            name='scientific_instrument',
            description='科学仪器主题 - 适合数据分析和科学展示',
            primary_colors=[
                '#2c3e50',  # 深蓝灰
                '#34495e',  # 蓝灰
                '#4a5568',  # 中性灰
                '#718096',  # 浅灰
                '#a0aec0',  # 很浅灰
                '#cbd5e0',  # 极浅灰
                '#e2e8f0',  # 几乎白
                '#f7fafc',  # 近白
                '#ffffff',  # 纯白
                '#e53e3e',  # 红色
                '#3182ce',  # 蓝色
                '#38a169'   # 绿色
            ],
            accent_colors=[
                '#d69e2e',  # 金黄
                '#805ad5',  # 紫色
                '#dd6b20',  # 橙红
                '#319795',  # 青色
                '#e53e3e',  # 红色警告
                '#38a169'   # 绿色确认
            ],
            background_color='#f7fafc',
            text_color='#2d3748'
        )
        
        # 方案3: 温度映射
        schemes['temperature_mapping'] = ColorSchemeConfig(
            name='temperature_mapping',
            description='温度映射 - 适合显示温度分布和热效应',
            primary_colors=[
                '#000080',  # 深蓝 - 低温
                '#0000ff',  # 蓝色
                '#00ffff',  # 青色
                '#00ff00',  # 绿色
                '#ffff00',  # 黄色
                '#ff8000',  # 橙色
                '#ff0000',  # 红色
                '#800000',  # 深红 - 高温
                '#ffffff'   # 白色 - 极高温
            ],
            accent_colors=[
                '#ff6b35',  # 橙红
                '#ffd700',  # 金黄
                '#ff4500',  # 橙红
                '#dc143c',  # 深红
                '#8b0000',  # 暗红
                '#ff1493'   # 深粉红
            ],
            background_color='#000033',
            text_color='#ffffff'
        )
        
        # 方案4: 磁场和引力
        schemes['field_visualization'] = ColorSchemeConfig(
            name='field_visualization',
            description='场可视化 - 适合显示电磁场和引力场',
            primary_colors=[
                '#000000',  # 黑 - 零场强
                '#1a1a1a',  # 极深灰
                '#333333',  # 深灰
                '#4d4d4d',  # 灰
                '#666666',  # 中灰
                '#808080',  # 中性灰
                '#999999',  # 浅灰
                '#b3b3b3',  # 很浅灰
                '#cccccc',  # 极浅灰
                '#0066cc',  # 蓝色 - 正场
                '#cc0000',  # 红色 - 负场
                '#00cc00'   # 绿色 - 零场
            ],
            accent_colors=[
                '#ff6600',  # 橙红
                '#9933ff',  # 紫色
                '#00cccc',  # 青色
                '#ffff00',  # 黄色
                '#ff00ff',  # 洋红
                '#00ff00'   # 绿色
            ],
            background_color='#000000',
            text_color='#ffffff'
        )
        
        # 方案5: 现代简洁
        schemes['modern_clean'] = ColorSchemeConfig(
            name='modern_clean',
            description='现代简洁 - 适合学术论文和现代演示',
            primary_colors=[
                '#f8f9fa',  # 近白
                '#e9ecef',  # 浅灰
                '#dee2e6',  # 中浅灰
                '#ced4da',  # 中灰
                '#adb5bd',  # 深中灰
                '#6c757d',  # 深灰
                '#495057',  # 很深灰
                '#343a40',  # 极深灰
                '#212529',  # 几乎黑
                '#007bff',  # 蓝色
                '#28a745',  # 绿色
                '#dc3545'   # 红色
            ],
            accent_colors=[
                '#ffc107',  # 黄色
                '#17a2b8',  # 青色
                '#fd7e14',  # 橙色
                '#6f42c1',  # 紫色
                '#20c997',  # 薄荷绿
                '#e83e8c'   # 粉红
            ],
            background_color='#ffffff',
            text_color='#212529'
        )
        
        return schemes
    
    def get_scheme(self, name: str) -> ColorSchemeConfig:
        """获取指定的色彩方案"""
        if name not in self.schemes:
            available = ', '.join(self.schemes.keys())
            raise ValueError(f"色彩方案 '{name}' 不存在。可用方案: {available}")
        return self.schemes[name]
    
    def list_schemes(self) -> List[str]:
        """列出所有可用方案"""
        return list(self.schemes.keys())
    
    def create_custom_colormap(self, 
                              colors: List[str], 
                              name: str = 'custom',
                              n_colors: int = 256,
                              gamma: float = 1.0) -> LinearSegmentedColormap:
        """
        创建自定义颜色映射
        
        Args:
            colors: 颜色列表
            name: 颜色映射名称
            n_colors: 颜色数量
            gamma: gamma校正值
            
        Returns:
            LinearSegmentedColormap对象
        """
        # 将hex颜色转换为RGB
        rgb_colors = [mcolors.to_rgb(color) for color in colors]
        
        # 如果指定了gamma，进行gamma校正
        if gamma != 1.0:
            rgb_colors = [(r**gamma, g**gamma, b**gamma) for r, g, b in rgb_colors]
        
        # 创建颜色映射
        cmap = LinearSegmentedColormap.from_list(name, rgb_colors, N=n_colors)
        return cmap
    
    def get_diverging_colormap(self, 
                              center_color: str = '#ffffff',
                              negative_color: str = '#0000ff',
                              positive_color: str = '#ff0000',
                              name: str = 'diverging') -> LinearSegmentedColormap:
        """
        创建发散型颜色映射 (用于显示正负值)
        
        Args:
            center_color: 中间颜色
            negative_color: 负值颜色
            positive_color: 正值颜色
            name: 颜色映射名称
            
        Returns:
            LinearSegmentedColormap对象
        """
        colors = [negative_color, center_color, positive_color]
        return self.create_custom_colormap(colors, name)
    
    def get_temperature_colormap(self, 
                                style: str = 'inferno',
                                name: str = 'temperature') -> LinearSegmentedColormap:
        """
        获取温度映射
        
        Args:
            style: 样式 ('inferno', 'plasma', 'viridis', 'magma')
            name: 颜色映射名称
            
        Returns:
            LinearSegmentedColormap对象
        """
        # 使用matplotlib内置的温度映射
        builtin_cmaps = {
            'inferno': plt.cm.inferno,
            'plasma': plt.cm.plasma,
            'viridis': plt.cm.viridis,
            'magma': plt.cm.magma,
            'hot': plt.cm.hot,
            'cool': plt.cm.cool,
            'coolwarm': plt.cm.coolwarm
        }
        
        if style in builtin_cmaps:
            return builtin_cmaps[style]
        else:
            # 自定义温度映射
            colors = ['#000080', '#0000ff', '#00ffff', '#00ff00', 
                     '#ffff00', '#ff8000', '#ff0000', '#ffffff']
            return self.create_custom_colormap(colors, name)
    
    def get_field_strength_colormap(self, 
                                   negative_color: str = '#0066cc',
                                   positive_color: str = '#cc0000',
                                   name: str = 'field_strength') -> LinearSegmentedColormap:
        """
        获取场强映射 (双极性)
        
        Args:
            negative_color: 负场强颜色
            positive_color: 正场强颜色
            name: 颜色映射名称
            
        Returns:
            LinearSegmentedColormap对象
        """
        colors = [negative_color, '#333333', positive_color]
        return self.create_custom_colormap(colors, name)
    
    def get_black_hole_colormap(self, 
                               event_horizon_color: str = '#000000',
                               photon_sphere_color: str = '#ff6b35',
                               accretion_disk_color: str = '#4a90e2',
                               background_color: str = '#000011',
                               name: str = 'black_hole') -> LinearSegmentedColormap:
        """
        创建黑洞专用颜色映射
        
        Args:
            event_horizon_color: 事件视界颜色
            photon_sphere_color: 光子球颜色
            accretion_disk_color: 吸积盘颜色
            background_color: 背景颜色
            name: 颜色映射名称
            
        Returns:
            LinearSegmentedColormap对象
        """
        colors = [
            background_color,
            event_horizon_color,
            '#1a1a2e',
            photon_sphere_color,
            accretion_disk_color,
            '#ffbe0b',
            '#ffffff'
        ]
        return self.create_custom_colormap(colors, name, gamma=0.8)
    
    def apply_scheme_to_figure(self, 
                              fig: plt.Figure,
                              scheme_name: str,
                              alpha: float = 1.0) -> None:
        """
        将色彩方案应用到图形
        
        Args:
            fig: matplotlib图形对象
            scheme_name: 色彩方案名称
            alpha: 透明度
        """
        scheme = self.get_scheme(scheme_name)
        
        # 设置图形背景
        fig.patch.set_facecolor(scheme.background_color)
        
        # 更新颜色循环
        colors = scheme.primary_colors + scheme.accent_colors
        if hasattr(fig, 'set_prop_cycle'):
            fig.set_prop_cycle(color=colors)
        
        # 设置文字颜色
        for ax in fig.axes:
            ax.set_facecolor(scheme.background_color)
            ax.tick_params(colors=scheme.text_color)
            ax.xaxis.label.set_color(scheme.text_color)
            ax.yaxis.label.set_color(scheme.text_color)
            ax.title.set_color(scheme.text_color)
            
            # 设置网格颜色
            ax.grid(True, alpha=0.3 * alpha, color=scheme.text_color, linestyle='--')
            
            # 设置边框颜色
            for spine in ax.spines.values():
                spine.set_color(scheme.text_color)
    
    def create_color_palette_display(self, 
                                    scheme_name: str,
                                    figsize: Tuple[int, int] = (12, 8)) -> plt.Figure:
        """
        创建颜色方案显示图
        
        Args:
            scheme_name: 色彩方案名称
            figsize: 图形尺寸
            
        Returns:
            matplotlib图形对象
        """
        scheme = self.get_scheme(scheme_name)
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize, dpi=150)
        fig.suptitle(f'色彩方案: {scheme.name}', fontsize=16, fontweight='bold')
        
        # 显示主色调
        n_primary = len(scheme.primary_colors)
        for i, color in enumerate(scheme.primary_colors):
            rect1 = patches.Rectangle((i, 0), 1, 1, facecolor=color, 
                                    edgecolor='white', linewidth=2)
            ax1.add_patch(rect1)
            ax1.text(i + 0.5, 0.5, f'{color}', ha='center', va='center',
                    fontsize=8, color='white' if self._is_dark_color(color) else 'black',
                    fontweight='bold')
        
        ax1.set_xlim(0, n_primary)
        ax1.set_ylim(0, 1)
        ax1.set_title('主色调')
        ax1.set_xticks([])
        ax1.set_yticks([])
        
        # 显示强调色
        n_accent = len(scheme.accent_colors)
        for i, color in enumerate(scheme.accent_colors):
            rect2 = patches.Rectangle((i, 0), 1, 1, facecolor=color,
                                    edgecolor='white', linewidth=2)
            ax2.add_patch(rect2)
            ax2.text(i + 0.5, 0.5, f'{color}', ha='center', va='center',
                    fontsize=8, color='white' if self._is_dark_color(color) else 'black',
                    fontweight='bold')
        
        ax2.set_xlim(0, n_accent)
        ax2.set_ylim(0, 1)
        ax2.set_title('强调色')
        ax2.set_xticks([])
        ax2.set_yticks([])
        
        plt.tight_layout()
        return fig
    
    def _is_dark_color(self, color: str) -> bool:
        """判断是否为深色"""
        rgb = mcolors.to_rgb(color)
        luminance = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]
        return luminance < 0.5
    
    def export_scheme_to_css(self, scheme_name: str, filename: str) -> None:
        """
        将色彩方案导出为CSS文件
        
        Args:
            scheme_name: 色彩方案名称
            filename: 输出文件名
        """
        scheme = self.get_scheme(scheme_name)
        
        css_content = f"""/* {scheme.name} 色彩方案 */
/* {scheme.description} */

:root {{
    --primary-color: {scheme.primary_colors[0]};
    --secondary-color: {scheme.primary_colors[1]};
    --accent-color: {scheme.accent_colors[0]};
    --background-color: {scheme.background_color};
    --text-color: {scheme.text_color};
}}

.scheme-{scheme_name} {{
    background-color: var(--background-color);
    color: var(--text-color);
}}

.scheme-{scheme_name} .primary {{
    color: var(--primary-color);
}}

.scheme-{scheme_name} .accent {{
    color: var(--accent-color);
}}

/* 主要颜色 */
"""
        
        for i, color in enumerate(scheme.primary_colors):
            css_content += f".scheme-{scheme_name} .primary-{i} {{ color: {color}; }}\n"
        
        for i, color in enumerate(scheme.accent_colors):
            css_content += f".scheme-{scheme_name} .accent-{i} {{ color: {color}; }}\n"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(css_content)


# 预定义的科学可视化色彩映射
class ScientificColormaps:
    """预定义的科学可视化颜色映射"""
    
    @staticmethod
    def black_hole_cmap() -> LinearSegmentedColormap:
        """黑洞专用颜色映射"""
        colors = ['#000011', '#000000', '#1a1a2e', '#16213e', '#533483', 
                 '#7209b7', '#f72585', '#ff006e', '#ffbe0b', '#fb5607', '#ffffff']
        return LinearSegmentedColormap.from_list('black_hole', colors)
    
    @staticmethod
    def spacetime_curvature_cmap() -> LinearSegmentedColormap:
        """时空弯曲颜色映射"""
        colors = ['#000000', '#2c3e50', '#3498db', '#e74c3c', '#f39c12', '#ffffff']
        return LinearSegmentedColormap.from_list('spacetime_curvature', colors)
    
    @staticmethod
    def temperature_cmap() -> LinearSegmentedColormap:
        """温度分布颜色映射"""
        colors = ['#000080', '#0000ff', '#00ffff', '#00ff00', '#ffff00', 
                 '#ff8000', '#ff0000', '#800000', '#ffffff']
        return LinearSegmentedColormap.from_list('temperature', colors)
    
    @staticmethod
    def field_strength_cmap() -> LinearSegmentedColormap:
        """场强颜色映射"""
        colors = ['#0066cc', '#333333', '#ffffff', '#cc0000', '#ff0000']
        return LinearSegmentedColormap.from_list('field_strength', colors)
    
    @staticmethod
    def accretion_disk_cmap() -> LinearSegmentedColormap:
        """吸积盘颜色映射"""
        colors = ['#1a1a2e', '#16213e', '#533483', '#4a90e2', '#ffbe0b', '#ffffff']
        return LinearSegmentedColormap.from_list('accretion_disk', colors)
    
    @staticmethod
    def energy_levels_cmap() -> LinearSegmentedColormap:
        """能级颜色映射"""
        colors = ['#2c3e50', '#3498db', '#1abc9c', '#f1c40f', '#e67e22', '#e74c3c']
        return LinearSegmentedColormap.from_list('energy_levels', colors)


# 使用示例
if __name__ == "__main__":
    # 创建色彩方案管理器
    schemes = ColorSchemes()
    
    # 列出所有可用方案
    print("可用色彩方案:")
    for scheme_name in schemes.list_schemes():
        scheme = schemes.get_scheme(scheme_name)
        print(f"  {scheme_name}: {scheme.description}")
    
    # 创建黑洞颜色映射
    bh_cmap = ScientificColormaps.black_hole_cmap()
    print(f"\n已创建黑洞颜色映射: {bh_cmap.name}")
    
    # 导出色彩方案到CSS
    schemes.export_scheme_to_css('black_hole_deep_space', 'black_hole_scheme.css')
    print("已导出黑洞主题CSS文件")
    
    # 创建颜色方案显示图
    fig = schemes.create_color_palette_display('black_hole_deep_space')
    plt.savefig('color_scheme_display.png', dpi=300, bbox_inches='tight')
    print("已保存颜色方案显示图")
    plt.close()