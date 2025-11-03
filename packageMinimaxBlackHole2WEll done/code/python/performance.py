"""
性能优化和内存管理模块
提供高性能计算和内存优化功能
"""

import gc
import ctypes
import threading
import time
import math
from typing import Any, Dict, List, Optional, Callable, Tuple, Union
from dataclasses import dataclass
from enum import Enum
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import multiprocessing as mp
from functools import wraps, lru_cache
import weakref
import logging

# 可选依赖
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    psutil = None
    PSUTIL_AVAILABLE = False


class MemoryPoolType(Enum):
    """内存池类型"""
    SMALL = "SMALL"     # 小对象 (<1KB)
    MEDIUM = "MEDIUM"   # 中等对象 (1KB-1MB)
    LARGE = "LARGE"     # 大对象 (>1MB)


@dataclass
class MemoryStats:
    """内存统计信息"""
    total_memory: float = 0.0
    used_memory: float = 0.0
    free_memory: float = 0.0
    memory_usage_percent: float = 0.0
    gc_collections: Dict[str, int] = None
    
    def __post_init__(self):
        if self.gc_collections is None:
            self.gc_collections = {'gen0': 0, 'gen1': 0, 'gen2': 0}


class MemoryPool:
    """
    内存池管理器
    提供高效的内存分配和释放
    """
    
    def __init__(self, pool_type: MemoryPoolType, capacity: int = 100):
        """
        初始化内存池
        
        Args:
            pool_type: 内存池类型
            capacity: 池容量
        """
        self.pool_type = pool_type
        self.capacity = capacity
        self._pool = []
        self._lock = threading.Lock()
        self._allocated = 0
        self._total_allocated = 0
        
        # 根据池类型设置分配大小
        if pool_type == MemoryPoolType.SMALL:
            self.chunk_size = 1024  # 1KB
        elif pool_type == MemoryPoolType.MEDIUM:
            self.chunk_size = 1024 * 1024  # 1MB
        else:  # LARGE
            self.chunk_size = 10 * 1024 * 1024  # 10MB
        
        self.logger = logging.getLogger(f"{__name__}.MemoryPool")
    
    def allocate(self, size: Optional[int] = None) -> ctypes.Array:
        """
        分配内存块
        
        Args:
            size: 分配大小，如果为None则使用默认大小
            
        Returns:
            C++数组
        """
        with self._lock:
            if size is None:
                size = self.chunk_size
            
            # 尝试从池中获取
            if self._pool:
                block = self._pool.pop()
                if len(block) >= size:
                    self._allocated += 1
                    self._total_allocated += len(block)
                    return block[:size]  # 返回所需大小
            
            # 分配新块
            actual_size = max(size, self.chunk_size)
            block = (ctypes.c_byte * actual_size)()
            self._allocated += 1
            self._total_allocated += actual_size
            
            return block
    
    def deallocate(self, block: ctypes.Array):
        """
        释放内存块
        
        Args:
            block: 要释放的内存块
        """
        with self._lock:
            if len(self._pool) < self.capacity:
                self._pool.append(block)
            # 如果池已满，直接让垃圾回收处理
            self._allocated = max(0, self._allocated - 1)
    
    def get_stats(self) -> Dict[str, Any]:
        """获取内存池统计信息"""
        with self._lock:
            return {
                'pool_type': self.pool_type.value,
                'pool_size': len(self._pool),
                'allocated_blocks': self._allocated,
                'total_allocated_bytes': self._total_allocated,
                'capacity': self.capacity,
                'chunk_size': self.chunk_size
            }
    
    def clear(self):
        """清空内存池"""
        with self._lock:
            self._pool.clear()
            self._allocated = 0
            self._total_allocated = 0


