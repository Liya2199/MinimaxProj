"""
批量光线计算和并行处理模块
提供高性能的批量计算和并行处理功能
"""

import threading
import multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
import queue
import time
import math
import logging
from typing import Any, Dict, List, Optional, Callable, Tuple, Union
from dataclasses import dataclass
from enum import Enum
import numpy as np
from core import CppEngineInterface, FunctionCallError
from data_converter import DataConverter, Ray, Vector3D, GeodesicResult
from error_handler import ErrorHandler, ErrorType, ErrorSeverity
from performance import PerformanceOptimizer, memory_manager


class ProcessingMode(Enum):
    """处理模式"""
    SINGLE_THREAD = "SINGLE_THREAD"
    MULTI_THREAD = "MULTI_THREAD"
    MULTI_PROCESS = "MULTI_PROCESS"
    GPU_ACCELERATED = "GPU_ACCELERATED"


@dataclass
class BatchConfig:
    """批处理配置"""
    batch_size: int = 1000
    max_workers: int = mp.cpu_count()
    processing_mode: ProcessingMode = ProcessingMode.MULTI_THREAD
    timeout: Optional[float] = 300.0  # 5分钟
    memory_limit_mb: Optional[float] = None
    enable_progress: bool = True
    retry_count: int = 3


@dataclass
class ProcessingResult:
    """处理结果"""
    success_count: int = 0
    failure_count: int = 0
    total_items: int = 0
    processing_time: float = 0.0
    memory_usage_mb: float = 0.0
    errors: List[Dict[str, Any]] = None
    results: List[Any] = None
    
    def __post_init__(self):
        if self.errors is None:
            self.errors = []
        if self.results is None:
            self.results = []
    
    @property
    def success_rate(self) -> float:
        """成功率"""
        if self.total_items == 0:
            return 0.0
        return self.success_count / self.total_items * 100
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'success_count': self.success_count,
            'failure_count': self.failure_count,
            'total_items': self.total_items,
            'success_rate': self.success_rate,
            'processing_time': self.processing_time,
            'memory_usage_mb': self.memory_usage_mb,
            'error_count': len(self.errors),
            'results_count': len(self.results)
        }


class ProgressTracker:
    """进度跟踪器"""
    
    def __init__(self, total: int, description: str = "Processing"):
        """
        初始化进度跟踪器
        
        Args:
            total: 总任务数
            description: 描述信息
        """
        self.total = total
        self.completed = 0
        self.start_time = time.time()
        self.description = description
        self.logger = logging.getLogger(f"{__name__}.ProgressTracker")
        self._last_reported = 0
    
    def update(self, increment: int = 1):
        """更新进度"""
        self.completed += increment
        
        # 每10%报告一次进度
        progress_percent = (self.completed / self.total) * 100
        if progress_percent - self._last_reported >= 10:
            self._last_reported = progress_percent
            elapsed = time.time() - self.start_time
            if self.completed > 0:
                eta = (elapsed / self.completed) * (self.total - self.completed)
                self.logger.info(
                    f"{self.description}: {progress_percent:.1f}% "
                    f"({self.completed}/{self.total}) "
                    f"ETA: {eta:.1f}s"
                )
    
    def finish(self):
        """完成进度跟踪"""
        elapsed = time.time() - self.start_time
        self.logger.info(
            f"{self.description} 完成: "
            f"{self.total}/{self.total} (100%) "
            f"用时: {elapsed:.2f}s"
        )


