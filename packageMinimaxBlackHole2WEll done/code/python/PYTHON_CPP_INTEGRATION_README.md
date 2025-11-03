# Python-C++黑洞物理引擎集成模块

## 概述

本模块提供了Python与C++黑洞物理引擎的完整集成解决方案，实现了高性能的计算引擎与Python可视化的完美结合。

## 功能特性

### 1. 核心功能
- ✅ 使用ctypes加载C++动态库
- ✅ C++与Python数据结构无缝转换
- ✅ 完整的错误处理和异常管理
- ✅ 性能优化和内存管理
- ✅ 批量光线计算和并行处理

### 2. 架构组件

#### Python模块组件
```
code/python/
├── core.py                    # C++引擎接口核心
├── ctypes_interface.py        # ctypes接口适配器
├── data_converter.py          # 数据结构转换器
├── error_handler.py           # 错误处理和异常管理
├── performance.py             # 性能优化和内存管理
├── parallel.py                # 批量光线计算和并行处理
├── cpp_integration_config.py  # 集成配置管理
├── cpp_integration_demo.py    # 完整使用示例
└── build_and_test_integration.py  # 构建和测试脚本
```

#### C++源码组件
```
code/cpp/blackhole/
├── BlackHolePhysicsEngine.cpp     # 物理引擎核心
├── PythonBindings.cpp/.h          # Python绑定接口
├── geodesic_solver.cpp/.h         # 测地线求解器
├── schwarzschild.cpp/.hpp         # 施瓦西黑洞实现
├── PythonBindings.h               # Python绑定头文件
├── CMakeLists_shared.txt          # 动态库构建配置
└── build_shared_library.sh        # 构建脚本
```

## 快速开始

### 1. 环境检查

首先运行环境检查，确保所有依赖项都已安装：

```python
# 检查环境状态
from cpp_integration_config import print_environment_status

print_environment_status()
```

### 2. 自动构建

运行完整的构建和测试流程：

```bash
cd code/python
python3 build_and_test_integration.py
```

### 3. 基本使用

#### 创建接口实例
```python
from ctypes_interface import create_enhanced_interface

# 创建增强接口
interface = create_enhanced_interface()

# 或者指定库路径
interface = create_enhanced_interface("/path/to/blackhole.so")
```

#### 创建黑洞引擎
```python
# 创建引擎（默认质量=1.0）
engine_handle = interface.create_engine(1.0)

# 或指定质量
engine_handle = interface.create_engine(2.5)  # 2.5倍太阳质量
```

#### 配置引擎
```python
config = {
    "black_hole_mass": 2.5,
    "tolerance": 1e-10,
    "initial_step": 0.01,
    "adaptive_stepping": True,
    "energy_conservation": True
}

interface.set_config(engine_handle, config)
```

#### 获取黑洞参数
```python
# 获取施瓦西半径
schwarzschild_radius = interface.get_schwarzschild_radius(engine_handle)
print(f"施瓦西半径: {schwarzschild_radius:.6f}")

# 获取光子球半径
photon_sphere_radius = interface.get_photon_sphere_radius(engine_handle)
print(f"光子球半径: {photon_sphere_radius:.6f}")
```

#### 计算光线轨迹
```python
# 计算光线轨迹
trajectory = interface.compute_light_ray(
    engine_handle=engine_handle,
    impact_parameter=5.0,      # 冲击参数
    initial_radius=50.0,       # 初始半径
    final_radius=100.0         # 最终半径
)
```

#### 清理资源
```python
# 销毁引擎
interface.destroy_engine(engine_handle)

# 关闭接口
interface.close()
```

### 4. 高级功能

#### 批量处理
```python
from parallel import BatchCalculator, BatchConfig, ProcessingMode
from data_converter import Ray, Vector3D

# 创建批量计算器
calculator = BatchCalculator()

# 配置批处理
config = BatchConfig(
    batch_size=1000,
    processing_mode=ProcessingMode.MULTI_THREAD,
    max_workers=4,
    enable_progress=True
)

# 创建光线列表
rays = []
for i in range(100):
    ray = Ray(
        position=Vector3D(10.0 + i, 0.0, 0.0),
        direction=Vector3D(-1.0, 0.0, 0.0),
        wavelength=500.0
    )
    rays.append(ray)

# 批量计算
result = calculator.calculate_batch_rays(rays, config)
print(f"成功: {result.success_count}, 失败: {result.failure_count}")
```

