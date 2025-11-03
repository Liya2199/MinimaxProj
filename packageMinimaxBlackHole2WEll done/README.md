# 黑洞光线追踪系统 (Black Hole Ray Tracing System)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

一个专门用于模拟黑洞周围光线传播的科学研究工具，基于广义相对论理论和数值积分方法。

## 目录

- [功能特性](#功能特性)
- [安装说明](#安装说明)
- [快速开始](#快速开始)
- [使用指南](#使用指南)
- [命令行参数](#命令行参数)
- [配置文件](#配置文件)
- [API文档](#api文档)
- [许可证](#许可证)
- [贡献指南](#贡献指南)

## 功能特性

### 🔬 科学计算
- **广义相对论模拟**: 基于爱因斯坦场方程的光线追踪
- **黑洞类型**: 支持静态黑洞(Schwarzschild)和旋转黑洞(Kerr)
- **数值积分**: 多种高精度积分算法(Runge-Kutta、Adams等)
- **物理精度**: 可配置的计算精度和收敛性控制

### 📊 可视化
- **实时图形**: matplotlib集成的实时可视化
- **3D轨迹**: 三维空间中的光线轨迹显示
- **参数扫描**: 批量参数研究和结果对比
- **多种格式**: PNG、PDF、SVG等输出格式

### 🖥️ 用户界面
- **图形界面**: 简洁直观的Tkinter GUI
- **命令行界面**: 适合批处理和脚本化操作
- **配置管理**: JSON格式的配置文件系统
- **参数验证**: 实时的参数有效性检查

### 📝 日志系统
- **结构化日志**: 分类记录不同级别的信息
- **性能监控**: 实时性能指标和内存使用追踪
- **错误报告**: 自动化的错误收集和报告机制
- **日志轮转**: 自动的日志文件大小控制

## 安装说明

### 系统要求

- Python 3.7 或更高版本
- 支持的系统: Windows 10+, Linux, macOS
- 内存: 最少 2GB RAM (推荐 4GB+)
- 存储: 至少 100MB 可用空间

### 自动安装

1. **克隆或下载项目文件**
2. **运行安装脚本**:
   ```bash
   python install.py
   ```

### 手动安装

1. **安装Python依赖**:
   ```bash
   pip install -r requirements.txt
   ```

2. **创建目录结构**:
   ```bash
   mkdir -p logs output cache config
   ```

3. **生成许可证文件**:
   ```bash
   python -c "from license import *; generate_license_file()"
   ```

## 快速开始

### 图形界面模式

```bash
python start.py
# 或
python main_launcher.py --mode gui
```

### 命令行模式

```bash
# 基本模拟
python main_launcher.py --mode cli --mass 1.0 --photons 1000

# 指定输出文件
python main_launcher.py --mode cli --mass 2.0 --output results.json

# 详细输出
python main_launcher.py --mode cli --verbose
```

### 批量处理模式

```bash
# 批量处理配置文件
python main_launcher.py --mode batch --config batch_config.json
```

## 使用指南

### 物理参数设置

| 参数 | 说明 | 范围 | 默认值 |
|------|------|------|--------|
| mass | 黑洞质量(太阳质量) | 0.1-1000 | 1.0 |
| spin | 自旋参数a | 0.0-0.999 | 0.0 |
| distance | 观测者距离 | 0.1-100 | 1.0 |
| inclination | 观测倾角 | 0-π | 0.0 |

### 模拟参数设置

| 参数 | 说明 | 范围 | 默认值 |
|------|------|------|--------|
| photons | 光线数量 | 100-100000 | 1000 |
| max_steps | 最大积分步数 | 1000-1000000 | 10000 |
| step_size | 积分步长 | 0.001-0.1 | 0.01 |
| accuracy | 计算精度 | 1e-10-1e-3 | 1e-6 |

### 输出格式

- **JSON**: 结构化数据，适合程序处理
- **PNG**: 图像文件，适合查看和分享
- **PDF**: 矢量图形，适合打印和发表
- **SVG**: Web友好的矢量格式

## 命令行参数

```
黑洞光线追踪系统

optional arguments:
  --mode {gui,cli,batch}      运行模式 (默认: gui)
  --config PATH               配置文件路径
  --mass FLOAT                黑洞质量 (太阳质量)
  --spin FLOAT                自旋参数 a (0-0.999)
  --photons INT               光线数量 (默认: 1000)
  --max-steps INT             最大积分步数 (默认: 10000)
  --step-size FLOAT           积分步长 (默认: 0.01)
  --output PATH               输出文件路径
  --format {json,png,pdf,svg} 输出格式 (默认: json)
  --log-level {DEBUG,INFO,WARNING,ERROR}
                              日志级别 (默认: INFO)
  --verbose, -v               详细输出
  --license                   显示许可证信息
  --version                   显示版本信息
  --help, -h                  显示帮助信息
```

## 配置文件

配置文件使用JSON格式，包含以下主要部分:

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
    "dpi": 300,
    "colormap": "viridis"
  },
  "logging": {
    "level": "INFO",
    "file": "logs/system.log",
    "console_output": true
  }
}
```

### 配置文件管理

```python
from config_manager import ConfigManager

# 创建配置管理器
config = ConfigManager()

# 设置参数
config.set('physics.mass', 2.0)
config.set('simulation.photons', 5000)

# 获取参数
mass = config.get('physics.mass')

# 保存配置
config.save_config('my_config.json')

# 加载配置
config.load_config('my_config.json')
```

## 日志系统

系统提供多级日志记录功能:

```python
from logger import setup_logger

# 设置日志记录器
logger = setup_logger(
    name="MyApp",
    log_level="INFO",
    log_file="logs/app.log",
    console_output=True
)

# 记录日志
logger.debug("调试信息")
logger.info("一般信息")
logger.warning("警告信息")
logger.error("错误信息")
```

### 错误报告

系统会自动收集和报告错误:

- **错误类型统计**: 分类统计不同类型的错误
- **性能分析**: 记录函数执行时间和内存使用
- **崩溃报告**: 自动生成详细的崩溃报告
- **系统信息**: 收集系统和环境信息

## API文档

### 主启动器 API

```python
from main_launcher import BlackHoleLauncher

# 创建启动器
launcher = BlackHoleLauncher()

# 初始化
launcher.setup('config.json')

# 运行模拟
results = launcher.run_simulation()
```

### 配置管理器 API

```python
from config_manager import ConfigManager

# 创建配置管理器
config = ConfigManager()

# 验证配置
if config.validate():
    print("配置有效")
```

### 错误报告 API

```python
from logger import setup_error_reporting

# 设置错误报告
error_reporter = setup_error_reporting('logs')

# 报告错误
error_id = error_reporter.report_error(exception, context)
```

## 许可证

本项目采用 [MIT 许可证](LICENSE)。

```
MIT License

Copyright (c) 2025 MiniMax AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

详细许可证信息请参阅 [LICENSE](LICENSE) 和 [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) 文件。

## 贡献指南

我们欢迎社区贡献！请遵循以下步骤:

### 开发环境设置

1. **Fork项目**
2. **创建开发分支**: `git checkout -b feature/your-feature`
3. **安装开发依赖**: `pip install -r requirements-dev.txt`
4. **运行测试**: `python -m pytest tests/`

### 代码规范

- 遵循PEP 8代码风格
- 添加适当的注释和文档字符串
- 编写单元测试
- 更新相关文档

### 提交规范

- 清晰的提交信息
- 功能性变更需要测试
- 文档更新(如果需要)

## 技术支持

- **问题报告**: [GitHub Issues](https://github.com/your-repo/issues)
- **功能请求**: [GitHub Discussions](https://github.com/your-repo/discussions)
- **技术文档**: [Wiki](https://github.com/your-repo/wiki)
- **邮箱支持**: support@minimax.ai

## 更新日志

### v1.0.0 (2025-10-30)
- 初始版本发布
- 实现基本的光线追踪功能
- 图形用户界面
- 配置管理系统
- 完整的日志和错误报告系统

## 致谢

感谢以下开源项目和社区:

- [NumPy](https://numpy.org/) - 数值计算基础
- [SciPy](https://scipy.org/) - 科学计算工具
- [Matplotlib](https://matplotlib.org/) - 数据可视化
- [Python社区](https://www.python.org/) - 优秀的开发环境

---

**注意**: 这是一个科学研究工具，用于教育和研究目的。在进行实际的天体物理研究时，请验证所有结果的准确性。