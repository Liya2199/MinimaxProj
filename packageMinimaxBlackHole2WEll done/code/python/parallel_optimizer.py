"""
并行计算和批量处理优化模块
专门针对黑洞物理模拟的并行计算优化
"""

import os
import sys
import time
import threading
import multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from typing import List, Dict, Any, Optional, Callable, Tuple, Union
from dataclasses import dataclass
from enum import Enum
import numpy as np
import queue
import weakref
from functools import partial

# 尝试导入并行计算库
try:
    import numba
    from numba import jit, prange, vectorize, float64, int64, cuda
    NUMBA_AVAILABLE = True
    CUDA_AVAILABLE = numba.cuda.is_available() if hasattr(numba, 'cuda') else False
except ImportError:
    NUMBA_AVAILABLE = False
    CUDA_AVAILABLE = False
    print("Warning: Numba not available, JIT compilation optimizations disabled")

try:
    import cupy as cp
    CUPY_AVAILABLE = True
except ImportError:
    CUPY_AVAILABLE = False
    print("Warning: CuPy not available, GPU acceleration disabled")

try:
    from scipy.spatial.distance import cdist
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False


class ParallelMode(Enum):
    """并行计算模式"""
    THREADING = "threading"
    MULTIPROCESSING = "multiprocessing"
    OPENMP = "openmp"
    GPU = "gpu"
    HYBRID = "hybrid"


class ComputeStrategy(Enum):
    """计算策略"""
    SEQUENTIAL = "sequential"
    BATCHED = "batched"
    VECTORIZED = "vectorized"
    ADAPTIVE = "adaptive"


@dataclass
class ParallelConfig:
    """并行计算配置"""
    mode: ParallelMode = ParallelMode.THREADING
    strategy: ComputeStrategy = ComputeStrategy.VECTORIZED
    max_workers: Optional[int] = None
    chunk_size: int = 256
    batch_size: int = 1000
    use_gpu: bool = False
    gpu_memory_fraction: float = 0.8
    enable_load_balancing: bool = True
    communication_overhead_threshold: float = 0.1
    enable_profiling: bool = False


class TaskQueue:
    """
    高性能任务队列
    支持动态负载均衡和任务优先级
    """
    
    def __init__(self, max_size: int = 10000):
        self.max_size = max_size
        self.tasks = queue.PriorityQueue(maxsize=max_size)
        self.task_counter = 0
        self.active_tasks = set()
        self.completed_tasks = set()
        self.failed_tasks = set()
        self.lock = threading.Lock()
        
    def put_task(self, task_func: Callable, args: tuple = (), 
                kwargs: dict = None, priority: int = 0) -> int:
        """添加任务到队列"""
        if kwargs is None:
            kwargs = {}
        
        with self.lock:
            task_id = self.task_counter
            self.task_counter += 1
        
        # 使用负优先级实现最大堆（优先级越高越先执行）
        self.tasks.put((-priority, task_id, task_func, args, kwargs))
        
        return task_id
    
    def get_task(self, timeout: float = None) -> Optional[Tuple[int, Callable, tuple, dict]]:
        """从队列获取任务"""
        try:
            priority, task_id, task_func, args, kwargs = self.tasks.get(timeout=timeout)
            with self.lock:
                self.active_tasks.add(task_id)
            return task_id, task_func, args, kwargs
        except queue.Empty:
            return None
    
    def mark_completed(self, task_id: int, result: Any = None) -> None:
        """标记任务完成"""
        with self.lock:
            self.active_tasks.discard(task_id)
            self.completed_tasks.add((task_id, result))
    
    def mark_failed(self, task_id: int, error: Exception) -> None:
        """标记任务失败"""
        with self.lock:
            self.active_tasks.discard(task_id)
            self.failed_tasks.add((task_id, error))
    
    def get_stats(self) -> Dict[str, int]:
        """获取队列统计信息"""
        with self.lock:
            return {
                'queue_size': self.tasks.qsize(),
                'active_tasks': len(self.active_tasks),
                'completed_tasks': len(self.completed_tasks),
                'failed_tasks': len(self.failed_tasks)
            }