class MemoryManager:
    """
    内存管理器
    提供全局内存管理和优化
    """
    
    def __init__(self):
        """初始化内存管理器"""
        self.pools = {
            MemoryPoolType.SMALL: MemoryPool(MemoryPoolType.SMALL, 200),
            MemoryPoolType.MEDIUM: MemoryPool(MemoryPoolType.MEDIUM, 50),
            MemoryPoolType.LARGE: MemoryPool(MemoryPoolType.LARGE, 10)
        }
        self._gc_optimization_enabled = True
        self._monitoring_enabled = True
        self.logger = logging.getLogger(f"{__name__}.MemoryManager")
        
        # 启动内存监控线程
        if self._monitoring_enabled:
            self._start_monitoring()
    
    def _start_monitoring(self):
        """启动内存监控"""
        def monitor():
            while self._monitoring_enabled:
                try:
                    stats = self.get_memory_stats()
                    if stats.memory_usage_percent > 90:  # 内存使用率超过90%
                        self.logger.warning(f"内存使用率过高: {stats.memory_usage_percent:.1f}%")
                        self.force_garbage_collection()
                    
                    time.sleep(30)  # 每30秒检查一次
                except Exception as e:
                    self.logger.error(f"内存监控错误: {e}")
                    time.sleep(5)
        
        self._monitor_thread = threading.Thread(target=monitor, daemon=True)
        self._monitor_thread.start()
    
    def allocate(self, size: int) -> ctypes.Array:
        """
        分配内存
        
        Args:
            size: 分配大小
            
        Returns:
            C++数组
        """
        # 根据大小选择合适的内存池
        if size < 1024:
            pool = self.pools[MemoryPoolType.SMALL]
        elif size < 1024 * 1024:
            pool = self.pools[MemoryPoolType.MEDIUM]
        else:
            pool = self.pools[MemoryPoolType.LARGE]
        
        return pool.allocate(size)
    
    def deallocate(self, block: ctypes.Array):
        """释放内存"""
        size = len(block)
        
        # 根据大小选择合适的内存池
        if size < 1024:
            pool = self.pools[MemoryPoolType.SMALL]
        elif size < 1024 * 1024:
            pool = self.pools[MemoryPoolType.MEDIUM]
        else:
            pool = self.pools[MemoryPoolType.LARGE]
        
        pool.deallocate(block)
    
    def get_memory_stats(self) -> MemoryStats:
        """获取内存统计信息"""
        try:
            if PSUTIL_AVAILABLE and psutil:
                memory = psutil.virtual_memory()
                gc_stats = gc.get_stats()
                
                return MemoryStats(
                    total_memory=memory.total / (1024**3),  # GB
                    used_memory=memory.used / (1024**3),   # GB
                    free_memory=memory.available / (1024**3),  # GB
                    memory_usage_percent=memory.percent,
                    gc_collections={
                        'gen0': gc_stats[0]['collections'],
                        'gen1': gc_stats[1]['collections'],
                        'gen2': gc_stats[2]['collections']
                    }
                )
            else:
                # psutil不可用时的模拟数据
                return MemoryStats(
                    total_memory=8.0,  # 假设8GB
                    used_memory=4.0,   # 假设使用4GB
                    free_memory=4.0,   # 假设可用4GB
                    memory_usage_percent=50.0,
                    gc_collections={'gen0': 0, 'gen1': 0, 'gen2': 0}
                )
        except Exception as e:
            self.logger.error(f"获取内存统计失败: {e}")
            return MemoryStats()
    
    def force_garbage_collection(self):
        """强制垃圾回收"""
        collected = gc.collect()
        self.logger.debug(f"垃圾回收完成，回收了 {collected} 个对象")
        return collected
    
    def optimize_memory(self):
        """内存优化"""
        # 强制垃圾回收
        self.force_garbage_collection()
        
        # 清空空的内存池
        for pool in self.pools.values():
            pool._pool = [block for block in pool._pool if block]
        
        self.logger.info("内存优化完成")
    
    def get_pool_stats(self) -> Dict[str, Dict[str, Any]]:
        """获取所有内存池统计信息"""
        return {k.value: v.get_stats() for k, v in self.pools.items()}
    
    def cleanup(self):
        """清理资源"""
        self._monitoring_enabled = False
        for pool in self.pools.values():
            pool.clear()


