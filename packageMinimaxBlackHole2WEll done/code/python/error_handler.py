"""
错误处理和异常管理模块
提供完整的错误处理和异常管理功能
"""

import logging
import traceback
import sys
import os
import time
import functools
from typing import Any, Dict, List, Optional, Callable, Type, Union, Tuple
from dataclasses import dataclass, field
from enum import Enum
import threading
import weakref


# 错误严重程度
class ErrorSeverity(Enum):
    """错误严重程度"""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


# 错误类型
class ErrorType(Enum):
    """错误类型"""
    LIBRARY_LOAD_ERROR = "LIBRARY_LOAD_ERROR"
    FUNCTION_CALL_ERROR = "FUNCTION_CALL_ERROR"
    DATA_CONVERSION_ERROR = "DATA_CONVERSION_ERROR"
    MEMORY_ERROR = "MEMORY_ERROR"
    TIMEOUT_ERROR = "TIMEOUT_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    SYSTEM_ERROR = "SYSTEM_ERROR"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"


@dataclass
class ErrorInfo:
    """错误信息数据类"""
    error_type: ErrorType
    message: str
    severity: ErrorSeverity
    timestamp: float = field(default_factory=time.time)
    context: Dict[str, Any] = field(default_factory=dict)
    stack_trace: str = ""
    error_id: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'error_id': self.error_id,
            'error_type': self.error_type.value,
            'message': self.message,
            'severity': self.severity.value,
            'timestamp': self.timestamp,
            'context': self.context,
            'stack_trace': self.stack_trace
        }