class BatchCalculator:
    """
    批量计算器
    提供高效的批量光线计算功能
    """
    
    def __init__(self, 
                 engine: Optional[CppEngineInterface] = None,
                 config: Optional[BatchConfig] = None):
        """
        初始化批量计算器
        
        Args:
            engine: C++引擎接口
            config: 批处理配置
        """
        self.engine = engine or CppEngineInterface()
        self.config = config or BatchConfig()
        self.data_converter = DataConverter()
        self.error_handler = ErrorHandler()
        self.logger = logging.getLogger(f"{__name__}.BatchCalculator")
        
        # 性能统计
        self.total_processed = 0
        self.total_processing_time = 0.0
    
    def calculate_batch_rays(self, 
                           rays: List[Union[Ray, Dict, List[float]]],
                           config: Optional[BatchConfig] = None) -> ProcessingResult:
        """
        批量计算光线轨迹
        
        Args:
            rays: 光线列表
            config: 批处理配置
            
        Returns:
            处理结果
        """
        config = config or self.config
        start_time = time.time()
        
        # 验证输入
        validated_rays = self._validate_rays(rays)
        
        if not validated_rays:
            return ProcessingResult(
                total_items=len(rays),
                failure_count=len(rays),
                processing_time=time.time() - start_time
            )
        
        self.logger.info(f"开始批量计算光线: {len(validated_rays)} 条")
        
        # 创建进度跟踪器
        progress_tracker = ProgressTracker(
            len(validated_rays), 
            "批量光线计算"
        ) if config.enable_progress else None
        
        # 根据配置选择处理模式
        if config.processing_mode == ProcessingMode.SINGLE_THREAD:
            result = self._single_thread_process(validated_rays, config, progress_tracker)
        elif config.processing_mode == ProcessingMode.MULTI_THREAD:
            result = self._multi_thread_process(validated_rays, config, progress_tracker)
        elif config.processing_mode == ProcessingMode.MULTI_PROCESS:
            result = self._multi_process_process(validated_rays, config, progress_tracker)
        else:
            # 默认使用多线程
            result = self._multi_thread_process(validated_rays, config, progress_tracker)
        
        # 更新统计信息
        processing_time = time.time() - start_time
        result.processing_time = processing_time
        
        self.total_processed += result.success_count
        self.total_processing_time += processing_time
        
        # 记录结果
        self.logger.info(
            f"批量计算完成: {result.success_count}/{result.total_items} "
            f"成功率: {result.success_rate:.1f}% "
            f"用时: {processing_time:.2f}s"
        )
        
        return result
    
    def _validate_rays(self, rays: List[Union[Ray, Dict, List[float]]]) -> List[Ray]:
        """验证和标准化光线数据"""
        validated = []
        
        for i, ray in enumerate(rays):
            try:
                if isinstance(ray, Ray):
                    validated_ray = ray
                elif isinstance(ray, dict):
                    if 'position' in ray and 'direction' in ray:
                        validated_ray = Ray.from_dict(ray)
                    else:
                        raise ValueError(f"光线字典缺少必要字段")
                elif isinstance(ray, (list, tuple)):
                    if len(ray) >= 6:
                        validated_ray = Ray(
                            Vector3D(ray[0], ray[1], ray[2]),
                            Vector3D(ray[3], ray[4], ray[5]),
                            ray[6] if len(ray) > 6 else 1.0
                        )
                    else:
                        raise ValueError(f"光线列表长度不足: {len(ray)}")
                else:
                    raise TypeError(f"不支持的光线类型: {type(ray)}")
                
                validated.append(validated_ray)
            
            except Exception as e:
                error_info = self.error_handler.handle_error(
                    e, ErrorType.VALIDATION_ERROR, ErrorSeverity.MEDIUM,
                    {'ray_index': i, 'ray_type': type(ray).__name__}
                )
                
                # 继续处理其他光线
                continue
        
        return validated
    
    def _single_thread_process(self, 
                              rays: List[Ray], 
                              config: BatchConfig,
                              progress_tracker: Optional[ProgressTracker]) -> ProcessingResult:
        """单线程处理"""
        result = ProcessingResult(total_items=len(rays))
        
        try:
            # 使用C++引擎的批量计算功能
            positions = [ray.position.to_array() for ray in rays]
            directions = [ray.direction.to_array() for ray in rays]
            
            cpp_results = self.engine.calculate_batch_rays(positions, directions, config.batch_size)
            
            # 转换结果
            for i, cpp_result in enumerate(cpp_results):
                try:
                    geodesic_result = self._convert_cpp_result(cpp_result, rays[i])
                    result.results.append(geodesic_result)
                    result.success_count += 1
                except Exception as e:
                    error_info = self.error_handler.handle_error(
                        e, ErrorType.DATA_CONVERSION_ERROR, ErrorSeverity.MEDIUM,
                        {'ray_index': i}
                    )
                    result.errors.append(error_info.to_dict())
                    result.failure_count += 1
                
                if progress_tracker:
                    progress_tracker.update()
        
        except Exception as e:
            error_info = self.error_handler.handle_error(
                e, ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.HIGH,
                {'processing_mode': 'single_thread'}
            )
            result.errors.append(error_info.to_dict())
        
        if progress_tracker:
            progress_tracker.finish()
        
        return result
    
    def _multi_thread_process(self, 
                             rays: List[Ray], 
                             config: BatchConfig,
                             progress_tracker: Optional[ProgressTracker]) -> ProcessingResult:
        """多线程处理"""
        result = ProcessingResult(total_items=len(rays))
        
        # 将光线分批
        batches = self._create_batches(rays, config.batch_size)
        
        with ThreadPoolExecutor(max_workers=config.max_workers) as executor:
            # 提交批次任务
            future_to_batch = {
                executor.submit(self._process_batch, batch, config): i 
                for i, batch in enumerate(batches)
            }
            
            # 收集结果
            for future in as_completed(future_to_batch):
                batch_index = future_to_batch[future]
                try:
                    batch_result = future.result(timeout=config.timeout)
                    
                    # 合并结果
                    result.results.extend(batch_result.results)
                    result.success_count += batch_result.success_count
                    result.failure_count += batch_result.failure_count
                    result.errors.extend(batch_result.errors)
                    
                except Exception as e:
                    error_info = self.error_handler.handle_error(
                        e, ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.HIGH,
                        {'batch_index': batch_index, 'processing_mode': 'multi_thread'}
                    )
                    result.errors.append(error_info.to_dict())
                    result.failure_count += len(batches[batch_index])
                
                if progress_tracker:
                    progress_tracker.update(len(batches[batch_index]))
        
        if progress_tracker:
            progress_tracker.finish()
        
        return result
    
    def _multi_process_process(self, 
                              rays: List[Ray], 
                              config: BatchConfig,
                              progress_tracker: Optional[ProgressTracker]) -> ProcessingResult:
        """多进程处理"""
        result = ProcessingResult(total_items=len(rays))
        
        # 将光线分批
        batches = self._create_batches(rays, config.batch_size)
        
        with ProcessPoolExecutor(max_workers=config.max_workers) as executor:
            # 提交批次任务
            future_to_batch = {
                executor.submit(self._process_batch, batch, config): i 
                for i, batch in enumerate(batches)
            }
            
            # 收集结果
            for future in as_completed(future_to_batch):
                batch_index = future_to_batch[future]
                try:
                    batch_result = future.result(timeout=config.timeout)
                    
                    # 合并结果
                    result.results.extend(batch_result.results)
                    result.success_count += batch_result.success_count
                    result.failure_count += batch_result.failure_count
                    result.errors.extend(batch_result.errors)
                    
                except Exception as e:
                    error_info = self.error_handler.handle_error(
                        e, ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.HIGH,
                        {'batch_index': batch_index, 'processing_mode': 'multi_process'}
                    )
                    result.errors.append(error_info.to_dict())
                    result.failure_count += len(batches[batch_index])
                
                if progress_tracker:
                    progress_tracker.update(len(batches[batch_index]))
        
        if progress_tracker:
            progress_tracker.finish()
        
        return result
    
    def _create_batches(self, items: List[Any], batch_size: int) -> List[List[Any]]:
        """创建批次"""
        batches = []
        for i in range(0, len(items), batch_size):
            batches.append(items[i:i + batch_size])
        return batches
    
    def _process_batch(self, batch: List[Ray], config: BatchConfig) -> ProcessingResult:
        """处理单个批次"""
        result = ProcessingResult(total_items=len(batch))
        
        try:
            # 转换为C++格式
            positions = [ray.position.to_array() for ray in batch]
            directions = [ray.direction.to_array() for ray in batch]
            
            # 调用C++引擎
            cpp_results = self.engine.calculate_batch_rays(positions, directions, len(batch))
            
            # 转换结果
            for i, cpp_result in enumerate(cpp_results):
                try:
                    geodesic_result = self._convert_cpp_result(cpp_result, batch[i])
                    result.results.append(geodesic_result)
                    result.success_count += 1
                except Exception as e:
                    error_info = self.error_handler.handle_error(
                        e, ErrorType.DATA_CONVERSION_ERROR, ErrorSeverity.MEDIUM,
                        {'batch_ray_index': i}
                    )
                    result.errors.append(error_info.to_dict())
                    result.failure_count += 1
        
        except Exception as e:
            error_info = self.error_handler.handle_error(
                e, ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.HIGH,
                {'batch_size': len(batch)}
            )
            result.errors.append(error_info.to_dict())
            result.failure_count += len(batch)
        
        return result
    
    def _convert_cpp_result(self, cpp_result: List[float], ray: Ray) -> GeodesicResult:
        """转换C++结果为Python对象"""
        if not cpp_result:
            return GeodesicResult(
                points=[],
                total_time=0.0,
                status="EMPTY_RESULT"
            )
        
        points = []
        # 假设每个点有4个值: x, y, z, time
        for i in range(0, len(cpp_result), 4):
            if i + 3 < len(cpp_result):
                x, y, z, time = cpp_result[i:i+4]
                
                # 检查是否有效
                if abs(x) < 1e10 and abs(y) < 1e10 and abs(z) < 1e10:
                    point = GeodesicPoint(
                        Vector3D(x, y, z),
                        time,
                        i // 4 * 0.01  # 假设参数步长
                    )
                    points.append(point)
        
        return GeodesicResult(
            points=points,
            total_time=points[-1].time if points else 0.0,
            status="SUCCESS" if points else "NO_VALID_POINTS"
        )
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """获取性能统计"""
        return {
            'total_processed': self.total_processed,
            'total_processing_time': self.total_processing_time,
            'average_time_per_ray': (
                self.total_processing_time / self.total_processed 
                if self.total_processed > 0 else 0
            ),
            'rays_per_second': (
                self.total_processed / self.total_processing_time
                if self.total_processing_time > 0 else 0
            )
        }


