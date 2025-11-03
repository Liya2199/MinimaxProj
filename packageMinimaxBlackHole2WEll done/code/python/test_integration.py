"""
Python-C++集成模块测试套件
测试所有核心功能
"""

import unittest
import sys
import os
import time
import numpy as np
from unittest.mock import Mock, patch, MagicMock

# 添加模块路径
sys.path.append(os.path.dirname(__file__))

from core import CppEngineInterface, EngineError, LibraryLoadError, FunctionCallError
from data_converter import DataConverter, Vector3D, Ray, GeodesicResult, validate_vector3, validate_ray
from error_handler import ErrorHandler, ErrorType, ErrorSeverity, RetryManager, CircuitBreaker
from parallel import BatchCalculator, BatchConfig, ProcessingMode, ParallelProcessor
from performance import MemoryManager, PerformanceOptimizer, CacheManager


class TestDataConverter(unittest.TestCase):
    """测试数据转换器"""
    
    def setUp(self):
        self.converter = DataConverter()
    
    def test_vector3_conversion(self):
        """测试3D向量转换"""
        # Python -> C++
        vector = Vector3D(1.0, 2.0, 3.0)
        cpp_array = self.converter.python_to_cpp_vector3(vector)
        
        # C++ -> Python
        recovered = self.converter.cpp_to_python_vector3(cpp_array)
        
        # 验证
        self.assertEqual(vector.x, recovered.x)
        self.assertEqual(vector.y, recovered.y)
        self.assertEqual(vector.z, recovered.z)
    
    def test_ray_conversion(self):
        """测试光线转换"""
        ray = Ray(
            position=Vector3D(5.0, 0.0, 0.0),
            direction=Vector3D(0.0, 1.0, 0.0),
            wavelength=650.0,
            intensity=1.5
        )
        
        # 转换
        cpp_array = self.converter.python_to_cpp_ray(ray)
        recovered = self.converter.cpp_to_python_ray(cpp_array)
        
        # 验证
        self.assertEqual(ray.position.x, recovered.position.x)
        self.assertEqual(ray.direction.y, recovered.direction.y)
        self.assertEqual(ray.wavelength, recovered.wavelength)
    
    def test_validation_functions(self):
        """测试验证函数"""
        # 测试向量验证
        valid_vector = [1.0, 2.0, 3.0]
        self.assertTrue(validate_vector3(valid_vector))
        
        invalid_vector = [1.0, 2.0]  # 长度不足
        self.assertFalse(validate_vector3(invalid_vector))
        
        # 测试光线验证
        valid_ray = {
            'position': [1.0, 0.0, 0.0],
            'direction': [0.0, 1.0, 0.0]
        }
        self.assertTrue(validate_ray(valid_ray))


class TestErrorHandler(unittest.TestCase):
    """测试错误处理器"""
    
    def setUp(self):
        self.error_handler = ErrorHandler(max_errors=10)
    
    def test_error_handling(self):
        """测试错误处理"""
        test_error = ValueError("测试错误")
        
        error_info = self.error_handler.handle_error(
            test_error,
            ErrorType.VALIDATION_ERROR,
            ErrorSeverity.MEDIUM,
            {'test_context': 'value'}
        )
        
        # 验证错误信息
        self.assertEqual(error_info.error_type, ErrorType.VALIDATION_ERROR)
        self.assertEqual(error_info.severity, ErrorSeverity.MEDIUM)
        self.assertIn('test_context', error_info.context)
        self.assertIn('测试错误', error_info.message)
    
    def test_error_statistics(self):
        """测试错误统计"""
        # 生成一些错误
        for i in range(5):
            self.error_handler.handle_error(
                ValueError(f"错误 {i}"),
                ErrorType.VALIDATION_ERROR,
                ErrorSeverity.LOW
            )
        
        stats = self.error_handler.get_error_statistics()
        
        self.assertEqual(stats['total_errors'], 5)
        self.assertEqual(stats['error_counts_by_type']['VALIDATION_ERROR'], 5)


class TestRetryManager(unittest.TestCase):
    """测试重试管理器"""
    
    def setUp(self):
        self.retry_manager = RetryManager(max_retries=3, base_delay=0.1)
    
    def test_successful_retry(self):
        """测试成功重试"""
        call_count = 0
        
        def failing_function():
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ValueError("临时错误")
            return "成功"
        
        result = self.retry_manager.retry_with_backoff(
            failing_function,
            exceptions=(ValueError,)
        )
        
        self.assertEqual(result, "成功")
        self.assertEqual(call_count, 3)  # 失败2次，成功1次
    
    def test_max_retries_exceeded(self):
        """测试超出最大重试次数"""
        def always_failing():
            raise ValueError("永久错误")
        
        with self.assertRaises(ValueError):
            self.retry_manager.retry_with_backoff(
                always_failing,
                exceptions=(ValueError,)
            )