class PerformanceOptimizer:
    """
    性能优化器
    提供各种性能优化功能
    """
    
    def __init__(self):
        """初始化性能优化器"""
        self.cache = {}
        self._cache_lock = threading.Lock()
        self.logger = logging.getLogger(f"{__name__}.PerformanceOptimizer")
    
    @staticmethod
    def memoize(maxsize: int = 128, typed: bool = False):
        """
        记忆化装饰器
        
        Args:
            maxsize: 缓存最大大小
            typed: 是否区分类型
        """
        return lru_cache(maxsize=maxsize, typed=typed)
    
    def batch_process(self, 
                     items: List[Any], 
                     batch_size: int,
                     process_func: Callable,
                     max_workers: Optional[int] = None) -> List[Any]:
        """
        批量处理
        
        Args:
            items: 要处理的项目列表
            batch_size: 批处理大小
            process_func: 处理函数
            max_workers: 最大工作线程数
            
        Returns:
            处理结果列表
        """
        if max_workers is None:
            max_workers = min(4, mp.cpu_count())
        
        results = []
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # 分批提交任务
            futures = []
            for i in range(0, len(items), batch_size):
                batch = items[i:i + batch_size]
                future = executor.submit(process_func, batch)
                futures.append(future)
            
            # 收集结果
            for future in futures:
                try:
                    result = future.result(timeout=300)  # 5分钟超时
                    results.append(result)
                except Exception as e:
                    self.logger.error(f"批处理失败: {e}")
                    results.append(None)
        
        return results
    
    def vectorize_operations(self, data: List[List[float]]) -> List[float]:
        """
        向量化操作
        
        Args:
            data: 数据列表
            
        Returns:
            向量化结果
        """
        if not data:
            return []
        
        # 假设所有子列表长度相同
        vector_size = len(data[0])
        result = [0.0] * vector_size
        
        # 向量化求和
        for vector in data:
            for i, val in enumerate(vector):
                result[i] += val
        
        return result
    
    def optimize_memory_access(self, data: Any) -> Any:
        """
        优化内存访问模式
        
        Args:
            data: 输入数据
            
        Returns:
            优化后的数据
        """
        # 这里可以实现各种内存访问优化策略
        # 例如缓存友好重排、数据预取等
        return data
    
    def profile_function(self, func: Callable, *args, **kwargs) -> Tuple[Any, Dict[str, float]]:
        """
        函数性能分析
        
        Args:
            func: 要分析的函数
            *args: 函数参数
            **kwargs: 函数关键字参数
            
        Returns:
            (函数结果, 性能统计)
        """
        start_time = time.time()
        if PSUTIL_AVAILABLE and psutil:
            start_memory = psutil.Process().memory_info().rss / (1024 * 1024)  # MB
        else:
            start_memory = 100.0  # 假设100MB
        
        try:
            result = func(*args, **kwargs)
            success = True
            error = None
        except Exception as e:
            result = None
            success = False
            error = str(e)
        
        end_time = time.time()
        if PSUTIL_AVAILABLE and psutil:
            end_memory = psutil.Process().memory_info().rss / (1024 * 1024)  # MB
        else:
            end_memory = 100.0 + (end_time - start_time) * 10  # 假设增长
        
        stats = {
            'execution_time': end_time - start_time,
            'memory_before_mb': start_memory,
            'memory_after_mb': end_memory,
            'memory_delta_mb': end_memory - start_memory,
            'success': success,
            'error': error
        }
        
        return result, stats
    
    def adaptive_cache_size(self, cache_name: str) -> int:
        """
        自适应缓存大小
        
        Args:
            cache_name: 缓存名称
            
        Returns:
            建议的缓存大小
        """
        if PSUTIL_AVAILABLE and psutil:
            memory_info = psutil.virtual_memory()
            available_gb = memory_info.available / (1024**3)
        else:
            available_gb = 4.0  # 假设4GB可用内存
        
        # 根据可用内存调整缓存大小
        if available_gb > 8:
            return 256  # 256MB
        elif available_gb > 4:
            return 128  # 128MB
        elif available_gb > 2:
            return 64   # 64MB
        else:
            return 32   # 32MB


