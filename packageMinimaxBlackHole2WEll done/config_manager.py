#!/usr/bin/env python3
"""
配置文件管理器
Configuration Manager

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional, Union
import logging
import configparser


class ConfigManager:
    """配置文件管理器"""
    
    DEFAULT_CONFIG = {
        # 物理参数
        'physics': {
            'mass': 1.0,              # 黑洞质量 (太阳质量)
            'spin': 0.0,              # 自旋参数 a (0-0.999)
            'distance': 1.0,          # 观测者距离
            'inclination': 0.0        # 倾角
        },
        
        # 模拟参数
        'simulation': {
            'photons': 1000,          # 光线数量
            'max_steps': 10000,       # 最大积分步数
            'step_size': 0.01,        # 积分步长
            'accuracy': 1e-6,         # 计算精度
            'time_limit': 300.0,      # 最大计算时间 (秒)
            'initial_radius': 10.0,   # 初始半径
            'detection_radius': 100.0 # 检测半径
        },
        
        # 输出参数
        'output': {
            'format': 'json',         # 输出格式
            'save_trajectories': True, # 保存轨迹
            'save_visualization': True, # 保存可视化
            'dpi': 300,               # 图像DPI
            'colormap': 'viridis'     # 颜色映射
        },
        
        # 日志参数
        'logging': {
            'level': 'INFO',          # 日志级别
            'file': 'logs/system.log', # 日志文件
            'console_output': True,   # 控制台输出
            'max_size': 10485760,     # 最大文件大小 (10MB)
            'backup_count': 5         # 备份文件数量
        },
        
        # 界面参数
        'ui': {
            'theme': 'default',       # 界面主题
            'window_size': [1200, 800], # 窗口大小
            'auto_save': True,        # 自动保存
            'auto_save_interval': 300, # 自动保存间隔 (秒)
            'recent_files': []        # 最近文件列表
        },
        
        # 高级参数
        'advanced': {
            'parallel_threads': 4,    # 并行线程数
            'memory_limit': 2048,     # 内存限制 (MB)
            'cache_enabled': True,    # 启用缓存
            'optimization_level': 1   # 优化级别 (0-2)
        }
    }
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化配置管理器
        
        Args:
            config_path: 配置文件路径，如果为None则使用默认配置
        """
        self.config_path = config_path
        self.config = self.DEFAULT_CONFIG.copy()
        self.logger = logging.getLogger(__name__)
        
        # 创建必要的目录
        self._create_directories()
        
        # 加载配置文件
        if config_path and os.path.exists(config_path):
            self.load_config(config_path)
        else:
            self._load_default_config()
    
    def _create_directories(self) -> None:
        """创建必要的目录"""
        directories = ['logs', 'output', 'cache', 'config']
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
    
    def _load_default_config(self) -> None:
        """加载默认配置"""
        default_config_path = Path('config/default.json')
        
        if default_config_path.exists():
            try:
                self.load_config(str(default_config_path))
                self.logger.info("已加载默认配置文件")
            except Exception as e:
                self.logger.warning(f"加载默认配置文件失败: {e}")
                self.logger.info("使用内置默认配置")
        else:
            # 保存默认配置到文件
            self.save_config(str(default_config_path))
            self.logger.info("已生成默认配置文件")
    
    def load_config(self, config_path: str) -> None:
        """
        从文件加载配置
        
        Args:
            config_path: 配置文件路径
        """
        try:
            config_path = Path(config_path)
            
            if config_path.suffix.lower() == '.json':
                with open(config_path, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
            elif config_path.suffix.lower() in ['.ini', '.cfg', '.conf']:
                loaded_config = self._load_ini_config(config_path)
            else:
                raise ValueError(f"不支持的配置文件格式: {config_path.suffix}")
            
            # 合并配置
            self._merge_config(loaded_config)
            
            self.logger.info(f"已加载配置文件: {config_path}")
            
        except Exception as e:
            self.logger.error(f"加载配置文件失败: {e}")
            raise
    
    def _load_ini_config(self, config_path: Path) -> Dict[str, Any]:
        """加载INI格式配置"""
        config = configparser.ConfigParser()
        config.read(config_path, encoding='utf-8')
        
        result = {}
        for section_name in config.sections():
            result[section_name] = {}
            for key, value in config[section_name].items():
                # 尝试转换为适当的类型
                try:
                    # 尝试转换为数字
                    if '.' in value:
                        result[section_name][key] = float(value)
                    else:
                        result[section_name][key] = int(value)
                except ValueError:
                    # 如果不是数字，保持字符串
                    result[section_name][key] = value
        
        return result
    
    def _merge_config(self, new_config: Dict[str, Any]) -> None:
        """合并配置"""
        def merge_dict(base: Dict, update: Dict) -> Dict:
            for key, value in update.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    merge_dict(base[key], value)
                else:
                    base[key] = value
            return base
        
        self.config = merge_dict(self.config.copy(), new_config)
    
    def save_config(self, config_path: Optional[str] = None) -> None:
        """
        保存配置到文件
        
        Args:
            config_path: 配置文件路径，如果为None则使用初始化时的路径
        """
        if config_path is None:
            if self.config_path:
                config_path = self.config_path
            else:
                config_path = 'config/current.json'
        
        try:
            config_path = Path(config_path)
            config_path.parent.mkdir(parents=True, exist_ok=True)
            
            if config_path.suffix.lower() == '.json':
                with open(config_path, 'w', encoding='utf-8') as f:
                    json.dump(self.config, f, indent=2, ensure_ascii=False)
            else:
                raise ValueError(f"不支持的配置文件格式: {config_path.suffix}")
            
            self.logger.info(f"配置已保存到: {config_path}")
            
        except Exception as e:
            self.logger.error(f"保存配置文件失败: {e}")
            raise
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值
        
        Args:
            key: 配置键，支持点号分隔的嵌套键，如 'physics.mass'
            default: 默认值
        
        Returns:
            配置值
        """
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any) -> None:
        """
        设置配置值
        
        Args:
            key: 配置键，支持点号分隔的嵌套键
            value: 配置值
        """
        keys = key.split('.')
        config = self.config
        
        # 导航到父级字典
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        # 设置值
        config[keys[-1]] = value
    
    def update(self, new_config: Dict[str, Any]) -> None:
        """
        批量更新配置
        
        Args:
            new_config: 新的配置字典
        """
        self._merge_config(new_config)
    
    def get_all(self) -> Dict[str, Any]:
        """获取所有配置"""
        return self.config.copy()
    
    def reset(self) -> None:
        """重置为默认配置"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.logger.info("配置已重置为默认值")
    
    def validate(self) -> bool:
        """
        验证配置的有效性
        
        Returns:
            配置是否有效
        """
        try:
            # 验证物理参数
            mass = self.get('physics.mass')
            if not isinstance(mass, (int, float)) or mass <= 0:
                raise ValueError("黑洞质量必须是正数")
            
            spin = self.get('physics.spin')
            if not isinstance(spin, (int, float)) or not 0 <= spin < 1:
                raise ValueError("自旋参数必须在 [0, 1) 范围内")
            
            # 验证模拟参数
            photons = self.get('simulation.photons')
            if not isinstance(photons, int) or photons <= 0:
                raise ValueError("光线数量必须是正整数")
            
            max_steps = self.get('simulation.max_steps')
            if not isinstance(max_steps, int) or max_steps <= 0:
                raise ValueError("最大步数必须是正整数")
            
            step_size = self.get('simulation.step_size')
            if not isinstance(step_size, (int, float)) or step_size <= 0:
                raise ValueError("步长必须是正数")
            
            # 验证输出参数
            formats = ['json', 'png', 'pdf', 'svg']
            output_format = self.get('output.format')
            if output_format not in formats:
                raise ValueError(f"输出格式必须是以下之一: {formats}")
            
            # 验证日志参数
            log_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR']
            log_level = self.get('logging.level')
            if log_level not in log_levels:
                raise ValueError(f"日志级别必须是以下之一: {log_levels}")
            
            self.logger.info("配置验证通过")
            return True
            
        except Exception as e:
            self.logger.error(f"配置验证失败: {e}")
            return False
    
    def get_ui_config(self) -> Dict[str, Any]:
        """获取UI相关配置"""
        return {
            'theme': self.get('ui.theme'),
            'window_size': self.get('ui.window_size'),
            'auto_save': self.get('ui.auto_save'),
            'recent_files': self.get('ui.recent_files', [])
        }
    
    def add_recent_file(self, file_path: str) -> None:
        """
        添加最近使用的文件
        
        Args:
            file_path: 文件路径
        """
        recent_files = self.get('ui.recent_files', [])
        
        # 移除已存在的相同文件
        if file_path in recent_files:
            recent_files.remove(file_path)
        
        # 添加到开头
        recent_files.insert(0, file_path)
        
        # 保持最多10个文件
        recent_files = recent_files[:10]
        
        self.set('ui.recent_files', recent_files)
    
    def export_config(self, export_path: str, sections: Optional[list] = None) -> None:
        """
        导出配置到文件
        
        Args:
            export_path: 导出路径
            sections: 要导出的配置段，如果为None则导出全部
        """
        if sections is None:
            config_to_export = self.config
        else:
            config_to_export = {}
            for section in sections:
                if section in self.config:
                    config_to_export[section] = self.config[section]
        
        export_path = Path(export_path)
        export_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(export_path, 'w', encoding='utf-8') as f:
            json.dump(config_to_export, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"配置已导出到: {export_path}")
    
    def import_config(self, import_path: str, sections: Optional[list] = None) -> None:
        """
        从文件导入配置
        
        Args:
            import_path: 导入文件路径
            sections: 要导入的配置段，如果为None则导入全部
        """
        with open(import_path, 'r', encoding='utf-8') as f:
            imported_config = json.load(f)
        
        if sections is not None:
            # 只导入指定的段
            filtered_config = {}
            for section in sections:
                if section in imported_config:
                    filtered_config[section] = imported_config[section]
            imported_config = filtered_config
        
        self._merge_config(imported_config)
        self.logger.info(f"配置已从 {import_path} 导入")


def create_config_template(output_path: str = 'config/config_template.json') -> None:
    """
    创建配置模板文件
    
    Args:
        output_path: 输出路径
    """
    template = ConfigManager.DEFAULT_CONFIG.copy()
    
    # 添加注释说明
    template['_description'] = {
        'physics': '物理参数配置',
        'simulation': '模拟参数配置',
        'output': '输出参数配置',
        'logging': '日志参数配置',
        'ui': '用户界面参数配置',
        'advanced': '高级参数配置'
    }
    
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(template, f, indent=2, ensure_ascii=False)
    
    print(f"配置模板已创建: {output_path}")


if __name__ == '__main__':
    # 创建配置模板
    create_config_template()
    
    # 测试配置管理器
    config = ConfigManager()
    
    print("当前配置:")
    print(json.dumps(config.get_all(), indent=2, ensure_ascii=False))
    
    print("\n物理参数:")
    print(f"质量: {config.get('physics.mass')} 太阳质量")
    print(f"自旋: {config.get('physics.spin')}")
    
    # 验证配置
    if config.validate():
        print("\n配置验证通过")
    else:
        print("\n配置验证失败")