# 黑洞模拟系统安装指南

本指南将帮助您完成黑洞模拟系统的安装和配置，包括Python版本和C++版本。

## 📋 系统要求

### 基本要求
- **操作系统**: Windows 10/11, macOS 10.15+, Linux (Ubuntu 18.04+)
- **内存**: 至少4GB RAM (推荐8GB+)
- **硬盘**: 至少2GB可用空间
- **Python版本**: 3.7+ (Python版本) 或 C++17编译器 (C++版本)

### GPU要求 (可选)
- **NVIDIA GPU**: 支持CUDA 10.0+ (用于GPU加速计算)
- **显存**: 至少2GB (推荐4GB+)

## 🐍 Python版本安装

### 1. 安装Python环境

#### 使用Anaconda (推荐)
```bash
# 下载并安装Anaconda
# https://www.anaconda.com/products/distribution

# 创建新的虚拟环境
conda create -n blackhole-env python=3.9
conda activate blackhole-env

# 安装核心依赖
conda install numpy matplotlib scipy
```

#### 使用pip
```bash
# 创建虚拟环境
python -m venv blackhole-env
source blackhole-env/bin/activate  # Linux/macOS
# blackhole-env\Scripts\activate   # Windows

# 安装核心依赖
pip install numpy matplotlib scipy
```

### 2. 下载项目文件

#### 方法1: 直接下载
```bash
# 克隆项目 (如果使用Git)
git clone https://github.com/blackhole-simulation/system.git
cd blackhole-system/code/python
```

#### 方法2: 下载ZIP包
1. 访问项目主页
2. 点击"Code" > "Download ZIP"
3. 解压到本地目录

### 3. 安装Python依赖

```bash
# 进入Python代码目录
cd code/python

# 安装项目依赖
pip install -r requirements.txt

# 如果使用Jupyter Notebook
pip install jupyter notebook ipywidgets
```

### 4. 验证安装

```python
# 创建测试脚本 test_installation.py
import sys
sys.path.append('.')

from blackhole_3d_renderer import BlackHole3DRenderer
from black_hole_physics import BlackHolePhysics

# 测试导入
print("✓ 成功导入核心模块")

# 测试创建实例
renderer = BlackHole3DRenderer()
physics = BlackHolePhysics()
print("✓ 成功创建对象实例")

# 测试物理计算
info = physics.get_black_hole_info('educational')
print(f"✓ 史瓦西半径: {info['schwarzschild_radius_m']:.2e} m")

print("🎉 安装验证完成！")
```

```bash
# 运行测试
python test_installation.py
```

## 🔧 C++版本安装

### 1. 安装编译工具

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install build-essential cmake
sudo apt-get install libeigen3-dev
```

#### CentOS/RHEL
```bash
sudo yum install gcc-c++ cmake eigen3-devel
# 或使用dnf (较新版本)
sudo dnf install gcc-c++ cmake eigen3-devel
```

#### macOS
```bash
# 安装Homebrew (如果没有)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装依赖
brew install cmake eigen
```

#### Windows
```bash
# 安装Visual Studio 2019/2022 (包含C++编译器)
# 下载链接: https://visualstudio.microsoft.com/visual-cpp-build-tools/

# 使用vcpkg安装Eigen
git clone https://github.com/Microsoft/vcpkg.git
cd vcpkg
.\bootstrap-vcpkg.bat
.\vcpkg integrate install
.\vcpkg install eigen3:x64-windows
```

### 2. 编译C++项目

```bash
# 进入C++代码目录
cd ray_tracker

# 创建构建目录
mkdir build && cd build

# 配置CMake
cmake .. -DCMAKE_BUILD_TYPE=Release

# 编译项目
make -j$(nproc)  # Linux/macOS
# 或在Windows中使用
cmake --build . --config Release
```

### 3. 验证C++安装

```bash
# 运行示例程序
./ray_tracker_example  # Linux/macOS
# 或在Windows中
.\Release\ray_tracker_example.exe