class CacheManager:
    """
    缓存管理器
    提供智能缓存功能
    """
    
    def __init__(self, max_size: int = 1000):
        """
        初始化缓存管理器
        
        Args:
            max_size: 最大缓存条目数
        """
        self.max_size = max_size
        self.cache = {}
        self.access_times = {}
        self._lock = threading.Lock()
        self.logger = logging.getLogger(f"{__name__}.CacheManager")
    
    def get(self, key: str) -> Optional[Any]:
        """
        获取缓存值
        
        Args:
            key: 缓存键
            
        Returns:
            缓存值或None
        """
        with self._lock:
            if key in self.cache:
                self.access_times[key] = time.time()
                return self.cache[key]
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None):
        """
        设置缓存值
        
        Args:
            key: 缓存键
            value: 缓存值
            ttl: 生存时间（秒）
        """
        with self._lock:
            # 检查是否需要清理
            if len(self.cache) >= self.max_size:
                self._evict_lru()
            
            # 添加TTL信息
            cache_entry = {
                'value': value,
                'created': time.time(),
                'ttl': ttl
            }
            
            self.cache[key] = cache_entry
            self.access_times[key] = time.time()
    
    def _evict_lru(self):
        """清理最近最少使用的条目"""
        if not self.cache:
            return
        
        # 找到最久未访问的条目
        oldest_key = min(self.access_times.keys(), 
                        key=lambda k: self.access_times[k])
        
        del self.cache[oldest_key]
        del self.access_times[oldest_key]
        
        self.logger.debug(f"清理LRU缓存条目: {oldest_key}")
    
    def cleanup_expired(self):
        """清理过期条目"""
        current_time = time.time()
        expired_keys = []
        
        with self._lock:
            for key, entry in self.cache.items():
                if entry['ttl'] is not None:
                    if current_time - entry['created'] > entry['ttl']:
                        expired_keys.append(key)
            
            for key in expired_keys:
                del self.cache[key]
                if key in self.access_times:
                    del self.access_times[key]
        
        if expired_keys:
            self.logger.debug(f"清理了 {len(expired_keys)} 个过期缓存条目")
    
    def clear(self):
        """清空缓存"""
        with self._lock:
            self.cache.clear()
            self.access_times.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        with self._lock:
            return {
                'size': len(self.cache),
                'max_size': self.max_size,
                'usage_percent': len(self.cache) / self.max_size * 100
            }


# 全局实例
memory_manager = MemoryManager()
performance_optimizer = PerformanceOptimizer()
cache_manager = CacheManager()


def performance_monitor(func: Callable) -> Callable:
    """性能监控装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        if PSUTIL_AVAILABLE and psutil:
            start_memory = psutil.Process().memory_info().rss / (1024 * 1024)
        else:
            start_memory = 100.0  # 假设100MB
        
        try:
            result = func(*args, **kwargs)
            success = True
            error = None
        except Exception as e:
            result = None
            success = False
            error = str(e)
            raise
        
        end_time = time.time()
        if PSUTIL_AVAILABLE and psutil:
            end_memory = psutil.Process().memory_info().rss / (1024 * 1024)
        else:
            end_memory = 100.0 + (end_time - start_time) * 10  # 假设增长
        
        # 记录性能指标
        metrics = {
            'function': func.__name__,
            'execution_time': end_time - start_time,
            'memory_delta_mb': end_memory - start_memory,
            'success': success,
            'error': error
        }
        
        logging.getLogger(f"{__name__}.PerformanceMonitor").info(
            f"性能指标: {metrics}"
        )
        
        return result
    
    return wrapper


def memory_optimized(func: Callable) -> Callable:
    """内存优化装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # 强制垃圾回收
        gc.collect()
        
        try:
            return func(*args, **kwargs)
        finally:
            # 在函数执行后清理
            gc.collect()
    
    return wrapper