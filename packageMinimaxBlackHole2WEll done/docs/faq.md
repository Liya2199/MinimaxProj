# 常见问题与故障排除

本指南收集了使用黑洞模拟系统时的常见问题和解决方案。

## 📋 目录

- [安装问题](#安装问题)
- [运行问题](#运行问题)
- [性能问题](#性能问题)
- [可视化问题](#可视化问题)
- [计算精度问题](#计算精度问题)
- [数据导出问题](#数据导出问题)
- [交互式界面问题](#交互式界面问题)
- [物理结果问题](#物理结果问题)

## 安装问题

### Python环境问题

#### Q1: ImportError: No module named 'matplotlib'

**症状**:
```python
ImportError: No module named 'matplotlib'
```

**原因**: matplotlib未安装或安装不完整

**解决方案**:
```bash
# 方法1: 使用pip安装
pip install matplotlib

# 方法2: 使用conda安装 (推荐)
conda install matplotlib

# 方法3: 重新安装
pip uninstall matplotlib
pip install matplotlib

# 方法4: 在Jupyter中使用
!pip install matplotlib
```

**预防**: 在虚拟环境中安装所有依赖

---

#### Q2: Python版本兼容性问题

**症状**:
```
SyntaxError: invalid syntax
```
或
```
ModuleNotFoundError: No module named 'dataclasses'
```

**原因**: Python版本过低 (需要3.7+)

**解决方案**:
```bash
# 检查Python版本
python --version

# 如果版本过低，升级Python
# 方法1: 使用pyenv (推荐)
curl https://pyenv.run | bash
pyenv install 3.9.16
pyenv global 3.9.16

# 方法2: 使用conda
conda create -n python39 python=3.9
conda activate python39

# 方法3: 使用系统包管理器 (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install python3.9 python3.9-venv python3.9-pip
```

---

#### Q3: 依赖包冲突

**症状**:
```
ERROR: pip's dependency resolver does not currently work with packages that...
```
或运行时出现意外的函数行为

**原因**: 包版本不兼容

**解决方案**:
```bash
# 方法1: 使用requirements.txt
pip install -r requirements.txt

# 方法2: 创建干净的虚拟环境
python -m venv blackhole-clean
source blackhole-clean/bin/activate  # Linux/macOS
blackhole-clean\Scripts\activate.bat  # Windows
pip install numpy matplotlib scipy

# 方法3: 逐个安装兼容版本
pip install numpy==1.21.0
pip install matplotlib==3.4.3
pip install scipy==1.7.3

# 方法4: 使用conda环境 (推荐)
conda create -n blackhole python=3.9 numpy matplotlib scipy
conda activate blackhole
```

### C++编译问题

#### Q4: CMake找不到Eigen3

**症状**:
```
CMake Error: Could not find Eigen3
```

**解决方案**:
```bash
# Ubuntu/Debian
sudo apt-get install libeigen3-dev

# CentOS/RHEL
sudo yum install eigen3-devel

# macOS
brew install eigen

# Windows (使用vcpkg)
git clone https://github.com/Microsoft/vcpkg.git
cd vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
.\vcpkg install eigen3:x64-windows

# 或手动指定路径
cmake .. -DEIGEN3_INCLUDE_DIR=/usr/include/eigen3
```

---

#### Q5: C++编译器版本过低

**症状**:
```
error: C++17 is required
```

**解决方案**:
```bash
# 检查编译器版本
g++ --version
clang++ --version

# Ubuntu/Debian升级gcc
sudo apt-get install gcc-10 g++-10
sudo update-alternatives --install /usr/bin/gcc gcc /usr/bin/gcc-10 100
sudo update-alternatives --install /usr/bin/g++ g++ /usr/bin/g++-10 100

# macOS升级Xcode命令行工具
xcode-select --install

# Windows安装Visual Studio 2019/2022
# 下载链接: https://visualstudio.microsoft.com/visual-cpp-build-tools/
```

---

## 运行问题

#### Q6: 模块导入失败

**症状**:
```
ModuleNotFoundError: No module named 'blackhole_3d_renderer'
```

**原因**: 模块路径不正确

**解决方案**:
```python
# 方法1: 添加路径到sys.path
import sys
sys.path.append('/path/to/blackhole-system/code/python')

# 方法2: 设置PYTHONPATH环境变量
import os
os.environ['PYTHONPATH'] = '/path/to/blackhole-system/code/python'

# 方法3: 安装为包
cd /path/to/blackhole-system/code/python
pip install -e .

# 方法4: 在正确的目录下运行
cd /path/to/blackhole-system/code/python
python your_script.py
```

---

#### Q7: 内存不足错误

**症状**:
```
MemoryError: Unable to allocate array
```
或
```
Killed process
```

**解决方案**:
```python
# 方法1: 减少光线数量
tracer = LightRayTracer(mass=1.0)
rays_data = tracer.trace_multiple_rays(num_rays=5)  # 而不是50

# 方法2: 降低时间步长精度
renderer = BlackHole3DRenderer()
renderer.set_integration_tolerance(1e-4)  # 而不是1e-6

# 方法3: 启用数据压缩
renderer.set_data_compression(True, max_points=1000)

# 方法4: 分批处理大量光线
def batch_process_rays(total_rays, batch_size=10):
    all_rays = []
    for i in range(0, total_rays, batch_size):
        batch_rays = tracer.trace_multiple_rays(
            num_rays=batch_size,
            start_angle=i * 2 * np.pi / total_rays
        )
        all_rays.extend(batch_rays)
    return all_rays
```

---

## 性能问题

#### Q8: 计算速度慢

**症状**: 光线追踪计算需要很长时间

**解决方案**:
```python
# 方法1: 减少光线数量
rays_data = tracer.trace_multiple_rays(num_rays=10)  # 快速预览

# 方法2: 使用更快的积分方法
tracer = LightRayTracer(mass=1.0, integration_method='Euler')

# 方法3: 增大时间步长
tracer.set_step_size(1e-2)  # 而不是1e-4

# 方法4: 降低渲染质量
renderer = BlackHole3DRenderer()
renderer.set_render_quality('low')

# 方法5: 使用多进程 (Python 3.8+)
import concurrent.futures

def parallel_ray_tracing(num_rays):
    with concurrent.futures.ProcessPoolExecutor() as executor:
        futures = []
        for i in range(num_rays):
            future = executor.submit(single_ray_computation, i)
            futures.append(future)
        results = [future.result() for future in futures]
    return results

# 方法6: 使用C++扩展
from cpp_integration import CppRayTracer
cpp_tracer = CppRayTracer(mass=1.0)  # 更快
```

---

#### Q9: 可视化渲染慢

**症状**: 3D图形渲染卡顿

**解决方案**:
```python
# 方法1: 减少3D细节
renderer.set_render_quality('low')
renderer.set_num_rays(10)

# 方法2: 使用更快的后端
import matplotlib
matplotlib.use('Agg')  # 非交互式后端，最快
# 或 matplotlib.use('TkAgg')  # 交互式

# 方法3: 关闭实时更新
renderer.disable_real_time_updates()

# 方法4: 使用静态图像而不是动画
renderer.render_static_image()

# 方法5: 降低图像分辨率
renderer.save_image('output.png', dpi=100)  # 而不是300
```

---

## 可视化问题

#### Q10: 图形窗口不显示

**症状**: 代码运行但看不到图形窗口

**解决方案**:
```python
# 方法1: 设置正确的matplotlib后端
import matplotlib
matplotlib.use('TkAgg')  # Linux
# matplotlib.use('Qt5Agg')  # 如果安装了Qt5
# matplotlib.use('macosx')  # macOS

# 方法2: 在脚本末尾添加
import matplotlib.pyplot as plt
plt.show()  # 显示所有图形

# 方法3: 在Jupyter中启用widget
%matplotlib widget

# 方法4: 检查显示设置 (Linux)
echo $DISPLAY
# 如果为空，设置显示
export DISPLAY=:0

# 方法5: 使用Agg后端保存图像
import matplotlib
matplotlib.use('Agg')
# 然后保存图像而不显示
renderer.save_image('blackhole.png')
```

---

#### Q11: 图像显示异常

**症状**: 图形显示错乱或只有空白

**解决方案**:
```python
# 方法1: 清除图形缓存
import matplotlib.pyplot as plt
plt.clf()
plt.cla()
plt.close('all')

# 方法2: 重新初始化渲染器
renderer = BlackHole3DRenderer(mass=1.0)

# 方法3: 检查图形尺寸
renderer.set_figure_size(10, 8)
renderer.set_dpi(100)

# 方法4: 使用内联显示 (Jupyter)
%matplotlib inline

# 方法5: 检查数据有效性
print(f"黑洞质量: {renderer.mass}")
print(f"光线数据: {len(rays_data)} 条")
```

---

## 计算精度问题

#### Q12: 计算结果不准确

**症状**: 物理参数计算结果与期望不符

**解决方案**:
```python
# 方法1: 检查单位系统
# 确保所有输入都使用正确的单位
# 质量: 太阳质量单位
# 距离: 米
# 时间: 秒

# 方法2: 提高数值精度
tracer = LightRayTracer(mass=1.0)
tracer.set_integration_tolerance(1e-8)  # 提高精度
tracer.set_step_size(1e-5)             # 减小步长

# 方法3: 验证物理计算
from black_hole_physics import BlackHolePhysics
physics = BlackHolePhysics()

# 手动验证关键公式
mass = 1.0  # 太阳质量
r_s = physics.calculate_schwarzschild_radius(mass)
expected_r_s = 2.95e3  # 1太阳质量的史瓦西半径 (米)

print(f"计算值: {r_s:.2e} m")
print(f"期望值: {expected_r_s:.2e} m")
print(f"误差: {abs(r_s - expected_r_s)/expected_r_s*100:.2f}%")

# 方法4: 对比已知结果
# 使用已知黑洞参数进行验证
sgr_a_info = physics.get_black_hole_info('sagittarius_a')
print(f"人马座A*史瓦西半径: {sgr_a_info['schwarzschild_radius_m']:.2e} m")
```

---

#### Q13: 数值不稳定

**症状**: 计算结果波动很大或出现NaN

**解决方案**:
```python
# 方法1: 检查初始条件
# 确保光线不从黑洞内部开始
if np.linalg.norm(initial_position) < schwarzschild_radius:
    raise ValueError("初始位置不能在事件视界内")

# 方法2: 限制步长
tracer.set_min_step_size(1e-10)
tracer.set_max_step_size(1e-2)

# 方法3: 增加阻尼
tracer.set_damping_factor(0.99)

# 方法4: 使用更稳定的积分器
tracer = LightRayTracer(mass=1.0, integration_method='Leapfrog')

# 方法5: 检查数据的有效性
import numpy as np
if np.any(np.isnan(rays_data)) or np.any(np.isinf(rays_data)):
    print("检测到NaN或无穷值!")
    # 过滤无效数据
    valid_rays = [ray for ray in rays_data 
                  if not (np.any(np.isnan(ray['positions'])) or 
                          np.any(np.isinf(ray['positions'])))]

# 方法6: 使用双精度
import numpy as np
np.seterr(all='raise')  # 将警告转换为错误
```

---

## 数据导出问题

#### Q14: 文件保存失败

**症状**: 图像或数据文件无法保存

**解决方案**:
```python
# 方法1: 检查文件路径和权限
import os
output_dir = "./output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"创建输出目录: {output_dir}")

# 检查写入权限
if os.access(output_dir, os.W_OK):
    print("目录可写")
else:
    print("目录不可写，请检查权限")

# 方法2: 使用绝对路径
output_file = os.path.abspath("./blackhole.png")

# 方法3: 指定完整路径
renderer.save_image("/tmp/blackhole.png")

# 方法4: 尝试不同格式
renderer.save_image('blackhole.png')   # PNG
renderer.save_image('blackhole.svg')   # SVG
renderer.save_image('blackhole.pdf')   # PDF

# 方法5: 检查磁盘空间
import shutil
total, used, free = shutil.disk_usage("/")
print(f"磁盘空间: 总计 {total//(1024**3)} GB, "
      f"已用 {used//(1024**3)} GB, "
      f"剩余 {free//(1024**3)} GB")

# 方法6: 关闭文件句柄
import gc
gc.collect()  # 强制垃圾回收
```

---

#### Q15: 导出数据格式错误

**症状**: 导出的数据文件格式不正确或无法打开

**解决方案**:
```python
# 方法1: 验证JSON格式
import json
try:
    with open('output.json', 'r') as f:
        data = json.load(f)
    print("JSON格式正确")
except json.JSONDecodeError as e:
    print(f"JSON格式错误: {e}")

# 方法2: 手动指定格式
export_manager = ExportManager()
export_manager.export_rays_json('data.json', rays_data)      # JSON
export_manager.export_rays_csv('data.csv', rays_data)        # CSV
export_manager.export_rays_hdf5('data.h5', rays_data)        # HDF5

# 方法3: 检查数据类型
print(f"光线数据类型: {type(rays_data)}")
if isinstance(rays_data, list):
    print(f"列表长度: {len(rays_data)}")
    if len(rays_data) > 0:
        print(f"第一个元素类型: {type(rays_data[0])}")

# 方法4: 转换数据格式
def convert_to_serializable(obj):
    """转换为可序列化格式"""
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, dict):
        return {key: convert_to_serializable(value) 
                for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_to_serializable(item) for item in obj]
    else:
        return obj

serializable_data = convert_to_serializable(rays_data)
with open('output.json', 'w') as f:
    json.dump(serializable_data, f, indent=2)
```

---

## 交互式界面问题

#### Q16: 交互式界面无响应

**症状**: 交互式窗口打开但控件无反应

**解决方案**:
```python
# 方法1: 检查事件循环
import matplotlib.pyplot as plt

renderer = BlackHole3DRenderer()
renderer.render_black_hole()

# 确保事件循环运行
plt.ion()  # 开启交互模式
plt.show() # 显示图形

# 在脚本中使用
# import time
# time.sleep(10)  # 给用户时间交互

# 方法2: 使用正确的后端
import matplotlib
matplotlib.use('TkAgg')  # 通常最稳定

# 方法3: 在Jupyter中使用widgets
from IPython.display import display
import ipywidgets as widgets

# 创建交互式控件
mass_slider = widgets.FloatSlider(
    value=1.0,
    min=0.1,
    max=100.0,
    step=0.1,
    description='质量:'
)

def update_plot(mass):
    renderer = BlackHole3DRenderer(mass=mass)
    renderer.render_black_hole()
    plt.show()

widgets.interact(update_plot, mass=mass_slider)

# 方法4: 使用独立的交互式脚本
# 保存为 interactive_mode.py 并运行
# python interactive_mode.py
```

---

#### Q17: 快捷键不工作

**症状**: 键盘快捷键无效果

**解决方案**:
```python
# 方法1: 确保图形窗口获得焦点
# 点击图形窗口使其获得焦点

# 方法2: 检查快捷键绑定
renderer = BlackHole3DRenderer()
renderer.render_black_hole()

# 手动绑定快捷键
def on_key(event):
    print(f"按键: {event.key}")
    if event.key == ' ':
        print("空格键被按下")
    elif event.key == 'r':
        print("重置参数")
    elif event.key == 's':
        renderer.save_image('screenshot.png')

cid = renderer.fig.canvas.mpl_connect('key_press_event', on_key)

# 方法3: 检查字符编码
print("当前键盘布局:", matplotlib.rcParams['font.family'])

# 方法4: 使用鼠标替代
renderer.fig.canvas.mpl_connect('button_press_event', on_click)

# 方法5: 在控制台显示调试信息
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 物理结果问题

#### Q18: 史瓦西半径计算错误

**症状**: 计算的史瓦西半径与标准值不符

**解决方案**:
```python
from black_hole_physics import BlackHolePhysics

physics = BlackHolePhysics()

# 标准值验证
mass = 1.0  # 太阳质量
calculated_r_s = physics.calculate_schwarzschild_radius(mass)
expected_r_s = 2.95e3  # 1太阳质量的史瓦西半径 (米)

print(f"计算值: {calculated_r_s:.6e} m")
print(f"标准值: {expected_r_s:.6e} m")
print(f"相对误差: {abs(calculated_r_s - expected_r_s)/expected_r_s*100:.2f}%")

# 手动计算验证
import numpy as np
G = 6.67430e-11  # m³/kg/s²
c = 2.99792458e8  # m/s
M_sun = 1.98847e30  # kg

manual_r_s = 2 * G * M_sun / c**2
print(f"手动计算: {manual_r_s:.6e} m")

# 检查单位一致性
assert abs(calculated_r_s - manual_r_s) / manual_r_s < 1e-10, "计算错误!"
```

---

#### Q19: 光线追踪结果异常

**症状**: 光线轨迹不合理或物理上不可能

**解决方案**:
```python
# 方法1: 检查初始条件
def validate_initial_conditions(position, direction):
    """验证初始条件"""
    pos_norm = np.linalg.norm(position)
    dir_norm = np.linalg.norm(direction)
    
    # 位置必须在黑洞外部
    if pos_norm <= schwarzschild_radius:
        raise ValueError(f"初始位置 {pos_norm} 在事件视界内")
    
    # 方向必须是单位向量
    if abs(dir_norm - 1.0) > 1e-6:
        raise ValueError(f"方向向量不是单位向量: {dir_norm}")
    
    # 方向不能指向黑洞
    dot_product = np.dot(position, direction)
    if dot_product < 0:
        print("警告: 初始方向指向黑洞内部")
    
    print("初始条件验证通过")

# 方法2: 检查数值稳定性
def check_trajectory_stability(ray_data):
    """检查轨迹稳定性"""
    positions = np.array([p['position'] for p in ray_data])
    
    # 检查坐标跳跃
    diffs = np.diff(positions, axis=0)
    max_step = np.max(np.linalg.norm(diffs, axis=1))
    
    if max_step > 1.0:  # 根据具体情况调整
        print(f"警告: 检测到大跳跃 {max_step}")
    
    # 检查是否进入事件视界
    radii = np.linalg.norm(positions, axis=1)
    if np.any(radii < schwarzschild_radius * 1.1):
        print("警告: 光线可能进入事件视界")
    
    return max_step

# 方法3: 比较不同积分器结果
methods = ['Euler', 'RK4', 'Leapfrog']
for method in methods:
    tracer = LightRayTracer(mass=1.0, integration_method=method)
    ray_data = tracer.trace_ray(position, direction)
    print(f"{method} 方法: {len(ray_data['positions'])} 个点")
```

---

#### Q20: 物理参数不物理

**症状**: 计算出的物理参数超出合理范围

**解决方案**:
```python
# 方法1: 单位验证
def validate_units(quantity, expected_unit, value):
    """验证物理量的单位"""
    if expected_unit == "mass":
        if not (0.1 < value < 1e12):  # 0.1到1e12太阳质量
            print(f"警告: 质量 {value} M☉ 超出典型范围")
    elif expected_unit == "temperature":
        if not (1e-20 < value < 1e10):  # 霍金温度范围
            print(f"警告: 温度 {value} K 异常")

# 方法2: 物理关系验证
def validate_physical_relations(mass, r_s, r_ph, r_isco):
    """验证物理关系"""
    # 关系: r_s < r_ph < r_isco
    if not (r_s < r_ph < r_isco):
        raise ValueError(f"半径关系错误: r_s={r_s}, r_ph={r_ph}, r_isco={r_isco}")
    
    # 比例关系检查
    if not (1.4 < r_ph/r_s < 1.6):
        print(f"警告: r_ph/r_s = {r_ph/r_s} 不接近1.5")
    
    if not (2.8 < r_isco/r_s < 3.2):
        print(f"警告: r_isco/r_s = {r_isco/r_s} 不接近3.0")

# 方法3: 能量守恒检查
def check_energy_conservation(trajectory):
    """检查能量守恒"""
    energies = []
    for point in trajectory:
        r = np.linalg.norm(point['position'])
        v = point['velocity']
        energy = np.sqrt(1 - 2*M/r) * np.sqrt(1 + np.dot(v, v))
        energies.append(energy)
    
    energy_variation = max(energies) - min(energies)
    if energy_variation > 1e-3:
        print(f"警告: 能量不守恒，变化 {energy_variation}")
```

---

## 通用调试技巧

### 启用详细日志

```python
import logging

# 设置日志级别
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger('blackhole_sim')

# 在代码中添加日志
logger.info("开始计算史瓦西半径")
logger.debug(f"输入质量: {mass} M☉")
logger.warning("检测到可能的数值不稳定")
logger.error("计算失败")
```

### 使用断点调试

```python
# 方法1: 使用pdb
import pdb; pdb.set_trace()

# 方法2: 使用PyCharm调试器
# 在IDE中设置断点

# 方法3: 使用print调试
def debug_trace(name, value):
    print(f"[DEBUG] {name}: {value}")
    return value

# 在关键位置添加
mass = debug_trace("mass", mass)
r_s = debug_trace("schwarzschild_radius", r_s)
```

### 性能分析

```python
import cProfile
import pstats

def profile_code():
    """分析代码性能"""
    cProfile.run('main_simulation()', 'profile_output')
    
    # 显示统计信息
    stats = pstats.Stats('profile_output')
    stats.sort_stats('cumulative').print_stats(10)

# 内存使用分析
import tracemalloc

def memory_profile():
    tracemalloc.start()
    
    # 运行代码
    main_simulation()
    
    # 显示内存使用
    current, peak = tracemalloc.get_traced_memory()
    print(f"当前内存: {current / 1024 / 1024:.1f} MB")
    print(f"峰值内存: {peak / 1024 / 1024:.1f} MB")
    
    tracemalloc.stop()
```

---

## 获取更多帮助

如果上述解决方案都无法解决您的问题，请通过以下方式获取帮助：

- 📧 **邮件支持**: support@blackhole-simulation.org
- 💬 **在线论坛**: [https://forum.blackhole-simulation.org](https://forum.blackhole-simulation.org)
- 🐛 **GitHub Issues**: [https://github.com/blackhole-simulation/issues](https://github.com/blackhole-simulation/issues)
- 📚 **完整文档**: [https://docs.blackhole-simulation.org](https://docs.blackhole-simulation.org)

### 报告问题时请提供

1. **错误信息**: 完整的错误消息和堆栈跟踪
2. **系统信息**: 操作系统、Python版本、依赖版本
3. **代码示例**: 能够复现问题的最小代码
4. **期望行为**: 您期望的正确行为描述
5. **调试信息**: 相关的日志输出

---

*FAQ和故障排除指南最后更新: 2025年10月30日*