# 应该看到光线轨迹统计信息
```

## 🔗 混合Python-C++安装

如果您需要使用Python调用C++加速功能，请按以下步骤安装：

### 1. 安装Python依赖
```bash
cd code/python
pip install -r CPP_REQUIREMENTS.txt
```

### 2. 编译C++扩展
```bash
# 进入C++目录
cd ../cpp/blackhole

# 编译共享库
bash build.sh
```

### 3. 验证集成
```python
# 测试Python-C++集成
python cpp_integration_demo.py

# 应该看到类似输出:
# ✓ C++模块加载成功
# ✓ 光线追踪计算完成
# ✓ 结果验证通过
```

## 📦 可选组件安装

### Jupyter Notebook支持
```bash
# 安装Jupyter扩展
pip install jupyter jupyter-contrib-nbextensions
jupyter nbextension enable --py widgetsnbextension

# 启动notebook
jupyter notebook
```

### OpenGL加速 (可选)
```bash
# Linux
sudo apt-get install freeglut3-dev libglew-dev

# macOS
brew install glew

# Windows
# 已包含在Visual Studio中
```

### 3D可视化增强 (可选)
```bash
pip install plotly kaleido  # 用于交互式3D图表
pip install mayavi          # 高级3D可视化
```

## ⚙️ 环境配置

### 环境变量设置

#### Linux/macOS
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
export BLACKHOLE_HOME="/path/to/blackhole-system"
export PYTHONPATH="$BLACKHOLE_HOME/code/python:$PYTHONPATH"
export LD_LIBRARY_PATH="$BLACKHOLE_HOME/ray_tracker/build:$LD_LIBRARY_PATH"
```

#### Windows
```cmd
# 添加到系统环境变量
set BLACKHOLE_HOME=C:\path\to\blackhole-system
set PYTHONPATH=%BLACKHOLE_HOME%\code\python;%PYTHONPATH%
set PATH=%BLACKHOLE_HOME%\ray_tracker\build;%PATH%
```

### 配置文件

创建配置文件 `~/.blackhole/config.ini`:
```ini
[default]
# 默认黑洞质量 (太阳质量单位)
default_mass = 1.0

# 默认渲染质量 (low, medium, high)
render_quality = medium

# 输出目录
output_dir = ./output

# 数据压缩设置
compression_enabled = true
max_points = 5000

[advanced]
# 数值积分设置
integration_method = RK4
step_size = 1e-3
max_steps = 10000

# 可视化设置
figure_size = (12, 8)
dpi = 150
```

## 🚨 常见安装问题

### Python版本问题

#### 问题: ImportError: No module named 'matplotlib'
```bash
# 解决方案: 重新安装matplotlib
pip uninstall matplotlib
pip install matplotlib

# 或使用conda
conda install matplotlib
```

#### 问题: Python版本冲突
```bash
# 解决方案: 使用虚拟环境
python -m venv blackhole-env
source blackhole-env/bin/activate
pip install -r requirements.txt
```

### C++编译问题

#### 问题: eigen3 not found
```bash
# Ubuntu/Debian
sudo apt-get install libeigen3-dev

# CentOS/RHEL
sudo yum install eigen3-devel

# macOS
brew install eigen

# Windows (使用vcpkg)
vcpkg install eigen3
```

#### 问题: CMake版本过低
```bash
# 检查CMake版本
cmake --version

# 如果版本 < 3.16, 需要升级
# Ubuntu/Debian
sudo apt-get install cmake

# 使用pip安装更新版本
pip install cmake
```

### 性能问题

#### 问题: 计算速度慢
```bash
# 启用多线程编译
make -j$(nproc)

# 优化Python性能
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
```

#### 问题: 内存不足
```bash
# 减少光线数量或步长
# 在Python代码中调整参数:
tracer = LightRayTracer(mass=1.0, num_rays=10)  # 而不是50
```

## 🔍 验证安装

### 完整验证脚本

创建 `verify_installation.py`:

