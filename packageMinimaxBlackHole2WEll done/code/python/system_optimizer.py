#!/usr/bin/env python3
"""
系统性能优化配置和启动脚本
整合所有优化组件，提供统一的优化接口
"""

import os
import sys
import time
import logging
import argparse
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import json
import psutil

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

# 导入优化模块
from performance_optimizer import (
    PerformanceOptimizer, PerformanceConfig, 
    MemoryPool, CacheManager, MemoryOptimizer,
    ParallelProcessor, get_global_optimizer
)
from data_structure_optimizer import (
    CacheOptimizedDataContainer, FastGeodesicCalculator,
    OptimizationProfile, SpaceTimeTree, PerformanceBenchmark
)
from parallel_optimizer import (
    BatchProcessor, ParallelConfig, ParallelMode,
    ComputeStrategy, GPUAcceleratedCalculator, StreamProcessor,
    PerformanceProfiler
)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class SystemOptimizationConfig:
    """系统级优化配置"""
    # 基础配置
    enable_all_optimizations: bool = True
    
    # C++引擎优化
    cpp_optimization_level: str = "O3"  # O0, O1, O2, O3, Ofast
    enable_simd: bool = True
    enable_openmp: bool = True
    enable_lto: bool = True  # 链接时优化
    
    # Python内存优化
    enable_memory_pool: bool = True
    memory_pool_size: int = 10000
    memory_optimization_threshold: float = 0.8
    garbage_collection_frequency: int = 100
    
    # 缓存优化
    enable_caching: bool = True
    cache_size: int = 10000
    cache_type: str = "lru"  # lru, lfu, fifo
    
    # 并行计算优化
    enable_parallel_processing: bool = True
    parallel_mode: str = "threading"  # threading, multiprocessing, hybrid
    max_workers: Optional[int] = None
    chunk_size: int = 1000
    batch_size: int = 10000
    
    # GPU加速
    enable_gpu_acceleration: bool = False
    gpu_memory_fraction: float = 0.8
    
    # 数据结构优化
    enable_data_structure_optimization: bool = True
    use_simd_vectors: bool = True
    cache_line_alignment: int = 64
    
    # 性能监控
    enable_profiling: bool = True
    profiling_output_file: str = "performance_profile.json"
    
    # 自动调优
    enable_auto_tuning: bool = True
    tuning_iterations: int = 10


