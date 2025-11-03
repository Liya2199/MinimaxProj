# 黑洞模拟系统用户指南
# Black Hole Simulation System User Guide

## 目录
1. [系统概述](#系统概述)
2. [安装说明](#安装说明)
3. [快速开始](#快速开始)
4. [功能特性](#功能特性)
5. [使用教程](#使用教程)
6. [高级配置](#高级配置)
7. [故障排除](#故障排除)
8. [许可证信息](#许可证信息)

## 系统概述

黑洞模拟系统是一个专业的科学计算工具，专门用于模拟黑洞周围光线的传播轨迹。系统基于广义相对论理论，采用高精度数值积分方法，能够精确计算光线在强引力场中的行为。

### 主要特性
- ✅ 支持静止黑洞（Schwarzschild）和旋转黑洞（Kerr）
- ✅ 多种数值积分算法
- ✅ 实时光线轨迹可视化
- ✅ 批量处理和自动化
- ✅ 多种输出格式
- ✅ 完整的日志和错误报告
- ✅ 图形界面和命令行双模式

## 安装说明

### 系统要求
- Python 3.7 或更高版本
- 操作系统: Windows, macOS, Linux

### 依赖包
- numpy >= 1.19.0
- matplotlib >= 3.3.0
- scipy >= 1.6.0 (可选)
- tkinter (Python标准库)

### 安装步骤

1. **下载系统文件**
   确保以下文件在同一目录下：
   - `blackhole_system_launcher.py` (主启动器)
   - `config_manager.py` (配置管理器)
   - `logger.py` (日志系统)
   - `ui_components.py` (用户界面)
   - `license.py` (许可证信息)

2. **安装依赖包**
   ```bash
   pip install numpy matplotlib scipy
   ```

3. **验证安装**
   ```bash
   python blackhole_system_launcher.py --check-env
   ```

## 快速开始

### 方法一：图形界面（推荐）
```bash
python blackhole_system_launcher.py --mode gui
```

### 方法二：命令行模式
```bash
python blackhole_system_launcher.py --mode cli --mass 1.0 --spin 0.5 --photons 1000
```

### 方法三：演示模式
```bash
python blackhole_system_launcher.py --demo
```

### 方法四：快速启动
```bash
python quick_start.py
```

## 功能特性

### 物理参数
- **黑洞质量**: 以太阳质量为单位，范围 0.1-1000
- **自旋参数**: 范围 0-0.999，0表示静止黑洞
- **观测距离**: 影响光线的初始位置

### 模拟参数
- **光线数量**: 影响计算精度和时间
- **最大步数**: 数值积分的最大迭代次数
- **积分步长**: 数值精度控制
- **计算精度**: 结果的数值精度

### 输出格式
- **JSON**: 结构化数据，便于程序处理
- **PNG/PDF/SVG**: 可视化图像
- **CSV**: 表格数据，便于Excel等软件处理

## 使用教程

### 图形界面使用

1. **启动界面**
   运行 `python blackhole_system_launcher.py --mode gui`

2. **设置参数**
   - 在"模拟参数"标签页中设置物理参数
   - 调整光线数量和计算精度
   - 选择输出格式

3. **开始模拟**
   - 点击"开始模拟"按钮
   - 查看进度条和状态信息
   - 在"可视化结果"标签页查看轨迹

4. **保存结果**
   - 在"可视化结果"标签页点击"保存图像"
   - 使用"文件"菜单导出结果数据

### 命令行使用

#### 基本命令
```bash
# 静止黑洞，1倍太阳质量，1000条光线
python blackhole_system_launcher.py --mode cli --mass 1.0 --photons 1000

# 旋转黑洞，自旋参数0.5
python blackhole_system_launcher.py --mode cli --mass 1.0 --spin 0.5

# 指定输出文件和格式
python blackhole_system_launcher.py --mode cli --mass 2.0 --output results.json --format json
```

#### 高级参数
```bash
# 高精度计算
python blackhole_system_launcher.py --mode cli --accuracy 1e-8 --max-steps 20000

# 多线程处理
python blackhole_system_launcher.py --mode cli --threads 8 --photons 5000

# 静默模式运行
python blackhole_system_launcher.py --mode cli --quiet --mass 10.0
```

### 批量处理

1. **创建配置文件**
   ```json
   {
     "tasks": [
       {
         "name": "静止黑洞测试",
         "config": {
           "physics": {"mass": 1.0, "spin": 0.0},
           "simulation": {"photons": 1000}
         },
         "output": "static_blackhole.json"
       },
       {
         "name": "旋转黑洞测试",
         "config": {
           "physics": {"mass": 1.0, "spin": 0.9},
           "simulation": {"photons": 1000}
         },
         "output": "rotating_blackhole.json"
       }
     ]
   }
   ```

2. **执行批量处理**
   ```bash
   python blackhole_system_launcher.py --mode batch --config batch_config.json
   ```

## 高级配置

### 配置文件格式

系统使用JSON格式的配置文件，包含以下主要部分：

```json
{
  "physics": {
    "mass": 1.0,
    "spin": 0.0,
    "distance": 1.0,
    "inclination": 0.0
  },
  "simulation": {
    "photons": 1000,
    "max_steps": 10000,
    "step_size": 0.01,
    "accuracy": 1e-6,
    "time_limit": 300.0
  },
  "output": {
    "format": "json",
    "save_trajectories": true,
    "save_visualization": true,
    "dpi": 300
  },
  "logging": {
    "level": "INFO",
    "file": "logs/system.log",
    "console_output": true
  }
}
```

### 自定义配置

1. **创建配置文件**
   ```bash
   python -c "from config_manager import ConfigManager; ConfigManager().save_config('my_config.json')"
   ```

2. **编辑配置**
   使用文本编辑器或JSON编辑器修改 `my_config.json`

3. **使用配置**
   ```bash
   python blackhole_system_launcher.py --mode gui --config my_config.json
   ```

### 性能优化

1. **调整光线数量**
   - 更多光线 = 更精确结果，但计算时间更长
   - 建议: 1000-5000条光线用于演示，10000+用于研究

2. **选择步长**
   - 较小步长 = 更高精度，但计算时间更长
   - 建议: 0.001-0.01之间

3. **内存管理**
   ```bash
   python blackhole_system_launcher.py --mode cli --memory-limit 4096
   ```

4. **并行处理**
   ```bash
   python blackhole_system_launcher.py --mode cli --threads 8
   ```

## 故障排除

### 常见问题

1. **导入错误**
   ```
   错误: No module named 'numpy'
   解决: pip install numpy matplotlib
   ```

2. **GUI启动失败**
   ```
   错误: No module named 'tkinter'
   解决: 安装Python的tkinter支持
   ```

3. **内存不足**
   ```
   错误: MemoryError
   解决: 减少光线数量或增加内存限制
   ```

4. **计算时间过长**
   ```
   问题: 计算时间超过预期
   解决: 增加步长、减少最大步数或光线数量
   ```

### 系统诊断

1. **运行系统检查**
   ```bash
   python blackhole_system_launcher.py --check-env
   ```

2. **检查日志文件**
   查看 `logs/system.log` 获取详细错误信息

3. **性能基准测试**
   ```bash
   python blackhole_system_launcher.py --benchmark
   ```

### 许可证检查

1. **查看许可证信息**
   ```bash
   python blackhole_system_launcher.py --license
   ```

2. **检查许可证合规性**
   ```bash
   python license.py
   ```

## 许可证信息

### MIT License
本项目采用MIT许可证，允许自由使用、修改和分发。

### 第三方库
- NumPy: BSD-3-Clause
- Matplotlib: PSF-like
- SciPy: BSD-3-Clause
- Python: PSF License

### 版权
Copyright (c) 2025 MiniMax AI

### 免责声明
本软件按"现状"提供，不提供任何明示或暗示的担保。使用本软件造成的任何损失，开发者概不负责。

## 支持与联系

- 文档: https://blackhole-simulator.readthedocs.io/
- 问题反馈: 请查看日志文件中的错误报告
- 功能建议: 欢迎社区贡献

---

感谢使用黑洞模拟系统！如有任何问题，请参考本指南或查看系统日志。