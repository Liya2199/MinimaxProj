"""
Python-C++黑洞引擎集成模块使用示例
演示如何使用Python-C++集成模块进行黑洞光线计算
"""

import sys
import os
import logging
import time
import numpy as np
from typing import List, Dict, Any

# 添加模块路径
sys.path.append(os.path.dirname(__file__))

from core import CppEngineInterface, EngineError
from data_converter import Vector3D, Ray, DataConverter
from parallel import BatchCalculator, BatchConfig, ProcessingMode, parallel_ray_calculation
from performance import performance_optimizer, memory_manager
from error_handler import ErrorHandler

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_sample_rays(count: int = 100) -> List[Ray]:
    """
    创建示例光线
    
    Args:
        count: 光线数量
        
    Returns:
        光线列表
    """
    rays = []
    
    # 创建不同角度的光线
    for i in range(count):
        angle = (i / count) * 2 * np.pi
        distance = 10.0 + i * 0.1  # 距离黑洞中心的距离
        
        # 初始位置（圆形排列）
        x = distance * np.cos(angle)
        y = distance * np.sin(angle)
        z = 0.0
        
        # 初始方向（指向中心）
        direction_x = -x / distance
        direction_y = -y / distance
        direction_z = 0.0
        
        # 随机波长
        wavelength = 400 + i * 2  # nm
        
        ray = Ray(
            position=Vector3D(x, y, z),
            direction=Vector3D(direction_x, direction_y, direction_z),
            wavelength=wavelength,
            intensity=1.0
        )
        
        rays.append(ray)
    
    return rays


def demo_basic_usage():
    """演示基本使用方法"""
    logger.info("=== 基本使用示例 ===")
    
    try:
        # 创建引擎接口
        engine = CppEngineInterface()
        logger.info("C++引擎初始化成功")
        
        # 创建数据转换器
        converter = DataConverter()
        
        # 测试单个光线计算
        ray = Ray(
            position=Vector3D(10.0, 0.0, 0.0),
            direction=Vector3D(-1.0, 0.0, 0.0),
            wavelength=500.0
        )
        
        logger.info("计算单条光线轨迹...")
        result = engine.calculate_ray(ray.position.to_array(), ray.direction.to_array())
        logger.info(f"单条光线计算完成，结果点数: {len(result)}")
        
        # 清理资源
        engine.destroy_engine()
        logger.info("基本使用示例完成")
        
    except EngineError as e:
        logger.error(f"引擎错误: {e}")
    except Exception as e:
        logger.error(f"未知错误: {e}")


def demo_batch_processing():
    """演示批量处理"""
    logger.info("=== 批量处理示例 ===")
    
    try:
        # 创建示例光线
        rays = create_sample_rays(50)
        logger.info(f"创建了 {len(rays)} 条示例光线")
        
        # 创建批量计算器
        calculator = BatchCalculator()
        
        # 配置批处理
        config = BatchConfig(
            batch_size=20,
            processing_mode=ProcessingMode.MULTI_THREAD,
            max_workers=4,
            enable_progress=True
        )
        
        logger.info("开始批量光线计算...")
        start_time = time.time()
        
        result = calculator.calculate_batch_rays(rays, config)
        
        processing_time = time.time() - start_time
        
        # 显示结果
        logger.info(f"批量计算完成:")
        logger.info(f"  成功: {result.success_count}")
        logger.info(f"  失败: {result.failure_count}")
        logger.info(f"  成功率: {result.success_rate:.1f}%")
        logger.info(f"  处理时间: {processing_time:.2f}s")
        logger.info(f"  平均每条光线: {processing_time/len(rays)*1000:.2f}ms")
        
        # 显示性能统计
        stats = calculator.get_performance_stats()
        logger.info(f"性能统计: {stats}")
        
    except Exception as e:
        logger.error(f"批量处理错误: {e}")


def demo_parallel_processing():
    """演示并行处理"""
    logger.info("=== 并行处理示例 ===")
    
    try:
        # 创建更多光线
        rays = create_sample_rays(100)
        logger.info(f"创建了 {len(rays)} 条示例光线")
        
        # 使用并行计算
        logger.info("开始并行光线计算...")
        start_time = time.time()
        
        result = parallel_ray_calculation(
            rays=rays,
            batch_size=25,
            max_workers=4
        )
        
        processing_time = time.time() - start_time
        
        # 显示结果
        logger.info(f"并行计算完成:")
        logger.info(f"  成功: {result.success_count}")
        logger.info(f"  失败: {result.failure_count}")
        logger.info(f"  成功率: {result.success_rate:.1f}%")
        logger.info(f"  处理时间: {processing_time:.2f}s")
        logger.info(f"  光线处理速度: {len(rays)/processing_time:.2f} 射线/秒")
        
    except Exception as e:
        logger.error(f"并行处理错误: {e}")