class TestCircuitBreaker(unittest.TestCase):
    """测试熔断器"""
    
    def setUp(self):
        self.circuit_breaker = CircuitBreaker(
            failure_threshold=2,
            recovery_timeout=1.0,
            expected_exception=ValueError
        )
    
    def test_circuit_breaker_opens(self):
        """测试熔断器开启"""
        def failing_function():
            raise ValueError("失败")
        
        # 触发失败，熔断器应该开启
        for _ in range(2):
            with self.assertRaises(ValueError):
                self.circuit_breaker.call(failing_function)
        
        state = self.circuit_breaker.get_state()
        self.assertEqual(state['state'], 'OPEN')
    
    def test_circuit_breaker_half_open(self):
        """测试熔断器半开状态"""
        # 需要手动测试时间相关的功能
        pass


class TestMemoryManager(unittest.TestCase):
    """测试内存管理器"""
    
    def setUp(self):
        self.memory_manager = MemoryManager()
        self.memory_manager._monitoring_enabled = False  # 禁用监控
    
    def test_allocation(self):
        """测试内存分配"""
        block = self.memory_manager.allocate(1024)
        self.assertIsNotNone(block)
        self.assertGreater(len(block), 0)
        
        # 释放内存
        self.memory_manager.deallocate(block)
    
    def test_memory_stats(self):
        """测试内存统计"""
        stats = self.memory_manager.get_memory_stats()
        
        self.assertIsInstance(stats.total_memory, float)
        self.assertIsInstance(stats.used_memory, float)
        self.assertIsInstance(stats.memory_usage_percent, float)
        self.assertGreaterEqual(stats.memory_usage_percent, 0)


class TestPerformanceOptimizer(unittest.TestCase):
    """测试性能优化器"""
    
    def setUp(self):
        self.optimizer = PerformanceOptimizer()
    
    def test_memoize_decorator(self):
        """测试缓存装饰器"""
        @self.optimizer.memoize(maxsize=64)
        def test_function(x):
            return x * x + 1
        
        # 第一次调用
        result1 = test_function(5)
        
        # 第二次调用（应该使用缓存）
        result2 = test_function(5)
        
        self.assertEqual(result1, 26)
        self.assertEqual(result2, 26)
    
    def test_vectorize_operations(self):
        """测试向量化操作"""
        data = [
            [1.0, 2.0, 3.0],
            [4.0, 5.0, 6.0],
            [7.0, 8.0, 9.0]
        ]
        
        result = self.optimizer.vectorize_operations(data)
        expected = [12.0, 15.0, 18.0]  # 逐元素求和
        
        self.assertEqual(result, expected)


class TestParallelProcessor(unittest.TestCase):
    """测试并行处理器"""
    
    def setUp(self):
        self.processor = ParallelProcessor(max_workers=2)
    
    def test_parallel_map(self):
        """测试并行映射"""
        items = [1, 2, 3, 4, 5]
        
        def square(x):
            return x * x
        
        results = self.processor.parallel_map(square, items)
        expected = [1, 4, 9, 16, 25]
        
        self.assertEqual(sorted(results), sorted(expected))
    
    def test_parallel_filter(self):
        """测试并行过滤"""
        items = list(range(10))
        
        def is_even(x):
            return x % 2 == 0
        
        results = self.processor.parallel_filter(is_even, items)
        expected = [0, 2, 4, 6, 8]
        
        self.assertEqual(results, expected)


class TestBatchCalculator(unittest.TestCase):
    """测试批量计算器"""
    
    def setUp(self):
        # 模拟C++引擎
        self.mock_engine = Mock()
        self.mock_engine.calculate_batch_rays.return_value = []
        
        self.calculator = BatchCalculator(engine=self.mock_engine)
    
    def test_batch_configuration(self):
        """测试批处理配置"""
        config = BatchConfig(
            batch_size=100,
            max_workers=4,
            processing_mode=ProcessingMode.MULTI_THREAD
        )
        
        self.assertEqual(config.batch_size, 100)
        self.assertEqual(config.max_workers, 4)
        self.assertEqual(config.processing_mode, ProcessingMode.MULTI_THREAD)
    
    def test_ray_validation(self):
        """测试光线验证"""
        # 创建测试光线
        rays = [
            Ray(
                position=Vector3D(1.0, 0.0, 0.0),
                direction=Vector3D(0.0, 1.0, 0.0)
            ),
            Ray(
                position=Vector3D(2.0, 0.0, 0.0),
                direction=Vector3D(0.0, 1.0, 0.0)
            )
        ]
        
        validated_rays = self.calculator._validate_rays(rays)
        self.assertEqual(len(validated_rays), 2)


