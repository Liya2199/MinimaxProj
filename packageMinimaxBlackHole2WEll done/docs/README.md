# 黑洞模拟系统用户文档

欢迎使用黑洞模拟系统！这是一个基于广义相对论的完整黑洞可视化与光线追踪系统，提供Python和C++两种实现。

## 📚 文档目录

### 🚀 快速开始
- **[安装指南](installation.md)** - 系统安装和环境配置
- **[快速入门](quick_start.md)** - 10分钟上手教程

### 📖 使用手册
- **[Python API参考](api_python.md)** - Python模块详细说明
- **[C++ API参考](api_cpp.md)** - C++ API详细说明
- **[使用教程](tutorials.md)** - 详细使用教程和示例

### 🔬 理论基础
- **[物理原理](physics_theory.md)** - 广义相对论和黑洞物理
- **[史瓦西黑洞理论](schwarzschild_theory.md)** - 详细的数学推导
- **[数值方法](numerical_methods.md)** - 计算方法和算法
- **[物理常数](physical_constants.md)** - 常数和单位

### 🔧 开发指南
- **[高级用法](advanced_usage.md)** - 高级功能和自定义
- **[扩展开发](extension_development.md)** - 如何扩展系统
- **[混合使用](python_cpp_integration.md)** - Python-C++混合编程

### ❓ 帮助支持
- **[常见问题](faq.md)** - FAQ和故障排除
- **[性能优化](performance.md)** - 性能调优指南
- **[错误处理](error_handling.md)** - 错误诊断和解决

## ✨ 系统特性

### 核心功能
- 🌀 **3D黑洞可视化** - 实时3D渲染事件视界、吸积盘
- 🔍 **光线轨迹追踪** - 精确计算引力透镜效应
- 📊 **物理参数计算** - 完整的黑洞物理参数库
- 🎮 **交互式控制** - 滑块、按钮、键盘快捷键
- 📽️ **立体视觉效果** - 左右眼视角立体图像
- 📤 **多格式导出** - PNG、SVG、JSON、HTML等

### 支持的黑洞类型
- **人马座A\*** (银河系中心, 4.3×10⁶ M☉)
- **M87\*** (室女座星系团中心, 6.5×10⁹ M☉)
- **天鹅座X-1** (恒星质量, 21.2 M☉)
- **中等质量黑洞** (1×10⁴ M☉)
- **超大质量黑洞** (1×10⁹ M☉)
- **教学演示黑洞** (标准1 M☉)

### 技术实现
- **Python版本**: 基于matplotlib的科学计算可视化
- **C++版本**: 高性能光线追踪引擎
- **混合模式**: Python调用C++加速计算

## 🎯 适用场景

### 教育用途
- 广义相对论教学演示
- 天体物理学可视化
- 科学计算课程

### 研究应用
- 引力透镜效应研究
- 黑洞阴影模拟
- 时空几何可视化

### 技术开发
- 算法验证
- 数值方法测试
- 可视化工具开发

## 📋 系统要求

### Python版本
- Python 3.7 或更高版本
- numpy ≥ 1.19
- matplotlib ≥ 3.3
- scipy ≥ 1.7

### C++版本
- C++17 或更高版本
- Eigen3 线性代数库
- CMake 3.16 或更高版本

## 🔗 相关链接

- [项目主页](../code/python/README.md)
- [C++光线追踪引擎](../ray_tracker/README.md)
- [理论背景](schwarzschild_theory.md)
- [代码仓库](https://github.com/blackhole-simulation)

## 💡 快速开始

### Python用户
```python
from blackhole_3d_renderer import BlackHole3DRenderer

# 创建渲染器
renderer = BlackHole3DRenderer()
renderer.render_black_hole()
renderer.run_interactive()
```

### C++用户
```cpp
#include "RayTracker.h"
using namespace RayTracker;

BlackHole black_hole(8.54e36); // 质量8.54×10^36 kg
RayTracker tracker(black_hole);
auto trajectory = tracker.trace_ray(position, direction);
```

## 📞 获取帮助

- 📧 邮箱支持: support@blackhole-simulation.org
- 💬 社区论坛: [讨论区](https://forum.blackhole-simulation.org)
- 🐛 问题报告: [GitHub Issues](https://github.com/blackhole-simulation/issues)
- 📖 在线文档: [完整文档](https://docs.blackhole-simulation.org)

## 📄 许可证

本项目采用MIT许可证，允许教育和商业用途。

## 🙏 致谢

感谢以下开源项目：
- matplotlib: 强大的可视化库
- numpy: 数值计算基础
- scipy: 科学计算工具
- Eigen3: C++线性代数库
- 爱因斯坦广义相对论理论

---

**注意**: 本系统仅用于教育和科研目的，所有物理计算基于广义相对论的经典理论。

*最后更新: 2025年10月30日*