class GPUAcceleratedCalculator:
    """
    GPU加速计算器
    使用CUDA或OpenCL进行高性能计算
    """
    
    def __init__(self, config: ParallelConfig):
        self.config = config
        self.gpu_memory_pool = None
        
        if config.use_gpu and CUDA_AVAILABLE:
            self._setup_cuda()
        elif config.use_gpu and CUPY_AVAILABLE:
            self._setup_cupy()
        else:
            print("Warning: GPU acceleration not available, falling back to CPU")
    
    def _setup_cuda(self) -> None:
        """设置CUDA环境"""
        if not CUDA_AVAILABLE:
            return
        
        try:
            # 获取GPU设备信息
            gpu_count = numba.cuda.device_count()
            print(f"Found {gpu_count} CUDA devices")
            
            if gpu_count > 0:
                device = numba.cuda.get_device(0)
                print(f"Using device: {device.name}")
                
                # 设置GPU内存池
                free_mem, total_mem = numba.cuda.current_context().get_memory_info()
                pool_size = int(total_mem * self.config.gpu_memory_fraction)
                self.gpu_memory_pool = numba.cuda.MemoryPool(pool_size)
                
        except Exception as e:
            print(f"CUDA setup failed: {e}")
            CUDA_AVAILABLE = False
    
    def _setup_cupy(self) -> None:
        """设置CuPy环境"""
        try:
            gpu_count = cp.cuda.runtime.getDeviceCount()
            print(f"Found {gpu_count} GPU devices with CuPy")
            
            if gpu_count > 0:
                device = cp.cuda.Device(0)
                print(f"Using device: {device}")
                
                # 设置CuPy内存池
                cp.cuda.set_memory_pool(cp.get_allocator())
                
        except Exception as e:
            print(f"CuPy setup failed: {e}")
            CUPY_AVAILABLE = False
    
    def transfer_to_gpu(self, data: np.ndarray) -> Any:
        """数据传输到GPU"""
        if CUDA_AVAILABLE and isinstance(data, np.ndarray):
            # 使用Numba CUDA
            return numba.cuda.to_device(data)
        elif CUPY_AVAILABLE and isinstance(data, np.ndarray):
            # 使用CuPy
            return cp.asarray(data)
        else:
            return data
    
    def transfer_from_gpu(self, gpu_data: Any) -> np.ndarray:
        """数据从GPU传输到CPU"""
        if CUDA_AVAILABLE and hasattr(gpu_data, 'copy_to_host'):
            return gpu_data.copy_to_host()
        elif CUPY_AVAILABLE and hasattr(gpu_data, 'get'):
            return gpu_data.get()
        else:
            return gpu_data
    
    def calculate_distances_gpu(self, points: np.ndarray) -> np.ndarray:
        """GPU加速的距离计算"""
        if not (CUDA_AVAILABLE or CUPY_AVAILABLE):
            return self._fallback_distance_calculation(points)
        
        gpu_points = self.transfer_to_gpu(points)
        
        if CUDA_AVAILABLE:
            return self._cuda_distance_calculation(gpu_points)
        elif CUPY_AVAILABLE:
            return self._cupy_distance_calculation(gpu_points)
    
    @staticmethod
    @jit(nopython=True, parallel=True)
    def _cuda_distance_calculation(points):
        """CUDA距离计算"""
        n_points = len(points)
        distances = np.zeros((n_points, n_points))
        
        for i in prange(n_points):
            for j in range(n_points):
                dx = points[i, 0] - points[j, 0]
                dy = points[i, 1] - points[j, 1]
                dz = points[i, 2] - points[j, 2]
                distances[i, j] = np.sqrt(dx*dx + dy*dy + dz*dz)
        
        return distances
    
    def _cupy_distance_calculation(self, gpu_points):
        """CuPy距离计算"""
        if not CUPY_AVAILABLE:
            return self._fallback_distance_calculation(gpu_points)
        
        # 使用CuPy的内置距离计算
        distances = cp.zeros((len(gpu_points), len(gpu_points)))
        
        for i in range(len(gpu_points)):
            diff = gpu_points - gpu_points[i]
            distances[i] = cp.sqrt(cp.sum(diff**2, axis=1))
        
        return self.transfer_from_gpu(distances)
    
    def _fallback_distance_calculation(self, points: np.ndarray) -> np.ndarray:
        """备用的CPU距离计算"""
        n_points = len(points)
        distances = np.zeros((n_points, n_points))
        
        for i in range(n_points):
            for j in range(n_points):
                diff = points[i] - points[j]
                distances[i, j] = np.linalg.norm(diff)
        
        return distances


