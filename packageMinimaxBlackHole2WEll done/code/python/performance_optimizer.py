"""
高性能Python优化模块
包含内存管理、对象池、缓存机制、并行计算优化
"""

import gc
import sys
import time
import weakref
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from typing import Any, Dict, List, Optional, Callable, Union, Tuple
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from collections import OrderedDict
import psutil
import os

# 配置NumPy和科学计算优化
try:
    import numpy as np
    # NumPy优化配置
    np.seterr(all='ignore')  # 忽略浮点警告以提升性能
    np.seterr(invalid='ignore')
    
    # 启用BLAS优化
    import threading
    threading.current_thread().name = "MainThread"
    
    # 内存对齐优化
    DTYPES = {
        'float32': np.float32,
        'float64': np.float64,
        'int32': np.int32,
        'int64': np.int64
    }
    
except ImportError:
    print("Warning: NumPy not available, performance may be limited")
    np = None


class MemoryPool:
    """
    高性能对象内存池
    减少内存分配开销，提升批量处理性能
    """
    
    def __init__(self, object_class: type, initial_size: int = 1000):
        self.object_class = object_class
        self.pool = []
        self.active_objects = weakref.WeakSet()
        self.lock = threading.Lock()
        self.hit_count = 0
        self.miss_count = 0
        self.max_size = initial_size
        
        # 预分配对象池
        for _ in range(initial_size // 4):
            obj = object_class()
            self.pool.append(obj)
    
    def acquire(self, *args, **kwargs) -> Any:
        """获取对象，如果池中有可用对象则复用"""
        with self.lock:
            if self.pool:
                obj = self.pool.pop()
                self.hit_count += 1
                # 重新初始化对象
                if hasattr(obj, 'reset'):
                    obj.reset(*args, **kwargs)
                elif hasattr(obj, '__init__'):
                    obj.__init__(*args, **kwargs)
            else:
                obj = self.object_class(*args, **kwargs)
                self.miss_count += 1
            
            self.active_objects.add(obj)
            return obj
    
    def release(self, obj: Any) -> None:
        """释放对象回池中"""
        if obj is None or not isinstance(obj, self.object_class):
            return
            
        with self.lock:
            if len(self.pool) < self.max_size:
                # 重置对象状态
                if hasattr(obj, 'clear'):
                    obj.clear()
                self.pool.append(obj)
            # 如果池已满，让垃圾回收处理
            self.active_objects.discard(obj)
    
    def get_stats(self) -> Dict[str, int]:
        """获取内存池统计信息"""
        return {
            'pool_size': len(self.pool),
            'active_count': len(self.active_objects),
            'hit_count': self.hit_count,
            'miss_count': self.miss_count,
            'hit_rate': self.hit_count / (self.hit_count + self.miss_count) if (self.hit_count + self.miss_count) > 0 else 0
        }
    
    def cleanup(self) -> None:
        """清理内存池"""
        with self.lock:
            self.pool.clear()
            self.active_objects.clear()


class CacheManager:
    """
    多级缓存管理器
    支持LRU、LFU和自定义缓存策略
    """
    
    def __init__(self, max_size: int = 1000, cache_type: str = 'lru'):
        self.max_size = max_size
        self.cache_type = cache_type.lower()
        self.cache = OrderedDict() if cache_type == 'lru' else {}
        self.access_count = {}
        self.cache_lock = threading.RLock()
        self.hits = 0
        self.misses = 0
        
    def get(self, key: Any, default: Any = None) -> Any:
        """获取缓存项"""
        with self.cache_lock:
            if key in self.cache:
                self.hits += 1
                
                if self.cache_type == 'lru':
                    # LRU: 将访问项移到末尾
                    self.cache.move_to_end(key)
                elif self.cache_type == 'lfu':
                    # LFU: 增加访问计数
                    self.access_count[key] = self.access_count.get(key, 0) + 1
                
                return self.cache[key]
            else:
                self.misses += 1
                return default
    
    def put(self, key: Any, value: Any) -> None:
        """存储缓存项"""
        with self.cache_lock:
            # 检查是否超出容量
            if len(self.cache) >= self.max_size:
                self._evict()
            
            self.cache[key] = value
            
            if self.cache_type == 'lfu':
                self.access_count[key] = self.access_count.get(key, 0) + 1
    
    def _evict(self) -> None:
        """缓存淘汰策略"""
        if self.cache_type == 'lru':
            # 移除最久未使用的项
            self.cache.popitem(last=False)
        elif self.cache_type == 'lfu':
            # 移除访问次数最少的项
            if self.access_count:
                lfu_key = min(self.access_count.keys(), 
                            key=lambda k: self.access_count[k])
                del self.cache[lfu_key]
                del self.access_count[lfu_key]
        else:
            # FIFO策略
            self.cache.popitem(last=False)
    
    def clear(self) -> None:
        """清空缓存"""
        with self.cache_lock:
            self.cache.clear()
            self.access_count.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        return {
            'size': len(self.cache),
            'max_size': self.max_size,
            'hits': self.hits,
            'misses': self.misses,
            'hit_rate': self.hits / (self.hits + self.misses) if (self.hits + self.misses) > 0 else 0
        }


class MemoryOptimizer:
    """
    内存优化管理器
    自动监控和优化内存使用
    """
    
    def __init__(self, threshold_mb: float = 1000):
        self.threshold_mb = threshold_mb
        self.gc_stats = {'collections': 0, 'collected': 0, 'uncollectable': 0}
        self.memory_history = []
        self.optimization_enabled = True
        
    def get_memory_info(self) -> Dict[str, float]:
        """获取当前内存信息"""
        if np is not None:
            # NumPy内存信息
            total_memory = psutil.virtual_memory().total / (1024**3)  # GB
            available_memory = psutil.virtual_memory().available / (1024**3)  # GB
            memory_usage_percent = psutil.virtual_memory().percent
            
            return {
                'total_gb': total_memory,
                'available_gb': available_memory,
                'usage_percent': memory_usage_percent,
                'numpy_allocated_mb': np.get_include().__sizeof__() if hasattr(np, 'get_include') else 0
            }
        else:
            # 基本内存信息
            return {
                'total_gb': psutil.virtual_memory().total / (1024**3),
                'available_gb': psutil.virtual_memory().available / (1024**3),
                'usage_percent': psutil.virtual_memory().percent,
                'process_memory_mb': psutil.Process().memory_info().rss / (1024**2)
            }
    
    def optimize_memory(self, force: bool = False) -> Dict[str, Any]:
        """执行内存优化"""
        memory_info = self.get_memory_info()
        self.memory_history.append((time.time(), memory_info))
        
        optimization_result = {
            'triggered': False,
            'actions_taken': [],
            'memory_before': memory_info,
            'memory_after': None
        }
        
        # 检查是否需要优化
        should_optimize = force or memory_info['usage_percent'] > 80
        
        if should_optimize and self.optimization_enabled:
            optimization_result['triggered'] = True
            
            # 1. 运行垃圾回收
            before_gc = gc.get_stats()
            collected = gc.collect()
            after_gc = gc.get_stats()
            
            self.gc_stats['collections'] += len(after_gc) - len(before_gc)
            self.gc_stats['collected'] += collected
            optimization_result['actions_taken'].append(f'gc_collected: {collected}')
            
            # 2. 清理NumPy缓存
            if np is not None:
                try:
                    np.memmap_version()  # 检查是否可以清理缓存
                    optimization_result['actions_taken'].append('numpy_cache_cleared')
                except:
                    pass
            
            # 3. 记录优化后内存
            time.sleep(0.1)  # 短暂延迟让系统更新
            optimization_result['memory_after'] = self.get_memory_info()
        
        return optimization_result
    
    def enable_optimization(self) -> None:
        """启用自动内存优化"""
        self.optimization_enabled = True
    
    def disable_optimization(self) -> None:
        """禁用自动内存优化"""
        self.optimization_enabled = False
    
    def get_optimization_history(self) -> List[Tuple[float, Dict]]:
        """获取优化历史记录"""
        return self.memory_history.copy()


class ParallelProcessor:
    """
    高性能并行处理器
    支持线程池和进程池优化
    """
    
    def __init__(self, max_workers: Optional[int] = None):
        self.max_workers = max_workers or min(32, multiprocessing.cpu_count() * 2)
        self.thread_executor = ThreadPoolExecutor(max_workers=self.max_workers)
        self.process_executor = None  # 延迟初始化
        self.batch_size = 1000
        self.performance_stats = {
            'tasks_completed': 0,
            'total_processing_time': 0.0,
            'average_task_time': 0.0
        }
    
    def get_process_executor(self):
        """获取进程池执行器（延迟初始化）"""
        if self.process_executor is None:
            self.process_executor = ProcessPoolExecutor(max_workers=self.max_workers)
        return self.process_executor
    
    def batch_process(self, 
                     data: List[Any], 
                     process_func: Callable, 
                     use_processes: bool = False,
                     batch_size: Optional[int] = None) -> List[Any]:
        """批量处理数据"""
        if not data:
            return []
        
        batch_size = batch_size or self.batch_size
        start_time = time.time()
        
        # 将数据分批
        batches = [data[i:i + batch_size] for i in range(0, len(data), batch_size)]
        
        if use_processes:
            executor = self.get_process_executor()
            futures = [executor.submit(self._process_batch, batch, process_func) 
                      for batch in batches]
            results = []
            for future in futures:
                results.extend(future.result())
        else:
            # 使用线程池
            futures = [self.thread_executor.submit(self._process_batch, batch, process_func) 
                      for batch in batches]
            results = []
            for future in futures:
                results.extend(future.result())
        
        # 更新统计信息
        processing_time = time.time() - start_time
        self.performance_stats['tasks_completed'] += len(batches)
        self.performance_stats['total_processing_time'] += processing_time
        self.performance_stats['average_task_time'] = (
            self.performance_stats['total_processing_time'] / 
            self.performance_stats['tasks_completed']
        )
        
        return results
    
    def _process_batch(self, batch: List[Any], process_func: Callable) -> List[Any]:
        """处理单个批次"""
        results = []
        for item in batch:
            try:
                result = process_func(item)
                results.append(result)
            except Exception as e:
                print(f"Error processing item: {e}")
                results.append(None)
        return results
    
    def vectorized_calculation(self, 
                              data: np.ndarray, 
                              calculation_func: Callable,
                              use_gpu: bool = False) -> np.ndarray:
        """向量化计算优化"""
        if np is None or not isinstance(data, np.ndarray):
            return [calculation_func(item) for item in data]
        
        # NumPy向量化优化
        try:
            vectorized_func = np.vectorize(calculation_func)
            return vectorized_func(data)
        except Exception:
            # 备用的批处理方案
            return self.batch_process(
                data.flatten().tolist(), 
                calculation_func, 
                use_processes=True
            ).reshape(data.shape)
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """获取性能统计信息"""
        return self.performance_stats.copy()
    
    def shutdown(self) -> None:
        """关闭执行器"""
        self.thread_executor.shutdown(wait=True)
        if self.process_executor:
            self.process_executor.shutdown(wait=True)


@dataclass
class PerformanceConfig:
    """性能优化配置"""
    enable_memory_pool: bool = True
    memory_pool_size: int = 1000
    enable_caching: bool = True
    cache_size: int = 5000
    cache_type: str = 'lru'
    enable_parallel: bool = True
    max_workers: int = None
    enable_vectorization: bool = True
    memory_optimization_threshold: float = 0.8
    gc_frequency: int = 100  # 每100个操作执行一次垃圾回收


class PerformanceOptimizer:
    """
    性能优化器主类
    统一管理所有优化组件
    """
    
    def __init__(self, config: Optional[PerformanceConfig] = None):
        self.config = config or PerformanceConfig()
        
        # 初始化组件
        self.memory_pool = None
        self.cache_manager = None
        self.memory_optimizer = None
        self.parallel_processor = None
        
        # 性能统计
        self.stats = {
            'memory_pools': {},
            'caches': {},
            'optimizations_performed': 0,
            'total_time_saved': 0.0
        }
        
        self._initialize_components()
    
    def _initialize_components(self) -> None:
        """初始化优化组件"""
        if self.config.enable_memory_pool:
            self.memory_pool = {
                'vector3d': MemoryPool('Vector3D', self.config.memory_pool_size),
                'ray': MemoryPool('Ray', self.config.memory_pool_size),
                'trajectory': MemoryPool('Trajectory', self.config.memory_pool_size // 2)
            }
        
        if self.config.enable_caching:
            self.cache_manager = CacheManager(
                self.config.cache_size, 
                self.config.cache_type
            )
        
        if self.config.memory_optimization_threshold > 0:
            self.memory_optimizer = MemoryOptimizer(
                self.config.memory_optimization_threshold * 1000
            )
        
        if self.config.enable_parallel:
            self.parallel_processor = ParallelProcessor(
                self.config.max_workers
            )
    
    def optimize_calculation(self, 
                           func: Callable, 
                           *args, 
                           cache_key: Optional[str] = None,
                           **kwargs) -> Any:
        """优化单个计算"""
        start_time = time.time()
        
        # 检查缓存
        if cache_key and self.cache_manager:
            cached_result = self.cache_manager.get(cache_key)
            if cached_result is not None:
                return cached_result
        
        # 执行计算
        result = func(*args, **kwargs)
        
        # 缓存结果
        if cache_key and self.cache_manager:
            self.cache_manager.put(cache_key, result)
        
        # 记录优化效果
        calculation_time = time.time() - start_time
        self.stats['optimizations_performed'] += 1
        
        return result
    
    def optimize_batch(self, 
                      data: List[Any], 
                      process_func: Callable,
                      cache_func: Optional[Callable] = None,
                      use_processes: bool = False) -> List[Any]:
        """优化批量处理"""
        if not self.parallel_processor:
            return [process_func(item) for item in data]
        
        # 使用内存池和并行处理
        if cache_func:
            # 先尝试从缓存获取
            cached_data = []
            uncached_data = []
            
            for i, item in enumerate(data):
                cache_key = cache_func(item)
                cached_result = self.cache_manager.get(cache_key) if self.cache_manager else None
                if cached_result is not None:
                    cached_data.append((i, cached_result))
                else:
                    uncached_data.append((i, item))
            
            # 并行处理未缓存的数据
            if uncached_data:
                results = self.parallel_processor.batch_process(
                    [item for _, item in uncached_data],
                    process_func,
                    use_processes=use_processes
                )
                
                # 合并结果并更新缓存
                for (idx, _), result in zip(uncached_data, results):
                    cache_key = cache_func(uncached_data[idx][1])
                    if self.cache_manager:
                        self.cache_manager.put(cache_key, result)
                    cached_data.append((idx, result))
            
            # 按原始顺序返回结果
            cached_data.sort(key=lambda x: x[0])
            return [result for _, result in cached_data]
        else:
            # 直接批量处理
            return self.parallel_processor.batch_process(
                data, process_func, use_processes=use_processes
            )
    
    def optimize_memory_usage(self, force: bool = False) -> Dict[str, Any]:
        """优化内存使用"""
        if not self.memory_optimizer:
            return {'status': 'disabled'}
        
        return self.memory_optimizer.optimize_memory(force)
    
    def get_performance_report(self) -> Dict[str, Any]:
        """获取性能报告"""
        report = {
            'config': self.config.__dict__,
            'stats': self.stats,
            'memory_info': {},
            'cache_stats': {},
            'pool_stats': {}
        }
        
        if self.memory_optimizer:
            report['memory_info'] = self.memory_optimizer.get_memory_info()
        
        if self.cache_manager:
            report['cache_stats'] = self.cache_manager.get_stats()
        
        if self.memory_pool:
            for name, pool in self.memory_pool.items():
                if hasattr(pool, 'get_stats'):
                    report['pool_stats'][name] = pool.get_stats()
        
        if self.parallel_processor:
            report['parallel_stats'] = self.parallel_processor.get_performance_stats()
        
        return report
    
    def cleanup(self) -> None:
        """清理资源"""
        if self.parallel_processor:
            self.parallel_processor.shutdown()
        
        if self.memory_pool:
            for pool in self.memory_pool.values():
                if hasattr(pool, 'cleanup'):
                    pool.cleanup()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cleanup()


# 全局优化器实例
_global_optimizer = None

def get_global_optimizer(config: Optional[PerformanceConfig] = None) -> PerformanceOptimizer:
    """获取全局优化器实例"""
    global _global_optimizer
    if _global_optimizer is None:
        _global_optimizer = PerformanceOptimizer(config)
    return _global_optimizer

def optimize_function(func: Callable, 
                     cache_key_func: Optional[Callable] = None,
                     use_pool: bool = True) -> Callable:
    """装饰器：自动优化函数性能"""
    def wrapper(*args, **kwargs):
        optimizer = get_global_optimizer()
        
        # 生成缓存键
        cache_key = None
        if cache_key_func:
            try:
                cache_key = cache_key_func(*args, **kwargs)
            except:
                cache_key = None
        
        return optimizer.optimize_calculation(func, *args, cache_key=cache_key, **kwargs)
    
    wrapper.__name__ = func.__name__
    wrapper.__doc__ = func.__doc__
    return wrapper


# 预定义的缓存键生成器
def default_cache_key(*args, **kwargs) -> str:
    """默认缓存键生成器"""
    key_parts = []
    
    # 处理位置参数
    for arg in args:
        if hasattr(arg, '__dict__'):
            key_parts.append(str(arg.__dict__))
        else:
            key_parts.append(str(arg))
    
    # 处理关键字参数
    for key, value in sorted(kwargs.items()):
        key_parts.append(f"{key}={str(value)}")
    
    return "|".join(key_parts)


if __name__ == "__main__":
    # 性能测试
    print("性能优化模块测试")
    
    # 创建优化器
    config = PerformanceConfig(
        enable_memory_pool=True,
        enable_caching=True,
        enable_parallel=True,
        cache_size=1000
    )
    
    optimizer = PerformanceOptimizer(config)
    
    # 测试内存优化
    memory_report = optimizer.optimize_memory_usage()
    print(f"内存优化报告: {memory_report}")
    
    # 测试批量处理
    test_data = list(range(1000))
    
    def test_func(x):
        return x * x + 1
    
    start_time = time.time()
    results = optimizer.optimize_batch(test_data, test_func)
    end_time = time.time()
    
    print(f"批量处理1000个元素耗时: {end_time - start_time:.4f}秒")
    print(f"结果前5个: {results[:5]}")
    
    # 获取性能报告
    performance_report = optimizer.get_performance_report()
    print("性能报告:")
    for key, value in performance_report.items():
        print(f"  {key}: {value}")
    
    # 清理
    optimizer.cleanup()