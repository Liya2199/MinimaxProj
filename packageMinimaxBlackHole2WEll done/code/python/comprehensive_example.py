#!/usr/bin/env python3
"""
综合使用示例
展示Python-C++集成模块的所有核心功能
"""

import os
import sys
import time
import logging
import numpy as np
from typing import List, Dict, Any

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(__file__))

# 导入集成模块
from ctypes_interface import create_enhanced_interface, get_interface_info
from data_converter import Vector3D, Ray, GeodesicResult, GeodesicPoint, DataConverter
from parallel import BatchCalculator, BatchConfig, ProcessingMode, parallel_ray_calculation
from performance import performance_optimizer, memory_manager
from error_handler import ErrorHandler, ErrorType, ErrorSeverity
from cpp_integration_config import print_environment_status, get_config

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ComprehensiveExample:
    """综合示例类"""
    
    def __init__(self):
        """初始化"""
        self.interface = None
        self.engine_handle = None
        self.data_converter = DataConverter()
        self.error_handler = ErrorHandler()
        
    def setup(self):
        """设置环境"""
        logger.info("开始设置综合示例环境...")
        
        # 显示环境状态
        print("=" * 60)
        print("Python-C++黑洞物理引擎 - 综合示例")
        print("=" * 60)
        print_environment_status()
        print()
        
        # 获取接口信息
        interface_info = get_interface_info()
        logger.info(f"接口信息: {interface_info}")
        
        # 创建增强接口
        try:
            self.interface = create_enhanced_interface()
            logger.info("✓ 增强接口创建成功")
        except Exception as e:
            logger.error(f"✗ 增强接口创建失败: {e}")
            raise
        
        # 创建黑洞引擎
        try:
            # 创建一个2倍太阳质量的黑洞
            self.engine_handle = self.interface.create_engine(2.0)
            logger.info(f"✓ 黑洞引擎创建成功 (句柄: {self.engine_handle})")
        except Exception as e:
            logger.error(f"✗ 黑洞引擎创建失败: {e}")
            raise
    
    def demonstrate_basic_usage(self):
        """演示基本使用"""
        logger.info("\n" + "="*50)
        logger.info("1. 基本使用演示")
        logger.info("="*50)
        
        # 获取黑洞参数
        try:
            schwarzschild_radius = self.interface.get_schwarzschild_radius(self.engine_handle)
            photon_sphere_radius = self.interface.get_photon_sphere_radius(self.engine_handle)
            
            logger.info(f"施瓦西半径: {schwarzschild_radius:.6f} 几何单位")
            logger.info(f"光子球半径: {photon_sphere_radius:.6f} 几何单位")
            logger.info(f"光子球/施瓦西半径比: {photon_sphere_radius/schwarzschild_radius:.3f}")
            
        except Exception as e:
            logger.error(f"获取黑洞参数失败: {e}")
    
    def demonstrate_data_conversion(self):
        """演示数据转换"""
        logger.info("\n" + "="*50)
        logger.info("2. 数据转换演示")
        logger.info("="*50)
        
        # 测试Vector3D转换
        python_vec = Vector3D(1.0, 2.0, 3.0)
        cpp_array = self.data_converter.python_to_cpp_vector3(python_vec)
        recovered_vec = self.data_converter.cpp_to_python_vector3(cpp_array)
        
        logger.info(f"原始向量: {python_vec}")
        logger.info(f"恢复向量: {recovered_vec}")
        logger.info(f"转换成功: {python_vec == recovered_vec}")
        
        # 测试Ray转换
        ray = Ray(
            position=Vector3D(10.0, 0.0, 0.0),
            direction=Vector3D(-1.0, 0.0, 0.0),
            wavelength=500.0,
            intensity=1.0
        )
        
        cpp_ray_array = self.data_converter.python_to_cpp_ray(ray)
        recovered_ray = self.data_converter.cpp_to_python_ray(cpp_ray_array)
        
        logger.info(f"光线转换测试:")
        logger.info(f"  原始: pos={ray.position}, dir={ray.direction}, λ={ray.wavelength}")
        logger.info(f"  恢复: pos={recovered_ray.position}, dir={recovered_ray.direction}, λ={recovered_ray.wavelength}")
        
    def demonstrate_batch_processing(self):
        """演示批量处理"""
        logger.info("\n" + "="*50)
        logger.info("3. 批量处理演示")
        logger.info("="*50)
        
        # 创建示例光线
        rays = []
        for i in range(50):
            angle = (i / 50) * 2 * np.pi
            distance = 20.0 + i * 0.2
            
            x = distance * np.cos(angle)
            y = distance * np.sin(angle)
            z = 0.0
            
            # 指向黑洞中心的方向
            direction_x = -x / distance
            direction_y = -y / distance
            direction_z = 0.0
            
            ray = Ray(
                position=Vector3D(x, y, z),
                direction=Vector3D(direction_x, direction_y, direction_z),
                wavelength=400 + i * 2,  # 不同波长
                intensity=1.0
            )
            rays.append(ray)
        
        logger.info(f"创建了 {len(rays)} 条示例光线")
        
        # 创建批量计算器
        calculator = BatchCalculator()
        
        # 配置批处理
        config = BatchConfig(
            batch_size=25,
            processing_mode=ProcessingMode.MULTI_THREAD,
            max_workers=4,
            enable_progress=True
        )
        
        logger.info("开始批量光线计算...")
        start_time = time.time()
        
        try:
            result = calculator.calculate_batch_rays(rays, config)
            
            processing_time = time.time() - start_time
            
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
            logger.error(f"批量处理失败: {e}")
    
    def demonstrate_parallel_processing(self):
        """演示并行处理"""
        logger.info("\n" + "="*50)
        logger.info("4. 并行处理演示")
        logger.info("="*50)
        
        # 创建更多光线用于并行处理
        rays = []
        for i in range(100):
            angle = (i / 100) * 2 * np.pi
            distance = 30.0 + i * 0.1
            
            x = distance * np.cos(angle)
            y = distance * np.sin(angle)
            z = np.sin(angle * 2) * 5.0  # 添加一些3D变化
            
            # 向黑洞中心的光线
            direction_x = -x / distance
            direction_y = -y / distance
            direction_z = -z / distance
            
            ray = Ray(
                position=Vector3D(x, y, z),
                direction=Vector3D(direction_x, direction_y, direction_z),
                wavelength=400 + i * 1.5,
                intensity=1.0
            )
            rays.append(ray)
        
        logger.info(f"创建了 {len(rays)} 条3D光线用于并行处理")
        
        # 使用并行计算
        logger.info("开始并行光线计算...")
        start_time = time.time()
        
        try:
            result = parallel_ray_calculation(
                rays=rays,
                batch_size=50,
                max_workers=8
            )
            
            processing_time = time.time() - start_time
            
            logger.info(f"并行计算完成:")
            logger.info(f"  成功: {result.success_count}")
            logger.info(f"  失败: {result.failure_count}")
            logger.info(f"  成功率: {result.success_rate:.1f}%")
            logger.info(f"  处理时间: {processing_time:.2f}s")
            logger.info(f"  光线处理速度: {len(rays)/processing_time:.2f} 射线/秒")
            
        except Exception as e:
            logger.error(f"并行处理失败: {e}")
    
    def demonstrate_performance_optimization(self):
        """演示性能优化"""
        logger.info("\n" + "="*50)
        logger.info("5. 性能优化演示")
        logger.info("="*50)
        
        # 测试缓存效果
        @performance_optimizer.memoize(maxsize=64)
        def expensive_calculation(x: float, y: float) -> float:
            """模拟耗时计算"""
            time.sleep(0.01)  # 模拟10ms的计算
            return x**2 + y**2 + x*y
        
        logger.info("测试缓存效果...")
        
        # 第一次调用（未缓存）
        start_time = time.time()
        result1 = expensive_calculation(100.0, 200.0)
        time1 = time.time() - start_time
        
        # 第二次调用（使用缓存）
        start_time = time.time()
        result2 = expensive_calculation(100.0, 200.0)
        time2 = time.time() - start_time
        
        logger.info(f"第一次调用: {result1}, 用时: {time1*1000:.2f}ms")
        logger.info(f"第二次调用: {result2}, 用时: {time2*1000:.2f}ms")
        logger.info(f"缓存加速比: {time1/time2 if time2 > 0 else '无穷大'}x")
        
        # 测试内存管理
        logger.info("测试内存管理...")
        memory_before = memory_manager.get_memory_stats()
        
        # 分配一些内存块
        allocated_blocks = []
        for i in range(50):
            block = memory_manager.allocate(2048)  # 2KB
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
    
    def demonstrate_error_handling(self):
        """演示错误处理"""
        logger.info("\n" + "="*50)
        logger.info("6. 错误处理演示")
        logger.info("="*50)
        
        # 模拟各种错误
        try:
            # 模拟值错误
            raise ValueError("测试值错误")
        except ValueError as e:
            error_info = self.error_handler.handle_error(
                e, 
                ErrorType.VALIDATION_ERROR,
                ErrorSeverity.MEDIUM,
                {'test_data': 'sample'}
            )
            logger.info(f"捕获并处理值错误: {error_info.error_id}")
        
        try:
            # 模拟库加载错误
            raise OSError("模拟库文件未找到")
        except OSError as e:
            error_info = self.error_handler.handle_library_error(e, "/nonexistent/library.so")
            logger.info(f"处理库加载错误: {error_info.error_id}")
        
        # 获取错误统计
        stats = self.error_handler.get_error_statistics()
        logger.info(f"错误统计: {stats}")
    
    def demonstrate_engine_info(self):
        """演示引擎信息获取"""
        logger.info("\n" + "="*50)
        logger.info("7. 引擎信息演示")
        logger.info("="*50)
        
        try:
            # 获取详细的引擎信息
            engine_info = self.interface.get_engine_info(self.engine_handle)
            logger.info("引擎详细信息:")
            for key, value in engine_info.items():
                if isinstance(value, dict):
                    logger.info(f"  {key}:")
                    for sub_key, sub_value in value.items():
                        logger.info(f"    {sub_key}: {sub_value}")
                else:
                    logger.info(f"  {key}: {value}")
            
            # 显示可用函数列表
            functions = self.interface.list_available_functions()
            logger.info(f"可用函数数量: {len(functions)}")
            logger.info(f"部分可用函数: {functions[:10]}...")
            
        except Exception as e:
            logger.error(f"获取引擎信息失败: {e}")
    
    def cleanup(self):
        """清理资源"""
        logger.info("\n" + "="*50)
        logger.info("清理资源")
        logger.info("="*50)
        
        # 清理引擎
        if self.engine_handle:
            try:
                self.interface.destroy_engine(self.engine_handle)
                logger.info("✓ 引擎已销毁")
            except Exception as e:
                logger.warning(f"引擎销毁时出错: {e}")
        
        # 关闭接口
        if self.interface:
            try:
                self.interface.close()
                logger.info("✓ 接口已关闭")
            except Exception as e:
                logger.warning(f"接口关闭时出错: {e}")
        
        # 内存优化
        try:
            memory_manager.optimize_memory()
            logger.info("✓ 内存已优化")
        except Exception as e:
            logger.warning(f"内存优化时出错: {e}")
    
    def run(self):
        """运行完整示例"""
        try:
            # 设置环境
            self.setup()
            
            # 运行各种演示
            self.demonstrate_basic_usage()
            self.demonstrate_data_conversion()
            self.demonstrate_batch_processing()
            self.demonstrate_parallel_processing()
            self.demonstrate_performance_optimization()
            self.demonstrate_error_handling()
            self.demonstrate_engine_info()
            
        except Exception as e:
            logger.error(f"示例运行失败: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            # 清理资源
            self.cleanup()
        
        logger.info("\n" + "="*60)
        logger.info("综合示例完成！")
        logger.info("="*60)


def main():
    """主函数"""
    print("欢迎使用Python-C++黑洞物理引擎综合示例")
    print("本示例将展示集成模块的所有核心功能")
    print()
    
    # 运行综合示例
    example = ComprehensiveExample()
    example.run()


if __name__ == "__main__":
    main()