class OptimizationTuner:
    """自动参数调优器"""
    
    def __init__(self, config: SystemOptimizationConfig):
        self.config = config
        self.benchmark_results = {}
        
    def tune_for_hardware(self) -> SystemOptimizationConfig:
        """根据硬件自动调优参数"""
        logger.info("开始自动硬件调优...")
        
        # 检测CPU核心数
        cpu_count = psutil.cpu_count()
        logical_cores = psutil.cpu_count(logical=True)
        
        # 检测内存
        memory_gb = psutil.virtual_memory().total / (1024**3)
        
        # 检测GPU
        gpu_available = self._detect_gpu()
        
        # 根据硬件能力调整配置
        optimized_config = SystemOptimizationConfig()
        
        # 并行计算调优
        if cpu_count >= 8:
            optimized_config.max_workers = min(cpu_count, 16)
            optimized_config.parallel_mode = "hybrid"
        elif cpu_count >= 4:
            optimized_config.max_workers = cpu_count
            optimized_config.parallel_mode = "threading"
        else:
            optimized_config.max_workers = 2
            optimized_config.parallel_mode = "threading"
        
        # 内存调优
        if memory_gb >= 32:
            optimized_config.memory_pool_size = 50000
            optimized_config.cache_size = 50000
            optimized_config.batch_size = 50000
        elif memory_gb >= 16:
            optimized_config.memory_pool_size = 20000
            optimized_config.cache_size = 20000
            optimized_config.batch_size = 20000
        else:
            optimized_config.memory_pool_size = 10000
            optimized_config.cache_size = 10000
            optimized_config.batch_size = 10000
        
        # GPU调优
        if gpu_available:
            optimized_config.enable_gpu_acceleration = True
            optimized_config.gpu_memory_fraction = 0.7
        else:
            optimized_config.enable_gpu_acceleration = False
        
        # 调优批处理参数
        optimized_config.chunk_size = min(optimized_config.max_workers * 50, 2000)
        
        logger.info(f"硬件调优完成: CPU={cpu_count}核, 内存={memory_gb:.1f}GB, GPU={gpu_available}")
        
        return optimized_config
    
    def _detect_gpu(self) -> bool:
        """检测GPU可用性"""
        try:
            import numba
            return hasattr(numba, 'cuda') and numba.cuda.is_available()
        except ImportError:
            pass
        
        try:
            import cupy
            return True
        except ImportError:
            pass
        
        try:
            import torch
            return torch.cuda.is_available()
        except ImportError:
            pass
        
        return False
    
    def benchmark_parameter_combinations(self, 
                                       param_combinations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """基准测试参数组合"""
        logger.info(f"开始参数组合基准测试，共 {len(param_combinations)} 种组合")
        
        benchmark_results = {}
        
        for i, params in enumerate(param_combinations):
            logger.info(f"测试参数组合 {i+1}/{len(param_combinations)}: {params}")
            
            try:
                # 创建测试配置
                test_config = SystemOptimizationConfig()
                for key, value in params.items():
                    if hasattr(test_config, key):
                        setattr(test_config, key, value)
                
                # 运行基准测试
                performance_score = self._run_benchmark(test_config)
                benchmark_results[f"combination_{i}"] = {
                    'parameters': params,
                    'performance_score': performance_score,
                    'memory_usage': self._measure_memory_usage(),
                    'throughput': self._measure_throughput()
                }
                
            except Exception as e:
                logger.error(f"参数组合 {i} 测试失败: {e}")
                benchmark_results[f"combination_{i}"] = {
                    'parameters': params,
                    'performance_score': 0,
                    'error': str(e)
                }
        
        # 找出最佳参数组合
        best_combination = max(
            benchmark_results.items(),
            key=lambda x: x[1].get('performance_score', 0)
        )
        
        logger.info(f"最佳参数组合: {best_combination[0]} (得分: {best_combination[1]['performance_score']:.2f})")
        
        return benchmark_results
    
    def _run_benchmark(self, config: SystemOptimizationConfig) -> float:
        """运行性能基准测试"""
        # 创建优化器
        optimizer = self._create_optimizer(config)
        
        # 运行测试数据
        test_data = self._generate_test_data(1000)
        
        start_time = time.time()
        
        # 执行优化计算
        for _ in range(config.tuning_iterations):
            results = optimizer.optimize_batch(
                test_data, 
                lambda x: x * x + 1,  # 简单的计算函数
                use_processes=(config.parallel_mode == "multiprocessing")
            )
        
        end_time = time.time()
        total_time = end_time - start_time
        
        # 计算性能得分（越高越好）
        throughput = len(test_data) * config.tuning_iterations / total_time
        return throughput
    
    def _measure_memory_usage(self) -> float:
        """测量内存使用量"""
        process = psutil.Process()
        return process.memory_info().rss / (1024 * 1024)  # MB
    
    def _measure_throughput(self) -> float:
        """测量吞吐量"""
        # 简单的吞吐量测试
        data = list(range(10000))
        start_time = time.time()
        results = [x * 2 for x in data]
        end_time = time.time()
        
        return len(data) / (end_time - start_time)
    
    def _generate_test_data(self, size: int) -> List[int]:
        """生成测试数据"""
        return list(range(size))
    
    def _create_optimizer(self, config: SystemOptimizationConfig) -> PerformanceOptimizer:
        """创建优化器实例"""
        perf_config = PerformanceConfig(
            enable_memory_pool=config.enable_memory_pool,
            memory_pool_size=config.memory_pool_size,
            enable_caching=config.enable_caching,
            cache_size=config.cache_size,
            cache_type=config.cache_type,
            enable_parallel=config.enable_parallel_processing,
            max_workers=config.max_workers,
            enable_vectorization=config.use_simd_vectors,
            memory_optimization_threshold=config.memory_optimization_threshold,
            gc_frequency=config.garbage_collection_frequency
        )
        
        return PerformanceOptimizer(perf_config)


class SystemOptimizer:
    """系统级优化管理器"""
    
    def __init__(self, config: Optional[SystemOptimizationConfig] = None):
        self.config = config or SystemOptimizationConfig()
        self.optimizer = None
        self.tuner = OptimizationTuner(self.config)
        self.profiler = PerformanceProfiler()
        
        # 初始化组件
        self.components = {}
        
    def initialize(self) -> None:
        """初始化优化系统"""
        logger.info("初始化系统优化组件...")
        
        # 自动调优
        if self.config.enable_auto_tuning:
            self.config = self.tuner.tune_for_hardware()
        
        # 创建性能优化器
        perf_config = PerformanceConfig(
            enable_memory_pool=self.config.enable_memory_pool,
            memory_pool_size=self.config.memory_pool_size,
            enable_caching=self.config.enable_caching,
            cache_size=self.config.cache_size,
            cache_type=self.config.cache_type,
            enable_parallel=self.config.enable_parallel_processing,
            max_workers=self.config.max_workers,
            enable_vectorization=self.config.use_simd_vectors,
            memory_optimization_threshold=self.config.memory_optimization_threshold,
            gc_frequency=self.config.garbage_collection_frequency
        )
        
        self.optimizer = PerformanceOptimizer(perf_config)
        
        # 初始化其他组件
        self._initialize_data_structures()
        self._initialize_parallel_processing()
        self._initialize_profiling()
        
        logger.info("系统优化组件初始化完成")
    
    def _initialize_data_structures(self) -> None:
        """初始化数据结构优化"""
        if not self.config.enable_data_structure_optimization:
            return
        
        profile = OptimizationProfile(
            use_simd=self.config.enable_simd,
            cache_alignment=self.config.cache_line_alignment,
            prefetch_distance=16,
            batch_size=self.config.chunk_size
        )
        
        self.components['data_container'] = CacheOptimizedDataContainer(10000)
        self.components['calculator'] = FastGeodesicCalculator(profile)
        self.components['spacetime_tree'] = SpaceTimeTree(1000)
        
        logger.info("数据结构优化组件初始化完成")
    
    def _initialize_parallel_processing(self) -> None:
        """初始化并行处理组件"""
        if not self.config.enable_parallel_processing:
            return
        
        # 选择并行模式
        mode_map = {
            'threading': ParallelMode.THREADING,
            'multiprocessing': ParallelMode.MULTIPROCESSING,
            'hybrid': ParallelMode.HYBRID
        }
        
        parallel_config = ParallelConfig(
            mode=mode_map.get(self.config.parallel_mode, ParallelMode.THREADING),
            strategy=ComputeStrategy.VECTORIZED,
            max_workers=self.config.max_workers,
            chunk_size=self.config.chunk_size,
            batch_size=self.config.batch_size,
            use_gpu=self.config.enable_gpu_acceleration,
            gpu_memory_fraction=self.config.gpu_memory_fraction,
            enable_load_balancing=True,
            enable_profiling=self.config.enable_profiling
        )
        
        self.components['batch_processor'] = BatchProcessor(parallel_config)
        
        if self.config.enable_gpu_acceleration:
            self.components['gpu_calculator'] = GPUAcceleratedCalculator(parallel_config)
        
        logger.info(f"并行处理组件初始化完成: 模式={self.config.parallel_mode}")
    
    def _initialize_profiling(self) -> None:
        """初始化性能分析"""
        if self.config.enable_profiling:
            self.profiler = PerformanceProfiler()
            logger.info("性能分析组件初始化完成")
    
    def optimize_calculation(self, 
                           func: callable, 
                           *args, 
                           cache_key: Optional[str] = None,
                           **kwargs) -> Any:
        """优化单个计算"""
        if not self.optimizer:
            raise RuntimeError("系统未初始化，请先调用initialize()")
        
        return self.optimizer.optimize_calculation(func, *args, cache_key=cache_key, **kwargs)
    
    def optimize_batch(self, 
                      data: List[Any], 
                      process_func: callable,
                      use_processes: bool = False) -> List[Any]:
        """优化批量处理"""
        if 'batch_processor' not in self.components:
            # 使用基础优化器
            return self.optimizer.optimize_batch(data, process_func, use_processes=use_processes)
        
        return self.components['batch_processor'].process_batch(data, process_func)
    
    def get_performance_report(self) -> Dict[str, Any]:
        """获取性能报告"""
        report = {
            'config': self.config.__dict__,
            'system_info': self._get_system_info(),
            'optimizer_stats': self.optimizer.get_performance_report() if self.optimizer else {},
            'component_stats': {},
            'profiling_data': self.profiler.get_performance_report() if self.config.enable_profiling else {}
        }
        
        # 组件统计
        for name, component in self.components.items():
            if hasattr(component, 'get_stats'):
                report['component_stats'][name] = component.get_stats()
            elif hasattr(component, 'get_performance_report'):
                report['component_stats'][name] = component.get_performance_report()
        
        return report
    
    def save_optimization_report(self, filename: Optional[str] = None) -> None:
        """保存优化报告"""
        if not filename:
            filename = self.config.profiling_output_file
        
        report = self.get_performance_report()
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            logger.info(f"性能报告已保存到: {filename}")
        except Exception as e:
            logger.error(f"保存报告失败: {e}")
    
    def _get_system_info(self) -> Dict[str, Any]:
        """获取系统信息"""
        return {
            'cpu_count': psutil.cpu_count(),
            'memory_total_gb': psutil.virtual_memory().total / (1024**3),
            'memory_available_gb': psutil.virtual_memory().available / (1024**3),
            'cpu_usage_percent': psutil.cpu_percent(),
            'memory_usage_percent': psutil.virtual_memory().percent,
            'platform': sys.platform,
            'python_version': sys.version
        }
    
    def run_optimization_demo(self) -> None:
        """运行优化演示"""
        logger.info("开始优化演示...")
        
        # 生成测试数据
        test_data = list(range(10000))
        
        # 测试函数
        def complex_calculation(x):
            return x * x + 2 * x + 1
        
        # 1. 单个计算优化
        logger.info("测试单个计算优化...")
        start_time = time.time()
        result = self.optimize_calculation(complex_calculation, 1000)
        single_time = time.time() - start_time
        logger.info(f"单个计算结果: {result}, 耗时: {single_time:.6f}秒")
        
        # 2. 批量处理优化
        logger.info("测试批量处理优化...")
        start_time = time.time()
        batch_results = self.optimize_batch(test_data, complex_calculation, use_processes=True)
        batch_time = time.time() - start_time
        logger.info(f"批量处理完成，处理了 {len(batch_results)} 项，耗时: {batch_time:.4f}秒")
        
        # 3. 内存优化
        logger.info("测试内存优化...")
        memory_before = psutil.Process().memory_info().rss / (1024**2)
        memory_optimization = self.optimizer.optimize_memory_usage()
        memory_after = psutil.Process().memory_info().rss / (1024**2)
        
        logger.info(f"内存优化: {memory_before:.1f}MB -> {memory_after:.1f}MB")
        logger.info(f"内存优化操作: {memory_optimization.get('actions_taken', [])}")
        
        # 4. 性能报告
        logger.info("生成性能报告...")
        report = self.get_performance_report()
        
        logger.info("性能报告摘要:")
        logger.info(f"  系统CPU: {report['system_info']['cpu_count']} 核")
        logger.info(f"  系统内存: {report['system_info']['memory_total_gb']:.1f} GB")
        logger.info(f"  优化器统计: {len(report['optimizer_stats'])} 项")
        logger.info(f"  组件数量: {len(report['component_stats'])} 个")
        
        # 5. 保存详细报告
        self.save_optimization_report()
        
        logger.info("优化演示完成")
    
    def cleanup(self) -> None:
        """清理资源"""
        if self.optimizer:
            self.optimizer.cleanup()
        
        logger.info("系统优化资源清理完成")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="黑洞物理模拟系统性能优化器")
    parser.add_argument('--config', type=str, help='配置文件路径')
    parser.add_argument('--demo', action='store_true', help='运行优化演示')
    parser.add_argument('--benchmark', action='store_true', help='运行基准测试')
    parser.add_argument('--tune', action='store_true', help='运行参数调优')
    parser.add_argument('--output', type=str, default='optimization_report.json', 
                       help='输出报告文件名')
    
    args = parser.parse_args()
    
    # 加载配置
    config = SystemOptimizationConfig()
    if args.config and os.path.exists(args.config):
        try:
            with open(args.config, 'r', encoding='utf-8') as f:
                config_dict = json.load(f)
                for key, value in config_dict.items():
                    if hasattr(config, key):
                        setattr(config, key, value)
            logger.info(f"已加载配置文件: {args.config}")
        except Exception as e:
            logger.error(f"加载配置文件失败: {e}")
    
    # 创建系统优化器
    optimizer = SystemOptimizer(config)
    
    try:
        # 初始化
        optimizer.initialize()
        
        # 运行演示
        if args.demo:
            optimizer.run_optimization_demo()
        
        # 运行基准测试
        elif args.benchmark:
            logger.info("运行基准测试...")
            # 这里可以添加具体的基准测试代码
            optimizer.run_optimization_demo()
        
        # 参数调优
        elif args.tune:
            logger.info("运行参数调优...")
            tuner = OptimizationTuner(config)
            param_combinations = [
                {'parallel_mode': 'threading', 'max_workers': 4, 'chunk_size': 500},
                {'parallel_mode': 'multiprocessing', 'max_workers': 2, 'chunk_size': 1000},
                {'parallel_mode': 'hybrid', 'max_workers': 6, 'chunk_size': 2000},
            ]
            results = tuner.benchmark_parameter_combinations(param_combinations)
            
            # 保存调优结果
            with open('tuning_results.json', 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            
            logger.info("参数调优完成，结果已保存到 tuning_results.json")
        
        else:
            # 默认运行优化演示
            optimizer.run_optimization_demo()
        
        # 保存报告
        optimizer.save_optimization_report(args.output)
        
    except KeyboardInterrupt:
        logger.info("用户中断操作")
    except Exception as e:
        logger.error(f"执行过程中发生错误: {e}")
        raise
    finally:
        optimizer.cleanup()


if __name__ == "__main__":
    main()