#### 并行处理
```python
from parallel import parallel_ray_calculation

# 并行光线计算
result = parallel_ray_calculation(
    rays=rays,
    batch_size=100,
    max_workers=8
)
```

#### 性能监控
```python
from performance import performance_optimizer, memory_manager

# 获取内存统计
memory_stats = memory_manager.get_memory_stats()
print(f"内存使用率: {memory_stats.memory_usage_percent:.1f}%")

# 使用缓存优化
@performance_optimizer.memoize(maxsize=64)
def expensive_calculation(x):
    # 耗时计算
    return complex_calculation(x)

# 第一次调用（未缓存）
result1 = expensive_calculation(100)  # 耗时较长

# 第二次调用（使用缓存）
result2 = expensive_calculation(100)  # 快速返回
```

#### 错误处理
```python
from error_handler import error_handler, ErrorType, ErrorSeverity

@error_handler(ErrorType.VALIDATION_ERROR, ErrorSeverity.MEDIUM)
def validate_input(data):
    # 验证输入数据
    if not is_valid(data):
        raise ValueError("无效的数据")
    return process_data(data)
```

## 数据结构

### Vector3D
```python
from data_converter import Vector3D

# 创建3D向量
vec = Vector3D(1.0, 2.0, 3.0)

# 转换为数组
array = vec.to_array()  # [1.0, 2.0, 3.0]

# 计算模长
magnitude = vec.magnitude()

# 标准化
vec.normalize()
```

### Ray（光线）
```python
from data_converter import Ray, Vector3D

# 创建光线
ray = Ray(
    position=Vector3D(10.0, 0.0, 0.0),
    direction=Vector3D(-1.0, 0.0, 0.0),
    wavelength=500.0,      # 波长(nm)
    intensity=1.0          # 强度
)

# 转换为字典
ray_dict = ray.to_dict()

# 从字典创建
ray = Ray.from_dict(ray_dict)
```

### GeodesicResult（测地线结果）
```python
from data_converter import GeodesicResult, GeodesicPoint, Vector3D

# 创建测地线点
point = GeodesicPoint(
    position=Vector3D(1.0, 2.0, 3.0),
    time=0.1,
    affine_parameter=0.01
)

# 创建结果
result = GeodesicResult(
    points=[point1, point2, point3],
    total_time=1.0,
    status="SUCCESS"
)

# 转换为字典
result_dict = result.to_dict()
```

## 配置选项

### 引擎配置
```python
config = {
    "black_hole_mass": 1.0,           # 黑洞质量（几何单位）
    "tolerance": 1e-12,               # 数值容差
    "initial_step": 0.01,             # 初始步长
    "min_step": 1e-6,                 # 最小步长
    "max_step": 0.1,                  # 最大步长
    "adaptive_stepping": True,        # 启用自适应步长
    "energy_conservation": True,      # 启用能量守恒
}
```

### 批处理配置
```python
config = BatchConfig(
    batch_size=1000,                  # 批处理大小
    max_workers=4,                    # 最大工作线程数
    processing_mode=ProcessingMode.MULTI_THREAD,
    timeout=300.0,                    # 超时时间（秒）
    memory_limit_mb=1024.0,           # 内存限制（MB）
    enable_progress=True,             # 启用进度显示
    retry_count=3                     # 重试次数
)
```

## 错误处理

### 异常类型
- `CppInterfaceError`: ctypes接口异常
- `LibraryNotFoundError`: 库文件未找到异常
- `FunctionNotFoundError`: 函数未找到异常
- `EngineError`: 引擎异常基类
- `LibraryLoadError`: 库加载异常
- `FunctionCallError`: 函数调用异常

### 使用示例
```python
from core import EngineError
from ctypes_interface import LibraryNotFoundError, FunctionNotFoundError

try:
    interface = create_enhanced_interface()
    engine = interface.create_engine(1.0)
except LibraryNotFoundError as e:
    print(f"库文件未找到: {e}")
except FunctionNotFoundError as e:
    print(f"函数未找到: {e}")
except EngineError as e:
    print(f"引擎错误: {e}")
```