def demo_data_conversion():
    """演示数据转换"""
    logger.info("=== 数据转换示例 ===")
    
    try:
        converter = DataConverter()
        
        # 测试向量转换
        python_vector = Vector3D(1.0, 2.0, 3.0)
        cpp_array = converter.python_to_cpp_vector3(python_vector)
        recovered_vector = converter.cpp_to_python_vector3(cpp_array)
        
        logger.info(f"原始向量: {python_vector}")
        logger.info(f"恢复向量: {recovered_vector}")
        logger.info(f"转换成功: {python_vector == recovered_vector}")
        
        # 测试光线转换
        ray = Ray(
            position=Vector3D(5.0, 0.0, 0.0),
            direction=Vector3D(0.0, 1.0, 0.0),
            wavelength=650.0
        )
        
        cpp_ray_array = converter.python_to_cpp_ray(ray)
        recovered_ray = converter.cpp_to_python_ray(cpp_ray_array)
        
        logger.info(f"原始光线: {ray.position}, {ray.direction}, λ={ray.wavelength}")
        logger.info(f"恢复光线: {recovered_ray.position}, {recovered_ray.direction}, λ={recovered_ray.wavelength}")
        
        # 测试批量转换
        rays = create_sample_rays(10)
        pos_array, dir_array = converter.python_batch_to_cpp(rays)
        
        logger.info(f"批量转换成功，位置数组长度: {len(pos_array)}, 方向数组长度: {len(dir_array)}")
        logger.info("数据转换示例完成")
        
    except Exception as e:
        logger.error(f"数据转换错误: {e}")


def demo_performance_optimization():
    """演示性能优化"""
    logger.info("=== 性能优化示例 ===")
    
    try:
        # 测试缓存
        @performance_optimizer.memoize(maxsize=64)
        def expensive_function(x: int) -> int:
            time.sleep(0.01)  # 模拟耗时操作
            return x * x + x + 1
        
        logger.info("测试缓存效果...")
        
        # 第一次调用（未缓存）
        start_time = time.time()
        result1 = expensive_function(100)
        time1 = time.time() - start_time
        
        # 第二次调用（使用缓存）
        start_time = time.time()
        result2 = expensive_function(100)
        time2 = time.time() - start_time
        
        logger.info(f"第一次调用: {result1}, 用时: {time1*1000:.2f}ms")
        logger.info(f"第二次调用: {result2}, 用时: {time2*1000:.2f}ms")
        logger.info(f"缓存加速比: {time1/time2 if time2 > 0 else '无穷大'}x")
        
        # 测试内存管理
        logger.info("测试内存管理...")
        memory_before = memory_manager.get_memory_stats()
        
        # 分配一些内存
        allocated_blocks = []
        for i in range(100):
            block = memory_manager.allocate(1024)  # 1KB
            allocated_blocks.append(block)
        
        memory_during = memory_manager.get_memory_stats()
        
        # 释放内存
        for block in allocated_blocks:
            memory_manager.deallocate(block)
        
        memory_after = memory_manager.get_memory_stats()
        
        logger.info(f"内存使用情况:")
        logger.info(f"  分配前: {memory_before.memory_usage_percent:.1f}%")
        logger.info(f"  分配中: {memory_during.memory_usage_percent:.1f}%")
        logger.info(f"  释放后: {memory_after.memory_usage_percent:.1f}%")
        
        # 获取内存池统计
        pool_stats = memory_manager.get_pool_stats()
        logger.info(f"内存池统计: {pool_stats}")
        
        logger.info("性能优化示例完成")
        
    except Exception as e:
        logger.error(f"性能优化错误: {e}")


def demo_error_handling():
    """演示错误处理"""
    logger.info("=== 错误处理示例 ===")
    
    try:
        error_handler = ErrorHandler()
        
        # 模拟各种错误
        try:
            raise ValueError("测试值错误")
        except ValueError as e:
            error_info = error_handler.handle_error(
                e, 
                error_type=ErrorType.VALIDATION_ERROR,
                severity=ErrorSeverity.MEDIUM,
                context={'test_data': 'sample'}
            )
            logger.info(f"捕获并处理错误: {error_info.error_id}")
        
        # 模拟库加载错误
        try:
            raise OSError("库文件未找到")
        except OSError as e:
            error_info = error_handler.handle_library_error(e, "/nonexistent/library.so")
            logger.info(f"处理库加载错误: {error_info.error_id}")
        
        # 获取错误统计
        stats = error_handler.get_error_statistics()
        logger.info(f"错误统计: {stats}")
        
        logger.info("错误处理示例完成")
        
    except Exception as e:
        logger.error(f"错误处理示例错误: {e}")


def main():
    """主函数"""
    logger.info("Python-C++黑洞引擎集成模块演示开始")
    
    # 记录开始时的内存使用
    initial_memory = memory_manager.get_memory_stats()
    logger.info(f"初始内存使用: {initial_memory.memory_usage_percent:.1f}%")
    
    try:
        # 运行各种示例
        demo_basic_usage()
        demo_data_conversion()
        demo_batch_processing()
        demo_parallel_processing()
        demo_performance_optimization()
        demo_error_handling()
        
        # 记录最终内存使用
        final_memory = memory_manager.get_memory_stats()
        logger.info(f"最终内存使用: {final_memory.memory_usage_percent:.1f}%")
        logger.info(f"内存变化: {final_memory.memory_usage_percent - initial_memory.memory_usage_percent:.1f}%")
        
        logger.info("所有演示完成！")
        
    except KeyboardInterrupt:
        logger.info("用户中断演示")
    except Exception as e:
        logger.error(f"演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # 清理资源
        logger.info("清理资源...")
        memory_manager.cleanup()
        logger.info("演示结束")


if __name__ == "__main__":
    main()