```python
#!/usr/bin/env python3
"""
黑洞模拟系统安装验证脚本
"""

import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt

def test_python_modules():
    """测试Python模块导入"""
    try:
        from blackhole_3d_renderer import BlackHole3DRenderer
        from light_ray_tracer import LightRayTracer
        from black_hole_physics import BlackHolePhysics
        print("✓ Python核心模块导入成功")
        return True
    except ImportError as e:
        print(f"✗ Python模块导入失败: {e}")
        return False

def test_physics_calculations():
    """测试物理计算"""
    try:
        from black_hole_physics import BlackHolePhysics
        physics = BlackHolePhysics()
        
        # 测试史瓦西半径计算
        r_s = physics.calculate_schwarzschild_radius(1.0)  # 1太阳质量
        expected_r_s = 2.95e3  # 约2950米
        
        if abs(r_s - expected_r_s) < 100:
            print("✓ 物理计算验证通过")
            return True
        else:
            print(f"✗ 物理计算异常: 计算值 {r_s}, 期望值 {expected_r_s}")
            return False
    except Exception as e:
        print(f"✗ 物理计算失败: {e}")
        return False

def test_ray_tracing():
    """测试光线追踪"""
    try:
        from light_ray_tracer import LightRayTracer
        tracer = LightRayTracer(mass=1.0)
        
        # 简单光线追踪测试
        rays_data = tracer.trace_multiple_rays(num_rays=5, ray_radius=5.0)
        
        if len(rays_data) > 0:
            print("✓ 光线追踪验证通过")
            return True
        else:
            print("✗ 光线追踪无结果")
            return False
    except Exception as e:
        print(f"✗ 光线追踪失败: {e}")
        return False

def test_visualization():
    """测试可视化功能"""
    try:
        from blackhole_3d_renderer import BlackHole3DRenderer
        import matplotlib.pyplot as plt
        
        renderer = BlackHole3DRenderer()
        
        # 创建简单测试图
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111)
        
        # 绘制史瓦西半径圆
        theta = np.linspace(0, 2*np.pi, 100)
        r_s = 1.0  # 归一化半径
        x = r_s * np.cos(theta)
        y = r_s * np.sin(theta)
        
        ax.plot(x, y, 'k-', linewidth=2, label='事件视界')
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect('equal')
        ax.legend()
        ax.set_title('黑洞事件视界测试')
        
        # 保存测试图像
        plt.savefig('test_visualization.png', dpi=100, bbox_inches='tight')
        plt.close()
        
        print("✓ 可视化验证通过")
        return True
    except Exception as e:
        print(f"✗ 可视化失败: {e}")
        return False

def main():
    """主验证函数"""
    print("=" * 50)
    print("黑洞模拟系统安装验证")
    print("=" * 50)
    
    tests = [
        ("Python模块", test_python_modules),
        ("物理计算", test_physics_calculations),
        ("光线追踪", test_ray_tracing),
        ("可视化", test_visualization)
    ]
    
    passed = 0
    total = len(tests)
    
    for name, test_func in tests:
        print(f"\n测试 {name}...")
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"验证结果: {passed}/{total} 项测试通过")
    
    if passed == total:
        print("🎉 安装验证完全成功！")
        print("您可以开始使用黑洞模拟系统了。")
    else:
        print("⚠️  部分测试失败，请检查安装。")
    
    print("=" * 50)
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
```

运行验证脚本:
```bash
cd code/python
python verify_installation.py
```

## 📚 下一步

安装完成后，请继续阅读：

1. **[快速入门](quick_start.md)** - 10分钟上手教程
2. **[使用教程](tutorials.md)** - 详细使用指南
3. **[物理原理](physics_theory.md)** - 了解理论基础

## 🆘 获取帮助

如果安装过程中遇到问题：

- 📧 邮件: installation@blackhole-simulation.org
- 💬 论坛: [安装讨论区](https://forum.blackhole-simulation.org/install)
- 🐛 问题: [GitHub Issues](https://github.com/blackhole-simulation/issues)

---

*安装指南最后更新: 2025年10月30日*