class BatchProcessor:
    """
    高性能批处理器
    支持多种并行模式和自适应批处理
    """
    
    def __init__(self, config: ParallelConfig):
        self.config = config
        self.task_queue = TaskQueue()
        self.gpu_calculator = GPUAcceleratedCalculator(config) if config.use_gpu else None
        
        # 性能统计
        self.stats = {
            'total_tasks': 0,
            'completed_tasks': 0,
            'failed_tasks': 0,
            'total_processing_time': 0.0,
            'average_task_time': 0.0,
            'throughput': 0.0
        }
        
        # 负载均衡器
        self.load_balancer = LoadBalancer()
        
    def process_batch(self, 
                     data: List[Any], 
                     process_func: Callable,
                     progress_callback: Optional[Callable] = None) -> List[Any]:
        """批量处理数据"""
        if not data:
            return []
        
        start_time = time.time()
        
        # 根据配置选择处理策略
        if self.config.mode == ParallelMode.GPU and self.gpu_calculator:
            return self._gpu_batch_process(data, process_func, progress_callback)
        elif self.config.mode == ParallelMode.THREADING:
            return self._threading_batch_process(data, process_func, progress_callback)
        elif self.config.mode == ParallelMode.MULTIPROCESSING:
            return self._multiprocessing_batch_process(data, process_func, progress_callback)
        elif self.config.mode == ParallelMode.HYBRID:
            return self._hybrid_batch_process(data, process_func, progress_callback)
        else:
            return self._sequential_batch_process(data, process_func, progress_callback)
    
    def _gpu_batch_process(self, 
                          data: List[Any], 
                          process_func: Callable,
                          progress_callback: Optional[Callable] = None) -> List[Any]:
        """GPU批量处理"""
        if not self.gpu_calculator:
            return self._sequential_batch_process(data, process_func, progress_callback)
        
        # 将数据转换为GPU数组
        if isinstance(data[0], np.ndarray):
            gpu_data = self.gpu_calculator.transfer_to_gpu(np.array(data))
            gpu_results = process_func(gpu_data)
            results = self.gpu_calculator.transfer_from_gpu(gpu_results)
        else:
            # 转换为数组后处理
            gpu_data = self.gpu_calculator.transfer_to_gpu(np.array(data))
            gpu_results = process_func(gpu_data)
            results = self.gpu_calculator.transfer_from_gpu(gpu_results)
        
        if progress_callback:
            progress_callback(1.0)
        
        return results
    
    def _threading_batch_process(self, 
                                data: List[Any], 
                                process_func: Callable,
                                progress_callback: Optional[Callable] = None) -> List[Any]:
        """多线程批量处理"""
        max_workers = self.config.max_workers or min(32, mp.cpu_count() * 2)
        chunk_size = self.config.chunk_size
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # 分块提交任务
            futures = []
            total_chunks = (len(data) + chunk_size - 1) // chunk_size
            
            for i in range(0, len(data), chunk_size):
                chunk = data[i:i + chunk_size]
                future = executor.submit(self._process_chunk, chunk, process_func)
                futures.append(future)
            
            # 收集结果
            results = []
            completed_chunks = 0
            
            for future in as_completed(futures):
                try:
                    chunk_results = future.result()
                    results.extend(chunk_results)
                    completed_chunks += 1
                    
                    if progress_callback:
                        progress = completed_chunks / total_chunks
                        progress_callback(progress)
                        
                except Exception as e:
                    print(f"处理块时出错: {e}")
            
            return results
    
    def _multiprocessing_batch_process(self, 
                                     data: List[Any], 
                                     process_func: Callable,
                                     progress_callback: Optional[Callable] = None) -> List[Any]:
        """多进程批量处理"""
        max_workers = self.config.max_workers or mp.cpu_count()
        chunk_size = max(1, len(data) // (max_workers * 4))  # 动态调整块大小
        
        with ProcessPoolExecutor(max_workers=max_workers) as executor:
            # 分块提交任务
            futures = []
            total_chunks = (len(data) + chunk_size - 1) // chunk_size
            
            for i in range(0, len(data), chunk_size):
                chunk = data[i:i + chunk_size]
                future = executor.submit(_process_chunk_multiprocess, chunk, process_func)
                futures.append(future)
            
            # 收集结果
            results = []
            completed_chunks = 0
            
            for future in as_completed(futures):
                try:
                    chunk_results = future.result()
                    results.extend(chunk_results)
                    completed_chunks += 1
                    
                    if progress_callback:
                        progress = completed_chunks / total_chunks
                        progress_callback(progress)
                        
                except Exception as e:
                    print(f"处理块时出错: {e}")
            
            return results
    
    def _hybrid_batch_process(self, 
                            data: List[Any], 
                            process_func: Callable,
                            progress_callback: Optional[Callable] = None) -> List[Any]:
        """混合并行处理"""
        # 根据数据特征自适应选择策略
        data_size = len(data)
        data_complexity = self._estimate_complexity(data)
        
        if data_size > 10000 and data_complexity > 0.8:
            # 大数据且复杂，使用多进程
            return self._multiprocessing_batch_process(data, process_func, progress_callback)
        elif data_size > 1000:
            # 中等数据，使用多线程
            return self._threading_batch_process(data, process_func, progress_callback)
        else:
            # 小数据，使用顺序处理
            return self._sequential_batch_process(data, process_func, progress_callback)
    
    def _sequential_batch_process(self, 
                                data: List[Any], 
                                process_func: Callable,
                                progress_callback: Optional[Callable] = None) -> List[Any]:
        """顺序批处理"""
        results = []
        total_items = len(data)
        
        for i, item in enumerate(data):
            try:
                result = process_func(item)
                results.append(result)
            except Exception as e:
                print(f"处理项 {i} 时出错: {e}")
                results.append(None)
            
            if progress_callback and total_items > 0:
                progress_callback((i + 1) / total_items)
        
        return results
    
    def _process_chunk(self, chunk: List[Any], process_func: Callable) -> List[Any]:
        """处理单个块"""
        results = []
        for item in chunk:
            try:
                result = process_func(item)
                results.append(result)
            except Exception as e:
                print(f"处理项时出错: {e}")
                results.append(None)
        return results
    
    def _estimate_complexity(self, data: List[Any]) -> float:
        """估计数据复杂度"""
        if not data:
            return 0.0
        
        # 基于数据大小和类型估算复杂度
        size_factor = min(1.0, len(data) / 10000)
        
        # 检查数据类型复杂度
        type_complexity = 0.0
        if isinstance(data[0], np.ndarray):
            if data[0].dtype == np.float64:
                type_complexity = 0.8
            else:
                type_complexity = 0.5
        elif isinstance(data[0], dict):
            type_complexity = 0.6
        else:
            type_complexity = 0.3
        
        return (size_factor + type_complexity) / 2.0
    
    def get_stats(self) -> Dict[str, Any]:
        """获取性能统计"""
        return self.stats.copy()
    
    def reset_stats(self) -> None:
        """重置统计信息"""
        self.stats = {
            'total_tasks': 0,
            'completed_tasks': 0,
            'failed_tasks': 0,
            'total_processing_time': 0.0,
            'average_task_time': 0.0,
            'throughput': 0.0
        }


def _process_chunk_multiprocess(chunk: List[Any], process_func: Callable) -> List[Any]:
    """多进程处理的辅助函数（必须在模块顶层定义）"""
    results = []
    for item in chunk:
        try:
            result = process_func(item)
            results.append(result)
        except Exception as e:
            print(f"处理项时出错: {e}")
            results.append(None)
    return results


class LoadBalancer:
    """
    负载均衡器
    动态调整任务分配以优化性能
    """
    
    def __init__(self):
        self.worker_stats = {}
        self.task_history = []
        self.performance_window = 100
    
    def update_worker_performance(self, worker_id: str, task_time: float, task_size: int) -> None:
        """更新工作进程性能统计"""
        if worker_id not in self.worker_stats:
            self.worker_stats[worker_id] = {
                'task_times': [],
                'task_sizes': [],
                'average_time': 0.0,
                'throughput': 0.0
            }
        
        stats = self.worker_stats[worker_id]
        stats['task_times'].append(task_time)
        stats['task_sizes'].append(task_size)
        
        # 保持性能窗口大小
        if len(stats['task_times']) > self.performance_window:
            stats['task_times'].pop(0)
            stats['task_sizes'].pop(0)
        
        # 更新性能指标
        if stats['task_times']:
            stats['average_time'] = np.mean(stats['task_times'])
            total_work = sum(stats['task_sizes'])
            total_time = sum(stats['task_times'])
            stats['throughput'] = total_work / total_time if total_time > 0 else 0
    
    def get_best_worker(self, task_size: int) -> Optional[str]:
        """选择最佳工作进程"""
        if not self.worker_stats:
            return None
        
        # 计算每个工作进程对于给定任务大小的预期性能
        worker_scores = {}
        
        for worker_id, stats in self.worker_stats.items():
            # 基于历史性能预测任务完成时间
            expected_time = stats['average_time'] * (task_size / np.mean(stats['task_sizes']) if stats['task_sizes'] else 1)
            worker_scores[worker_id] = 1.0 / (expected_time + 1e-6)  # 转换为分数
        
        # 选择分数最高的工作进程
        return max(worker_scores, key=worker_scores.get) if worker_scores else None


class StreamProcessor:
    """
    流处理器
    支持增量处理和大数据集的流式处理
    """
    
    def __init__(self, config: ParallelConfig):
        self.config = config
        self.batch_processor = BatchProcessor(config)
        self.stream_buffer = queue.Queue(maxsize=config.batch_size * 4)
        self.processing_thread = None
        self.results_buffer = queue.Queue(maxsize=config.batch_size * 4)
        self.is_running = False
        
    def start_stream_processing(self, 
                               stream_source: Callable,
                               process_func: Callable,
                               result_callback: Optional[Callable] = None) -> None:
        """开始流式处理"""
        self.is_running = True
        
        def stream_worker():
            while self.is_running:
                try:
                    # 获取数据块
                    batch = []
                    timeout = 1.0
                    
                    while len(batch) < self.config.batch_size and not self.stream_buffer.empty():
                        try:
                            item = self.stream_buffer.get(timeout=timeout)
                            batch.append(item)
                        except queue.Empty:
                            break
                    
                    if batch:
                        # 处理数据块
                        results = self.batch_processor.process_batch(batch, process_func)
                        
                        # 存储结果
                        for result in results:
                            if result_callback:
                                result_callback(result)
                            else:
                                self.results_buffer.put(result)
                    
                except Exception as e:
                    print(f"流处理错误: {e}")
        
        self.processing_thread = threading.Thread(target=stream_worker)
        self.processing_thread.start()
    
    def stop_stream_processing(self) -> None:
        """停止流式处理"""
        self.is_running = False
        if self.processing_thread:
            self.processing_thread.join()
    
    def add_to_stream(self, data: Any) -> None:
        """添加数据到流"""
        try:
            self.stream_buffer.put(data, timeout=1.0)
        except queue.Full:
            print("流缓冲区已满，丢弃数据")


class PerformanceProfiler:
    """
    性能分析器
    实时监控和分析并行计算性能
    """
    
    def __init__(self):
        self.profiles = {}
        self.start_times = {}
        self.end_times = {}
        
    def start_profiling(self, operation_id: str) -> None:
        """开始性能分析"""
        self.start_times[operation_id] = time.time()
    
    def end_profiling(self, operation_id: str) -> None:
        """结束性能分析"""
        if operation_id in self.start_times:
            start_time = self.start_times[operation_id]
            end_time = time.time()
            duration = end_time - start_time
            
            if operation_id not in self.profiles:
                self.profiles[operation_id] = []
            
            self.profiles[operation_id].append(duration)
            
            # 清理时间记录
            del self.start_times[operation_id]
    
    def get_performance_report(self) -> Dict[str, Any]:
        """获取性能报告"""
        report = {}
        
        for operation_id, durations in self.profiles.items():
            if durations:
                report[operation_id] = {
                    'average_time': np.mean(durations),
                    'min_time': np.min(durations),
                    'max_time': np.max(durations),
                    'std_time': np.std(durations),
                    'total_calls': len(durations),
                    'total_time': np.sum(durations)
                }
        
        return report
    
    def clear_profiles(self) -> None:
        """清除性能分析记录"""
        self.profiles.clear()
        self.start_times.clear()
        self.end_times.clear()


# 全局性能分析器实例
_global_profiler = PerformanceProfiler()

def profile_parallel_operation(operation_name: str):
    """并行操作性能分析装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            _global_profiler.start_profiling(operation_name)
            result = func(*args, **kwargs)
            _global_profiler.end_profiling(operation_name)
            return result
        return wrapper
    return decorator


if __name__ == "__main__":
    # 并行计算和批量处理优化模块测试
    print("并行计算和批量处理优化模块测试")
    
    # 创建配置
    config = ParallelConfig(
        mode=ParallelMode.THREADING,
        strategy=ComputeStrategy.VECTORIZED,
        max_workers=4,
        chunk_size=100,
        batch_size=1000
    )
    
    # 测试批处理器
    batch_processor = BatchProcessor(config)
    
    # 生成测试数据
    test_data = [np.random.randn(10, 3) for _ in range(1000)]
    
    # 测试处理函数
    def calculate_distances(data):
        distances = []
        for point in data:
            dist = np.linalg.norm(point)
            distances.append(dist)
        return distances
    
    # 执行批量处理
    print("开始批量处理...")
    start_time = time.time()
    
    results = batch_processor.process_batch(
        test_data, 
        calculate_distances,
        progress_callback=lambda p: print(f"进度: {p:.1%}")
    )
    
    processing_time = time.time() - start_time
    print(f"批量处理完成，耗时: {processing_time:.2f}秒")
    print(f"处理了 {len(test_data)} 个数据块")
    print(f"结果前5个: {results[:5]}")
    
    # 获取性能统计
    stats = batch_processor.get_stats()
    print("性能统计:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # 测试GPU加速（如果可用）
    if config.use_gpu:
        gpu_processor = GPUAcceleratedCalculator(config)
        test_points = np.random.randn(100, 3)
        
        print("\\n测试GPU加速...")
        gpu_start = time.time()
        gpu_distances = gpu_processor.calculate_distances_gpu(test_points)
        gpu_time = time.time() - gpu_start
        
        print(f"GPU计算耗时: {gpu_time:.4f}秒")
        print(f"GPU结果形状: {gpu_distances.shape}")
    
    # 测试流处理器
    stream_processor = StreamProcessor(config)
    print("\\n测试流处理器...")
    
    def stream_process_func(data):
        return np.linalg.norm(data)
    
    def result_handler(result):
        pass  # 处理结果
    
    stream_processor.start_stream_processing(
        lambda: np.random.randn(10, 3),
        stream_process_func,
        result_handler
    )
    
    # 添加一些数据到流
    for i in range(50):
        stream_processor.add_to_stream(np.random.randn(10, 3))
        time.sleep(0.1)
    
    stream_processor.stop_stream_processing()
    
    print("并行计算和批量处理优化模块测试完成")