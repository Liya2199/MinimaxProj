#!/usr/bin/env python3
"""
日志记录和错误报告系统
Logging and Error Reporting System

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import logging
import logging.handlers
import sys
import os
import traceback
from pathlib import Path
from typing import Optional, Dict, Any, List
from datetime import datetime
import json


class ColoredFormatter(logging.Formatter):
    """带颜色的日志格式化器"""
    
    # ANSI颜色代码
    COLORS = {
        'DEBUG': '\033[36m',    # 青色
        'INFO': '\033[32m',     # 绿色
        'WARNING': '\033[33m',  # 黄色
        'ERROR': '\033[31m',    # 红色
        'CRITICAL': '\033[35m', # 紫色
    }
    RESET = '\033[0m'
    
    def format(self, record):
        # 添加颜色
        if record.levelname in self.COLORS:
            record.levelname = f"{self.COLORS[record.levelname]}{record.levelname}{self.RESET}"
        
        return super().format(record)


class ErrorReporter:
    """错误报告器"""
    
    def __init__(self, log_dir: str = 'logs'):
        """
        初始化错误报告器
        
        Args:
            log_dir: 日志目录
        """
        self.log_dir = Path(log_dir)
        self.error_reports = []
        self.crash_reports = []
        
        # 创建日志目录
        self.log_dir.mkdir(parents=True, exist_ok=True)
    
    def report_error(self, error: Exception, context: Optional[Dict[str, Any]] = None) -> str:
        """
        报告错误
        
        Args:
            error: 异常对象
            context: 错误上下文信息
        
        Returns:
            错误报告ID
        """
        report_id = f"ERROR_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
        
        report = {
            'id': report_id,
            'timestamp': datetime.now().isoformat(),
            'type': 'error',
            'error_type': type(error).__name__,
            'error_message': str(error),
            'traceback': traceback.format_exc(),
            'context': context or {},
            'system_info': self._get_system_info()
        }
        
        self.error_reports.append(report)
        
        # 保存错误报告
        self._save_error_report(report)
        
        return report_id
    
    def report_crash(self, error: Exception, user_info: Optional[str] = None) -> str:
        """
        报告程序崩溃
        
        Args:
            error: 异常对象
            user_info: 用户额外信息
        
        Returns:
            崩溃报告ID
        """
        report_id = f"CRASH_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
        
        report = {
            'id': report_id,
            'timestamp': datetime.now().isoformat(),
            'type': 'crash',
            'error_type': type(error).__name__,
            'error_message': str(error),
            'traceback': traceback.format_exc(),
            'user_info': user_info,
            'system_info': self._get_system_info(),
            'memory_usage': self._get_memory_usage()
        }
        
        self.crash_reports.append(report)
        
        # 保存崩溃报告
        self._save_crash_report(report)
        
        return report_id
    
    def _save_error_report(self, report: Dict[str, Any]) -> None:
        """保存错误报告"""
        error_file = self.log_dir / f"{report['id']}_error.json"
        
        try:
            with open(error_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"保存错误报告失败: {e}")
    
    def _save_crash_report(self, report: Dict[str, Any]) -> None:
        """保存崩溃报告"""
        crash_file = self.log_dir / f"{report['id']}_crash.json"
        
        try:
            with open(crash_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"保存崩溃报告失败: {e}")
    
    def _get_system_info(self) -> Dict[str, str]:
        """获取系统信息"""
        import platform
        
        info = {
            'platform': platform.platform(),
            'python_version': sys.version,
            'working_directory': os.getcwd()
        }
        
        # 尝试添加psutil信息（可选）
        try:
            import psutil
            info['cpu_count'] = str(psutil.cpu_count())
            info['memory_total'] = f"{psutil.virtual_memory().total // (1024**3)} GB"
            info['disk_usage'] = f"{psutil.disk_usage('/').percent}%"
        except ImportError:
            info['cpu_count'] = 'N/A (psutil未安装)'
            info['memory_total'] = 'N/A (psutil未安装)'
            info['disk_usage'] = 'N/A (psutil未安装)'
        
        return info
    
    def _get_memory_usage(self) -> Dict[str, Any]:
        """获取内存使用信息"""
        import gc
        
        try:
            import psutil
            process = psutil.Process()
            memory_info = process.memory_info()
            memory_percent = process.memory_percent()
        except ImportError:
            # psutil不可用时的模拟数据
            memory_info = type('MemoryInfo', (), {'rss': 0, 'vms': 0})()
            memory_percent = 0.0
        
        gc_stats = gc.get_stats()
        
        return {
            'rss': memory_info.rss if hasattr(memory_info, 'rss') else 0,  # 物理内存
            'vms': memory_info.vms if hasattr(memory_info, 'vms') else 0,  # 虚拟内存
            'percent': memory_percent,
            'gc_collections': [stat['collections'] for stat in gc_stats],
            'gc_collected': sum(stat['collected'] for stat in gc_stats),
            'note': 'psutil不可用，使用基础监控' if 'psutil' not in globals() else ''
        }
    
    def get_recent_errors(self, count: int = 10) -> List[Dict[str, Any]]:
        """获取最近的错误报告"""
        return self.error_reports[-count:]
    
    def get_recent_crashes(self, count: int = 10) -> List[Dict[str, Any]]:
        """获取最近的崩溃报告"""
        return self.crash_reports[-count:]
    
    def generate_error_summary(self) -> str:
        """生成错误摘要"""
        if not self.error_reports:
            return "暂无错误报告"
        
        error_types = {}
        for report in self.error_reports:
            error_type = report['error_type']
            error_types[error_type] = error_types.get(error_type, 0) + 1
        
        summary = "错误摘要:\n"
        for error_type, count in sorted(error_types.items(), key=lambda x: x[1], reverse=True):
            summary += f"  {error_type}: {count} 次\n"
        
        return summary


class PerformanceLogger:
    """性能日志记录器"""
    
    def __init__(self, logger: logging.Logger):
        """
        初始化性能日志记录器
        
        Args:
            logger: 日志记录器
        """
        self.logger = logger
        self.performance_data = []
    
    def log_function_call(self, func_name: str, execution_time: float, 
                         memory_usage: Optional[float] = None) -> None:
        """
        记录函数调用性能
        
        Args:
            func_name: 函数名
            execution_time: 执行时间(秒)
            memory_usage: 内存使用(MB)
        """
        performance_record = {
            'timestamp': datetime.now().isoformat(),
            'function': func_name,
            'execution_time': execution_time,
            'memory_usage': memory_usage
        }
        
        self.performance_data.append(performance_record)
        
        # 记录到日志
        self.logger.info(
            f"函数 {func_name} 执行完成，耗时: {execution_time:.3f}秒"
            + (f"，内存: {memory_usage:.2f}MB" if memory_usage else "")
        )
    
    def log_memory_usage(self, context: str) -> float:
        """
        记录内存使用情况
        
        Args:
            context: 上下文信息
        
        Returns:
            当前内存使用量(MB)
        """
        try:
            import psutil
            process = psutil.Process()
            memory_mb = process.memory_info().rss / (1024 * 1024)
            
            self.logger.debug(f"内存使用 ({context}): {memory_mb:.2f} MB")
            return memory_mb
            
        except ImportError:
            self.logger.warning("psutil 未安装，无法记录内存使用")
            return 0.0
    
    def get_performance_summary(self) -> str:
        """获取性能摘要"""
        if not self.performance_data:
            return "暂无性能数据"
        
        # 计算统计信息
        execution_times = [record['execution_time'] for record in self.performance_data]
        avg_time = sum(execution_times) / len(execution_times)
        max_time = max(execution_times)
        min_time = min(execution_times)
        
        summary = f"性能摘要:\n"
        summary += f"  函数调用次数: {len(self.performance_data)}\n"
        summary += f"  平均执行时间: {avg_time:.3f}秒\n"
        summary += f"  最长执行时间: {max_time:.3f}秒\n"
        summary += f"  最短执行时间: {min_time:.3f}秒\n"
        
        return summary


def setup_logger(name: str = "BlackHoleSimulator", 
                log_level: str = "INFO",
                log_file: Optional[str] = None,
                console_output: bool = True,
                max_size: int = 10 * 1024 * 1024,  # 10MB
                backup_count: int = 5) -> logging.Logger:
    """
    设置日志记录器
    
    Args:
        name: 记录器名称
        log_level: 日志级别
        log_file: 日志文件路径
        console_output: 是否输出到控制台
        max_size: 最大文件大小
        backup_count: 备份文件数量
    
    Returns:
        配置好的日志记录器
    """
    # 创建日志记录器
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # 清除现有的处理器
    logger.handlers.clear()
    
    # 创建格式化器
    detailed_formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        fmt='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    
    color_formatter = ColoredFormatter(
        fmt='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    
    # 文件处理器
    if log_file:
        # 确保日志目录存在
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 轮转文件处理器
        file_handler = logging.handlers.RotatingFileHandler(
            log_file, 
            maxBytes=max_size, 
            backupCount=backup_count,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(detailed_formatter)
        logger.addHandler(file_handler)
    
    # 控制台处理器
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(getattr(logging, log_level.upper()))
        
        # 根据日志级别选择格式化器
        if log_level.upper() == 'DEBUG':
            console_handler.setFormatter(color_formatter)
        else:
            console_handler.setFormatter(simple_formatter)
        
        logger.addHandler(console_handler)
    
    # 添加过滤器以减少冗余日志
    class DuplicateFilter:
        """重复日志过滤器"""
        def __init__(self):
            self.last_log = None
            self.count = 0
        
        def filter(self, record):
            log_key = (record.levelno, record.getMessage())
            if log_key == self.last_log:
                self.count += 1
                return False
            else:
                if self.count > 0:
                    logger.debug(f"(重复 {self.count} 次)")
                self.last_log = log_key
                self.count = 0
                return True
    
    logger.addFilter(DuplicateFilter())
    
    return logger


def setup_error_reporting(log_dir: str = 'logs') -> ErrorReporter:
    """
    设置错误报告系统
    
    Args:
        log_dir: 日志目录
    
    Returns:
        错误报告器
    """
    return ErrorReporter(log_dir)


def setup_performance_logging(logger: logging.Logger) -> PerformanceLogger:
    """
    设置性能日志记录
    
    Args:
        logger: 日志记录器
    
    Returns:
        性能日志记录器
    """
    return PerformanceLogger(logger)


def with_logging(func):
    """函数装饰器：自动记录函数调用和异常"""
    def wrapper(*args, **kwargs):
        logger = logging.getLogger(func.__module__)
        
        try:
            logger.debug(f"开始执行函数: {func.__name__}")
            
            # 记录开始时间
            import time
            start_time = time.time()
            
            # 执行函数
            result = func(*args, **kwargs)
            
            # 记录执行时间
            execution_time = time.time() - start_time
            logger.debug(f"函数 {func.__name__} 执行完成，耗时: {execution_time:.3f}秒")
            
            return result
            
        except Exception as e:
            logger.error(f"函数 {func.__name__} 执行失败: {e}")
            logger.debug(f"异常详情:\n{traceback.format_exc()}")
            raise
    
    return wrapper


def log_exception(logger: logging.Logger, context: str = ""):
    """异常日志装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.error(f"{context} - {str(e)}")
                logger.debug(f"异常详情:\n{traceback.format_exc()}")
                raise
        return wrapper
    return decorator


if __name__ == '__main__':
    # 测试日志系统
    print("测试日志系统...")
    
    # 设置日志
    logger = setup_logger(
        name="TestLogger",
        log_level="DEBUG",
        log_file="logs/test.log",
        console_output=True
    )
    
    # 设置错误报告
    error_reporter = setup_error_reporting("logs")
    
    # 设置性能日志
    perf_logger = setup_performance_logging(logger)
    
    # 测试不同级别的日志
    logger.debug("这是一条调试信息")
    logger.info("这是一条信息")
    logger.warning("这是一条警告")
    logger.error("这是一条错误")
    
    # 测试性能记录
    import time
    time.sleep(0.1)
    perf_logger.log_function_call("test_function", 0.1)
    perf_logger.log_memory_usage("测试内存使用")
    
    # 测试错误报告
    try:
        raise ValueError("测试错误")
    except Exception as e:
        error_id = error_reporter.report_error(e, {"test": True})
        print(f"错误报告ID: {error_id}")
    
    # 生成摘要
    print("\n" + "="*50)
    print(perf_logger.get_performance_summary())
    print(error_reporter.generate_error_summary())