class ErrorHandler:
    """
    错误处理器
    负责错误捕获、记录、分析和处理
    """
    
    def __init__(self, max_errors: int = 1000):
        """
        初始化错误处理器
        
        Args:
            max_errors: 最大保存的错误数量
        """
        self.max_errors = max_errors
        self.error_history: List[ErrorInfo] = []
        self.error_counts: Dict[ErrorType, int] = {}
        self.error_lock = threading.Lock()
        self.logger = logging.getLogger(__name__)
        self._generate_error_id_counter = 0
        
        # 配置日志记录器
        self._setup_logging()
    
    def _setup_logging(self):
        """设置日志记录"""
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def _generate_error_id(self) -> str:
        """生成错误ID"""
        self._generate_error_id_counter += 1
        return f"ERR_{int(time.time())}_{self._generate_error_id_counter}"
    
    def handle_error(self, 
                    error: Exception, 
                    error_type: ErrorType,
                    severity: ErrorSeverity = ErrorSeverity.MEDIUM,
                    context: Optional[Dict[str, Any]] = None) -> ErrorInfo:
        """
        处理错误
        
        Args:
            error: 异常对象
            error_type: 错误类型
            severity: 严重程度
            context: 上下文信息
            
        Returns:
            错误信息对象
        """
        with self.error_lock:
            # 创建错误信息
            error_info = ErrorInfo(
                error_type=error_type,
                message=str(error),
                severity=severity,
                context=context or {},
                stack_trace=traceback.format_exc(),
                error_id=self._generate_error_id()
            )
            
            # 添加到历史记录
            self.error_history.append(error_info)
            
            # 维护错误计数
            self.error_counts[error_type] = self.error_counts.get(error_type, 0) + 1
            
            # 限制历史记录大小
            if len(self.error_history) > self.max_errors:
                self.error_history = self.error_history[-self.max_errors:]
            
            # 记录日志
            self._log_error(error_info)
            
            return error_info
    
    def _log_error(self, error_info: ErrorInfo):
        """记录错误到日志"""
        log_message = f"[{error_info.error_id}] {error_info.error_type.value}: {error_info.message}"
        
        if error_info.context:
            log_message += f" Context: {error_info.context}"
        
        if error_info.severity == ErrorSeverity.CRITICAL:
            self.logger.critical(log_message)
        elif error_info.severity == ErrorSeverity.HIGH:
            self.logger.error(log_message)
        elif error_info.severity == ErrorSeverity.MEDIUM:
            self.logger.warning(log_message)
        else:
            self.logger.info(log_message)
        
        # 对于高严重性错误，记录堆栈跟踪
        if error_info.severity in [ErrorSeverity.HIGH, ErrorSeverity.CRITICAL]:
            self.logger.debug(error_info.stack_trace)
    
    def handle_library_error(self, error: Exception, library_path: str) -> ErrorInfo:
        """处理库加载错误"""
        return self.handle_error(
            error,
            ErrorType.LIBRARY_LOAD_ERROR,
            ErrorSeverity.HIGH,
            {'library_path': library_path}
        )
    
    def handle_function_error(self, error: Exception, function_name: str, args: Any = None) -> ErrorInfo:
        """处理函数调用错误"""
        return self.handle_error(
            error,
            ErrorType.FUNCTION_CALL_ERROR,
            ErrorSeverity.MEDIUM,
            {
                'function_name': function_name,
                'arguments': str(args) if args is not None else None
            }
        )
    
    def handle_conversion_error(self, error: Exception, source_type: str, target_type: str) -> ErrorInfo:
        """处理数据转换错误"""
        return self.handle_error(
            error,
            ErrorType.DATA_CONVERSION_ERROR,
            ErrorSeverity.MEDIUM,
            {
                'source_type': source_type,
                'target_type': target_type
            }
        )
    
    def handle_memory_error(self, error: Exception, size: Optional[int] = None) -> ErrorInfo:
        """处理内存错误"""
        return self.handle_error(
            error,
            ErrorType.MEMORY_ERROR,
            ErrorSeverity.HIGH,
            {'requested_size': size}
        )
    
    def handle_timeout_error(self, error: Exception, timeout: float) -> ErrorInfo:
        """处理超时错误"""
        return self.handle_error(
            error,
            ErrorType.TIMEOUT_ERROR,
            ErrorSeverity.MEDIUM,
            {'timeout_seconds': timeout}
        )
    
    def get_error_statistics(self) -> Dict[str, Any]:
        """获取错误统计信息"""
        with self.error_lock:
            return {
                'total_errors': len(self.error_history),
                'error_counts_by_type': {k.value: v for k, v in self.error_counts.items()},
                'recent_errors': [e.to_dict() for e in self.error_history[-10:]],
                'most_common_error': max(self.error_counts.items(), key=lambda x: x[1])[0].value if self.error_counts else None
            }
    
    def clear_error_history(self):
        """清空错误历史"""
        with self.error_lock:
            self.error_history.clear()
            self.error_counts.clear()
    
    def get_recent_errors(self, count: int = 10) -> List[ErrorInfo]:
        """获取最近的错误"""
        with self.error_lock:
            return self.error_history[-count:] if self.error_history else []
    
    def has_critical_errors(self) -> bool:
        """检查是否有严重错误"""
        with self.error_lock:
            return any(e.severity == ErrorSeverity.CRITICAL for e in self.error_history)


def error_handler(error_type: ErrorType, 
                 severity: ErrorSeverity = ErrorSeverity.MEDIUM,
                 reraise: bool = True,
                 logger_name: Optional[str] = None):
    """
    错误处理装饰器
    
    Args:
        error_type: 错误类型
        severity: 严重程度
        reraise: 是否重新抛出异常
        logger_name: 记录器名称
    """
    def decorator(func: Callable) -> Callable:
        handler = ErrorHandler()
        if logger_name:
            handler.logger = logging.getLogger(logger_name)
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                context = {
                    'function': func.__name__,
                    'args': str(args)[:200],  # 限制长度
                    'kwargs': str(kwargs)[:200]
                }
                
                error_info = handler.handle_error(
                    e, error_type, severity, context
                )
                
                if reraise:
                    # 在原始异常上添加错误信息
                    e.add_note(f"错误ID: {error_info.error_id}")
                    raise
                else:
                    return None
        
        return wrapper
    return decorator