## 性能优化

### 内存管理
```python
from performance import memory_manager

# 获取内存池统计
pool_stats = memory_manager.get_pool_stats()

# 强制垃圾回收
memory_manager.force_garbage_collection()

# 内存优化
memory_manager.optimize_memory()
```

### 缓存优化
```python
from performance import cache_manager

# 缓存数据
cache_manager.set("key", value, ttl=3600)  # 1小时生存时间

# 获取缓存数据
value = cache_manager.get("key")

# 清理过期条目
cache_manager.cleanup_expired()
```

## 故障排除

### 常见问题

#### 1. 库文件未找到
**问题**: `LibraryNotFoundError: 库文件不存在`

**解决方案**:
- 运行构建脚本：`./build_shared_library.sh`
- 检查库文件路径是否正确
- 确保库文件具有正确的权限

#### 2. 函数未找到
**问题**: `FunctionNotFoundError: create_engine函数未找到`

**解决方案**:
- 确保使用正确的Python绑定版本
- 检查C++编译是否包含Python绑定代码
- 验证库文件版本兼容性

#### 3. 内存不足
**问题**: 批量计算时内存不足

**解决方案**:
```python
# 减小批处理大小
config = BatchConfig(batch_size=100)

# 启用内存管理
memory_manager.optimize_memory()

# 使用多进程而非多线程
config.processing_mode = ProcessingMode.MULTI_PROCESS
```

#### 4. 数值不稳定
**问题**: 计算结果不准确或发散

**解决方案**:
```python
# 调整数值容差
config["tolerance"] = 1e-15

# 启用能量守恒
config["energy_conservation"] = True

# 调整步长范围
config["min_step"] = 1e-8
config["max_step"] = 0.01
```

### 调试模式

#### 启用详细输出
```python
interface.set_verbose(engine_handle, True)

# 获取调试信息
debug_info = interface.get_debug_info(engine_handle)
print(debug_info)
```

#### 性能分析
```python
from performance import performance_optimizer

# 分析函数性能
result, stats = performance_optimizer.profile_function(
    expensive_function, arg1, arg2
)
print(f"执行时间: {stats['execution_time']:.3f}s")
print(f"内存变化: {stats['memory_delta_mb']:.2f}MB")
```

## 构建说明

### 手动构建步骤

1. **准备环境**
```bash
# 安装依赖
sudo apt-get install cmake g++ python3-dev python3-numpy

# 或者在macOS上
brew install cmake gcc python numpy
```

2. **构建动态库**
```bash
cd code/cpp/blackhole
chmod +x build_shared_library.sh
./build_shared_library.sh
```

3. **验证构建**
```bash
# 运行测试
./python_binding_test

# 检查库文件
ls -la *.so *.dylib *.dll
```

### CMake配置选项

- `ENABLE_HIGH_PRECISION`: 启用高精度计算（默认ON）
- `ENABLE_OPENMP`: 启用OpenMP并行（默认OFF）
- `ENABLE_PROFILING`: 启用性能分析（默认OFF）

```bash
cmake -DENABLE_OPENMP=ON -DENABLE_PROFILING=ON ..
```

## 性能基准

### 测试环境
- CPU: Intel i7-9750H @ 2.60GHz
- 内存: 16GB DDR4
- Python: 3.9.7
- 编译优化: -O3

### 基准结果
- 引擎创建: ~1.2ms
- 单条光线计算: ~15ms
- 批量计算(1000条): ~1.2s
- 内存使用: ~50MB (1000条光线)

## 贡献指南

### 开发环境设置
```bash
git clone <repository>
cd python_cpp_integration
pip install -r requirements.txt
```

### 测试
```bash
# 运行所有测试
python3 build_and_test_integration.py

# 运行单个模块测试
python3 -m pytest tests/
```

### 提交规范
- 遵循PEP 8代码风格
- 添加必要的文档字符串
- 包含单元测试
- 更新CHANGELOG.md

## 许可证

本项目使用MIT许可证。详见LICENSE文件。

## 联系方式

如有问题或建议，请提交Issue或联系维护者。

---

**注意**: 本模块是一个正在开发中的项目，API可能会发生变化。使用前请仔细阅读文档并测试兼容性。