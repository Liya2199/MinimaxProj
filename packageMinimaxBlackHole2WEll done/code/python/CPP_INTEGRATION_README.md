# Python-C++黑洞引擎集成模块

一个完整的Python-C++引擎集成模块，提供高性能的黑洞光线追踪计算功能。

## 功能特性

### 🔧 核心功能
- **C++动态库加载**: 使用ctypes安全加载和管理C++动态库
- **数据转换**: 在C++数据结构和Python对象之间无缝转换
- **错误处理**: 完整的错误处理和异常管理系统
- **性能优化**: 内存管理、缓存优化和性能监控
- **并行计算**: 支持批量光线计算和多线程/多进程并行处理

### 📊 数据结构
- **Vector3D**: 3D向量数据结构
- **Ray**: 光线数据结构（位置、方向、波长、强度）
- **GeodesicResult**: 测地线计算结果
- **ProcessingResult**: 批处理结果统计

### 🚀 处理模式
- **单线程**: 顺序处理
- **多线程**: 基于ThreadPoolExecutor的并行处理
- **多进程**: 基于ProcessPoolExecutor的分布式处理
- **GPU加速**: 预留GPU计算接口（待实现）

## 模块结构

```
code/python/
├── __init__.py                 # 包初始化文件
├── core.py                     # 核心C++引擎接口
├── data_converter.py           # 数据转换器
├── error_handler.py            # 错误处理和异常管理
├── performance.py              # 性能优化和内存管理
├── parallel.py                 # 批量计算和并行处理
├── cpp_integration_demo.py     # 使用示例
└── CPP_INTEGRATION_README.md   # 本文档
```

## 安装依赖

```bash
pip install numpy psutil
```

## 快速开始

### 1. 基本使用

```python
from python.core import CppEngineInterface
from python.data_converter import Vector3D, Ray

# 创建引擎接口
engine = CppEngineInterface()

# 创建光线
ray = Ray(
    position=Vector3D(10.0, 0.0, 0.0),
    direction=Vector3D(-1.0, 0.0, 0.0),
    wavelength=500.0
)

# 计算光线轨迹
result = engine.calculate_ray(
    ray.position.to_array(), 
    ray.direction.to_array()
)

print(f"计算完成，轨迹点数: {len(result)}")

# 清理资源
engine.destroy_engine()
```

### 2. 批量处理

```python
from python.parallel import BatchCalculator, BatchConfig, ProcessingMode

# 创建批量计算器
calculator = BatchCalculator()

# 配置批处理
config = BatchConfig(
    batch_size=1000,
    processing_mode=ProcessingMode.MULTI_THREAD,
    max_workers=4,
    enable_progress=True
)

# 创建多条光线
rays = create_sample_rays(1000)

# 批量计算
result = calculator.calculate_batch_rays(rays, config)

print(f"批量计算完成:")
print(f"  成功率: {result.success_rate:.1f}%")
print(f"  处理时间: {result.processing_time:.2f}s")
```

### 3. 并行处理

```python
from python.parallel import parallel_ray_calculation

# 并行计算多条光线
result = parallel_ray_calculation(
    rays=rays,
    batch_size=500,
    max_workers=8
)

print(f"并行处理完成: {result.success_count} 条成功")
```

### 4. 数据转换

```python
from python.data_converter import DataConverter

converter = DataConverter()

# Python向量转C++数组
vector = Vector3D(1.0, 2.0, 3.0)
cpp_array = converter.python_to_cpp_vector3(vector)

# C++数组转Python向量
python_vector = converter.cpp_to_python_vector3(cpp_array)

# 批量转换
positions, directions = converter.python_batch_to_cpp(rays)
```

### 5. 性能优化

```python
from python.performance import performance_optimizer, memory_manager

# 使用缓存
@performance_optimizer.memoize(maxsize=128)
def expensive_calculation(x):
    # 耗时计算
    return x * x

# 内存管理
memory_stats = memory_manager.get_memory_stats()
print(f"内存使用: {memory_stats.memory_usage_percent:.1f}%")

# 分配和释放内存
block = memory_manager.allocate(1024)  # 1KB
memory_manager.deallocate(block)
```

### 6. 错误处理

```python
from python.error_handler import ErrorHandler, ErrorType, ErrorSeverity

error_handler = ErrorHandler()

try:
    # 可能有风险的代码
    result = risky_operation()
except Exception as e:
    error_info = error_handler.handle_error(
        e,
        ErrorType.FUNCTION_CALL_ERROR,
        ErrorSeverity.MEDIUM,
        {'operation': 'risky_operation'}
    )
    print(f"错误ID: {error_info.error_id}")
```

## 高级功能

### 自定义批处理配置

```python
from python.parallel import BatchConfig, ProcessingMode

config = BatchConfig(
    batch_size=2000,           # 批处理大小
    max_workers=8,             # 最大工作进程数
    processing_mode=ProcessingMode.MULTI_PROCESS,  # 处理模式
    timeout=600.0,             # 超时时间(秒)
    memory_limit_mb=4096,      # 内存限制(MB)
    enable_progress=True       # 启用进度显示
)
```