class RetryManager:
    """
    重试管理器
    提供自动重试机制
    """
    
    def __init__(self, 
                 max_retries: int = 3,
                 base_delay: float = 1.0,
                 max_delay: float = 60.0,
                 backoff_factor: float = 2.0):
        """
        初始化重试管理器
        
        Args:
            max_retries: 最大重试次数
            base_delay: 基础延迟时间（秒）
            max_delay: 最大延迟时间（秒）
            backoff_factor: 退避因子
        """
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_delay = max_delay
        self.backoff_factor = backoff_factor
        self.logger = logging.getLogger(__name__)
    
    def retry_with_backoff(self, 
                          func: Callable,
                          *args,
                          exceptions: Tuple[Type[Exception], ...] = (Exception,),
                          **kwargs) -> Any:
        """
        带退避的重试
        
        Args:
            func: 要重试的函数
            *args: 函数参数
            exceptions: 需要重试的异常类型
            **kwargs: 函数关键字参数
            
        Returns:
            函数返回值
        """
        last_exception = None
        
        for attempt in range(self.max_retries + 1):
            try:
                return func(*args, **kwargs)
            except exceptions as e:
                last_exception = e
                
                if attempt == self.max_retries:
                    break
                
                # 计算延迟时间
                delay = min(
                    self.base_delay * (self.backoff_factor ** attempt),
                    self.max_delay
                )
                
                self.logger.warning(
                    f"重试第 {attempt + 1}/{self.max_retries} 次，"
                    f"延迟 {delay:.2f} 秒，原因: {e}"
                )
                
                time.sleep(delay)
        
        # 所有重试都失败了
        raise last_exception


class CircuitBreaker:
    """
    熔断器
    用于在错误率过高时暂停调用
    """
    
    def __init__(self,
                 failure_threshold: int = 5,
                 recovery_timeout: int = 60,
                 expected_exception: Type[Exception] = Exception):
        """
        初始化熔断器
        
        Args:
            failure_threshold: 失败阈值
            recovery_timeout: 恢复超时时间（秒）
            expected_exception: 预期的异常类型
        """
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception
        
        self.failure_count = 0
        self.last_failure_time = None
        self.state = 'CLOSED'  # CLOSED, OPEN, HALF_OPEN
        self.logger = logging.getLogger(__name__)
        self.lock = threading.Lock()
    
    def call(self, func: Callable, *args, **kwargs) -> Any:
        """
        通过熔断器调用函数
        
        Args:
            func: 要调用的函数
            *args: 函数参数
            **kwargs: 函数关键字参数
            
        Returns:
            函数返回值
        """
        with self.lock:
            if self.state == 'OPEN':
                if self._should_attempt_reset():
                    self.state = 'HALF_OPEN'
                    self.logger.info("熔断器状态变为半开")
                else:
                    raise Exception("熔断器开启，调用被拒绝")
            
            try:
                result = func(*args, **kwargs)
                self._on_success()
                return result
            
            except self.expected_exception as e:
                self._on_failure()
                raise
    
    def _should_attempt_reset(self) -> bool:
        """检查是否应该尝试重置"""
        return (self.last_failure_time is not None and
                time.time() - self.last_failure_time >= self.recovery_timeout)
    
    def _on_success(self):
        """成功回调"""
        self.failure_count = 0
        self.state = 'CLOSED'
        self.logger.debug("熔断器状态变为关闭")
    
    def _on_failure(self):
        """失败回调"""
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = 'OPEN'
            self.logger.warning(f"熔断器开启，当前失败次数: {self.failure_count}")
        else:
            self.logger.debug(f"熔断器继续监控，当前失败次数: {self.failure_count}")
    
    def get_state(self) -> Dict[str, Any]:
        """获取熔断器状态"""
        return {
            'state': self.state,
            'failure_count': self.failure_count,
            'failure_threshold': self.failure_threshold,
            'last_failure_time': self.last_failure_time
        }


# 预定义的错误处理器实例
default_error_handler = ErrorHandler()
default_retry_manager = RetryManager()
default_circuit_breaker = CircuitBreaker()