class ParallelProcessor:
    """
    并行处理器
    提供通用的并行处理功能
    """
    
    def __init__(self, max_workers: Optional[int] = None):
        """
        初始化并行处理器
        
        Args:
            max_workers: 最大工作进程数
        """
        self.max_workers = max_workers or mp.cpu_count()
        self.logger = logging.getLogger(f"{__name__}.ParallelProcessor")
        self.error_handler = ErrorHandler()
    
    def parallel_map(self, 
                    func: Callable,
                    items: List[Any],
                    use_multiprocessing: bool = False,
                    chunk_size: Optional[int] = None,
                    timeout: Optional[float] = None) -> List[Any]:
        """
        并行映射
        
        Args:
            func: 处理函数
            items: 要处理的项目列表
            use_multiprocessing: 是否使用多进程
            chunk_size: 块大小
            timeout: 超时时间
            
        Returns:
            处理结果列表
        """
        if not items:
            return []
        
        if chunk_size is None:
            chunk_size = max(1, len(items) // (self.max_workers * 4))
        
        results = []
        executor_class = ProcessPoolExecutor if use_multiprocessing else ThreadPoolExecutor
        
        with executor_class(max_workers=self.max_workers) as executor:
            # 提交任务
            future_to_item = {
                executor.submit(func, item): item 
                for item in items
            }
            
            # 收集结果
            for future in as_completed(future_to_item, timeout=timeout):
                item = future_to_item[future]
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    error_info = self.error_handler.handle_error(
                        e, ErrorType.FUNCTION_CALL_ERROR, ErrorSeverity.MEDIUM,
                        {'item': str(item), 'function': func.__name__}
                    )
                    results.append(None)  # 错误时添加None
        
        return results
    
    def parallel_reduce(self, 
                       func: Callable,
                       items: List[Any],
                       initial_value: Any = None,
                       use_multiprocessing: bool = False) -> Any:
        """
        并行归约
        
        Args:
            func: 归约函数 (累积函数)
            items: 要归约的项目列表
            initial_value: 初始值
            use_multiprocessing: 是否使用多进程
            
        Returns:
            归约结果
        """
        if not items:
            return initial_value
        
        if initial_value is not None:
            result = initial_value
        else:
            result = items[0]
            items = items[1:]
        
        # 使用并行映射处理
        partial_results = self.parallel_map(func, items, use_multiprocessing)
        
        # 合并结果
        for partial_result in partial_results:
            if partial_result is not None:
                result = func(result, partial_result)
        
        return result
    
    def parallel_filter(self, 
                       predicate: Callable,
                       items: List[Any],
                       use_multiprocessing: bool = False) -> List[Any]:
        """
        并行过滤
        
        Args:
            predicate: 谓词函数
            items: 要过滤的项目列表
            use_multiprocessing: 是否使用多进程
            
        Returns:
            过滤结果列表
        """
        # 并行处理，返回 (index, result) 对
        results_with_indices = self.parallel_map(
            lambda x: (predicate(x), x), items, use_multiprocessing
        )
        
        # 收集满足条件的项目
        filtered_items = [
            item for is_valid, item in results_with_indices 
            if is_valid and item is not None
        ]
        
        return filtered_items


# 便捷函数
def parallel_ray_calculation(rays: List[Ray], 
                           batch_size: int = 1000,
                           max_workers: Optional[int] = None) -> ProcessingResult:
    """
    便捷函数：并行光线计算
    
    Args:
        rays: 光线列表
        batch_size: 批处理大小
        max_workers: 最大工作进程数
        
    Returns:
        处理结果
    """
    engine = CppEngineInterface()
    calculator = BatchCalculator(engine)
    
    config = BatchConfig(
        batch_size=batch_size,
        max_workers=max_workers,
        processing_mode=ProcessingMode.MULTI_THREAD,
        enable_progress=True
    )
    
    return calculator.calculate_batch_rays(rays, config)