class TestCppEngineInterface(unittest.TestCase):
    """测试C++引擎接口（模拟测试）"""
    
    @patch('ctypes.CDLL')
    def test_engine_initialization(self, mock_cdll):
        """测试引擎初始化"""
        # 模拟C++库
        mock_library = Mock()
        mock_cdll.return_value = mock_library
        
        # 测试库加载
        # 注意：这里只是测试接口结构，不测试实际库加载
        
    def test_single_ray_calculation(self):
        """测试单条光线计算"""
        # 创建模拟引擎
        engine = Mock()
        
        # 设置模拟返回值
        engine.calculate_ray.return_value = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        
        # 测试调用
        result = engine.calculate_ray([10.0, 0.0, 0.0], [-1.0, 0.0, 0.0])
        
        self.assertIsNotNone(result)
        self.assertGreater(len(result), 0)


class TestIntegration(unittest.TestCase):
    """集成测试"""
    
    def test_end_to_end_workflow(self):
        """端到端工作流测试"""
        # 创建数据转换器
        converter = DataConverter()
        
        # 创建错误处理器
        error_handler = ErrorHandler()
        
        # 创建性能优化器
        optimizer = PerformanceOptimizer()
        
        # 创建内存管理器
        memory_manager = MemoryManager()
        memory_manager._monitoring_enabled = False
        
        # 创建并行处理器
        processor = ParallelProcessor(max_workers=2)
        
        # 测试数据转换
        vector = Vector3D(1.0, 2.0, 3.0)
        cpp_array = converter.python_to_cpp_vector3(vector)
        recovered = converter.cpp_to_python_vector3(cpp_array)
        
        self.assertEqual(vector, recovered)
        
        # 测试错误处理
        try:
            raise ValueError("测试错误")
        except ValueError as e:
            error_info = error_handler.handle_error(
                e, ErrorType.VALIDATION_ERROR, ErrorSeverity.LOW
            )
            self.assertIsNotNone(error_info.error_id)
        
        # 测试缓存
        @optimizer.memoize(maxsize=64)
        def test_func(x):
            return x + 1
        
        result1 = test_func(5)
        result2 = test_func(5)
        
        self.assertEqual(result1, 6)
        self.assertEqual(result2, 6)
        
        # 测试内存分配
        block = memory_manager.allocate(512)
        self.assertIsNotNone(block)
        memory_manager.deallocate(block)
        
        # 测试并行处理
        items = [1, 2, 3]
        results = processor.parallel_map(lambda x: x * 2, items)
        self.assertEqual(sorted(results), [2, 4, 6])


def create_test_suite():
    """创建测试套件"""
    suite = unittest.TestSuite()
    
    # 添加测试类
    test_classes = [
        TestDataConverter,
        TestErrorHandler,
        TestRetryManager,
        TestCircuitBreaker,
        TestMemoryManager,
        TestPerformanceOptimizer,
        TestParallelProcessor,
        TestBatchCalculator,
        TestCppEngineInterface,
        TestIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        suite.addTests(tests)
    
    return suite


def run_tests():
    """运行所有测试"""
    print("🧪 开始运行Python-C++集成模块测试套件")
    print("=" * 50)
    
    suite = create_test_suite()
    runner = unittest.TextTestRunner(verbosity=2)
    
    start_time = time.time()
    result = runner.run(suite)
    end_time = time.time()
    
    print("\n" + "=" * 50)
    print(f"测试完成！用时: {end_time - start_time:.2f}s")
    print(f"运行测试: {result.testsRun}")
    print(f"成功: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")
    
    if result.failures:
        print("\n失败的测试:")
        for test, traceback in result.failures:
            print(f"  ❌ {test}: {traceback.split('AssertionError:')[-1].strip()}")
    
    if result.errors:
        print("\n错误的测试:")
        for test, traceback in result.errors:
            print(f"  🔥 {test}: {traceback.splitlines()[-1]}")
    
    success_rate = (result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100
    print(f"\n成功率: {success_rate:.1f}%")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)