"""
光线轨迹动画系统配置文件
配置动画系统使用的各种参数和设置
"""

import numpy as np
from typing import Tuple, Dict, Any

class Config:
    """动画系统配置类"""
    
    # 物理参数
    SCHWARZSCHILD_RADIUS = 1.0  # 史瓦西半径
    MASS = 1.0  # 黑洞质量
    C = 1.0  # 光速（自然单位制）
    
    # 动画参数
    DEFAULT_FPS = 30  # 默认帧率
    DEFAULT_DURATION = 10.0  # 默认动画时长（秒）
    MAX_FRAME_COUNT = 3000  # 最大帧数
    
    # 光线参数
    RAY_COLORS = {
        'weak_deflection': '#00BFFF',  # 蓝色 - 弱偏转
        'strong_deflection': '#FF6347',  # 红色 - 强偏转
        'captured': '#8B0000',  # 深红色 - 捕获
        'escaped': '#32CD32',  # 绿色 - 逃逸
        'horizon': '#FF4500',  # 橙红色 - 事件视界
        'background': '#000000',  # 黑色 - 背景
        'trail': '#FFD700'  # 金色 - 轨迹
    }
    
    # 动画控制参数
    TRAIL_LENGTH = 100  # 轨迹显示长度
    POINT_SIZE = 5  # 光点大小
    LINE_WIDTH = 2  # 线条宽度
    TRAIL_OPACITY = 0.7  # 轨迹透明度
    
    # 物理模拟参数
    STEP_SIZE = 0.01  # 积分步长
    MAX_STEPS = 10000  # 最大步数
    TOLERANCE = 1e-8  # 容差
    BOUNDARY_RADIUS = 50.0  # 边界半径
    
    # 颜色方案
    COLOR_SCHEMES = {
        'classic': {
            'background': '#000000',
            'foreground': '#FFFFFF',
            'accent': '#FFD700'
        },
        'space': {
            'background': '#0B1426',
            'foreground': '#E6F3FF',
            'accent': '#4A90E2'
        },
        'neon': {
            'background': '#1A1A1A',
            'foreground': '#FFFFFF',
            'accent': '#00FFFF'
        }
    }
    
    # 界面参数
    WINDOW_SIZE = (1200, 800)  # 窗口大小
    CANVAS_SIZE = (800, 800)  # 画布大小
    MARGIN = 50  # 边距
    
    # 导出参数
    EXPORT_FORMATS = ['gif', 'mp4', 'avi']  # 支持的导出格式
    GIF_QUALITY = 10  # GIF质量（1-20，数字越小质量越高）
    MP4_BITRATE = 2000  # MP4比特率
    
    @classmethod
    def get_schwarzschild_metric(cls) -> Dict[str, Any]:
        """获取史瓦西度规参数"""
        return {
            'radius': cls.SCHWARZSCHILD_RADIUS,
            'mass': cls.MASS,
            'speed_of_light': cls.C
        }
    
    @classmethod
    def get_animation_settings(cls, fps: int = None, duration: float = None) -> Dict[str, Any]:
        """获取动画设置"""
        return {
            'fps': fps or cls.DEFAULT_FPS,
            'duration': duration or cls.DEFAULT_DURATION,
            'frame_count': int((duration or cls.DEFAULT_DURATION) * (fps or cls.DEFAULT_FPS)),
            'max_frame_count': cls.MAX_FRAME_COUNT
        }
    
    @classmethod
    def get_visual_settings(cls, scheme: str = 'classic') -> Dict[str, Any]:
        """获取视觉设置"""
        scheme_colors = cls.COLOR_SCHEMES.get(scheme, cls.COLOR_SCHEMES['classic'])
        return {
            'colors': cls.RAY_COLORS,
            'scheme': scheme_colors,
            'trail_length': cls.TRAIL_LENGTH,
            'point_size': cls.POINT_SIZE,
            'line_width': cls.LINE_WIDTH,
            'trail_opacity': cls.TRAIL_OPACITY
        }
    
    @classmethod
    def get_simulation_settings(cls) -> Dict[str, Any]:
        """获取物理模拟设置"""
        return {
            'step_size': cls.STEP_SIZE,
            'max_steps': cls.MAX_STEPS,
            'tolerance': cls.TOLERANCE,
            'boundary_radius': cls.BOUNDARY_RADIUS,
            'metric': cls.get_schwarzschild_metric()
        }