### 性能监控

```python
from python.performance import performance_optimizer

# 函数性能分析
result, stats = performance_optimizer.profile_function(
    heavy_computation, arg1, arg2
)

print(f"执行时间: {stats['execution_time']:.3f}s")
print(f"内存变化: {stats['memory_delta_mb']:.2f}MB")
```

### 内存池管理

```python
from python.performance import MemoryPoolType, memory_manager

# 不同大小的内存池
small_pool = memory_manager.pools[MemoryPoolType.SMALL]
medium_pool = memory_manager.pools[MemoryPoolType.MEDIUM]
large_pool = memory_manager.pools[MemoryPoolType.LARGE]

# 查看池统计
pool_stats = memory_manager.get_pool_stats()
print(pool_stats)
```

## 错误处理

模块提供了完整的错误处理系统：

- **ErrorType**: 定义了各种错误类型
- **ErrorSeverity**: 定义了错误严重程度
- **ErrorHandler**: 提供错误捕获、记录和管理功能
- **RetryManager**: 提供重试机制
- **CircuitBreaker**: 提供熔断器模式

### 错误类型

```python
from python.error_handler import ErrorType

ErrorType.LIBRARY_LOAD_ERROR      # 库加载错误
ErrorType.FUNCTION_CALL_ERROR     # 函数调用错误
ErrorType.DATA_CONVERSION_ERROR   # 数据转换错误
ErrorType.MEMORY_ERROR            # 内存错误
ErrorType.TIMEOUT_ERROR           # 超时错误
ErrorType.VALIDATION_ERROR        # 验证错误
```

## 性能特性

### 内存管理
- **内存池**: 小、中、大三种内存池
- **垃圾回收**: 自动和手动垃圾回收
- **内存监控**: 实时内存使用监控

### 缓存优化
- **函数缓存**: LRU缓存装饰器
- **批处理缓存**: 批量计算结果缓存
- **自适应缓存**: 根据系统资源调整缓存大小

### 并行处理
- **多线程**: CPU密集型计算的多线程处理
- **多进程**: 真正的并行处理
- **负载均衡**: 自动负载分配

## 示例代码

运行完整示例：

```bash
cd /workspace/code/python
python cpp_integration_demo.py
```

示例包含：
- 基本使用演示
- 批量处理演示
- 并行处理演示
- 数据转换演示
- 性能优化演示
- 错误处理演示

## 性能基准

典型性能数据（仅供参考）：

- **单条光线计算**: ~1-5ms
- **批量处理**: 1000条光线 < 10秒
- **并行处理**: 加速比 2-4x（取决于CPU核心数）
- **内存使用**: 平均 < 100MB（1000条光线）
- **缓存加速**: 5-50x（取决于计算复杂度）

## 配置选项

### 环境变量

```bash
# C++库路径
export BLACKHOLE_LIB_PATH="/path/to/libblackhole.so"

# 并行处理工作进程数
export WORKER_PROCESSES=4

# 内存限制(MB)
export MEMORY_LIMIT_MB=2048

# 启用详细日志
export PYTHON_LOG_LEVEL=DEBUG
```

### 配置文件

创建配置文件 `config.yaml`：

```yaml
# 批处理配置
batch:
  size: 1000
  timeout: 300
  max_workers: 4

# 内存管理
memory:
  limit_mb: 4096
  gc_threshold: 90

# 缓存配置
cache:
  max_size: 128
  ttl: 3600

# 错误处理
error:
  max_history: 1000
  retry_count: 3
  circuit_breaker_threshold: 5
```

## 故障排除

### 常见问题

1. **C++库加载失败**
   ```
   解决方案：检查库文件路径和权限
   ```

2. **内存不足**
   ```
   解决方案：减少batch_size或增加系统内存
   ```

3. **并行处理速度慢**
   ```
   解决方案：调整max_workers参数，通常为CPU核心数
   ```

4. **数据转换错误**
   ```
   解决方案：检查输入数据格式和类型
   ```

### 调试模式

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# 启用详细日志
from python.core import CppEngineInterface
engine = CppEngineInterface()
```

## 扩展和自定义

### 自定义数据转换器

```python
from python.data_converter import DataConverter

class CustomDataConverter(DataConverter):
    def custom_conversion(self, data):
        # 自定义转换逻辑
        return converted_data
```

### 自定义并行处理器

```python
from python.parallel import ParallelProcessor

class CustomParallelProcessor(ParallelProcessor):
    def custom_parallel_method(self, data):
        # 自定义并行处理逻辑
        return result
```

## 贡献

欢迎提交问题和功能请求！

### 开发环境设置

```bash
# 克隆项目
git clone <repository>
cd python-cpp-integration

# 安装开发依赖
pip install -r requirements-dev.txt

# 运行测试
python -m pytest tests/

# 运行示例
python cpp_integration_demo.py
```

## 许可证

本项目采用 MIT 许可证。

## 更新日志

### v1.0.0
- 初始版本发布
- 基础C++集成功能
- 批量光线计算
- 并行处理支持
- 性能优化和内存管理
- 完整的错误处理系统