# 黑洞模拟系统 - 项目文件说明
# Black Hole Simulation System - Project Files Description

## 项目结构

```
黑洞模拟系统/
├── blackhole_system_launcher.py    # 统一主启动器 ⭐
├── config_manager.py               # 配置管理器
├── logger.py                       # 日志系统
├── ui_components.py                # 图形用户界面
├── license.py                      # 许可证信息
├── quick_start.py                  # 快速启动脚本
├── start_windows.bat               # Windows启动脚本
├── start_linux_mac.sh              # Linux/macOS启动脚本
├── README_SYSTEM.md                # 系统使用指南
├── FILES.md                        # 本文件 - 项目文件说明
├── LICENSE                         # MIT许可证文件
├── requirements.txt                # Python依赖包列表
├── logs/                           # 日志目录
├── output/                         # 输出文件目录
├── cache/                          # 缓存目录
├── config/                         # 配置文件目录
└── temp/                           # 临时文件目录
```

## 核心文件说明

### 🎯 主启动器
**文件**: `blackhole_system_launcher.py`
**描述**: 系统统一主启动器，集成了所有功能模块
**功能**:
- 命令行参数解析
- 图形用户界面启动
- 批量处理模式
- 系统环境检查
- 性能基准测试
- 演示模式
- 错误报告和日志

### ⚙️ 配置管理
**文件**: `config_manager.py`
**描述**: 配置文件管理器
**功能**:
- JSON格式配置文件读写
- 配置验证和默认值管理
- 配置导入导出
- 支持嵌套配置参数

### 📊 日志系统
**文件**: `logger.py`
**描述**: 完整的日志记录和错误报告系统
**功能**:
- 多级别日志记录
- 文件轮转和归档
- 错误和崩溃报告
- 性能监控日志
- 彩色控制台输出

### 🖥️ 用户界面
**文件**: `ui_components.py`
**描述**: 图形用户界面组件
**功能**:
- 基于Tkinter的GUI
- 实时参数设置
- 可视化结果显示
- 交互式控制面板
- 菜单和工具栏

### 📜 许可证管理
**文件**: `license.py`
**描述**: 许可证和版权信息管理
**功能**:
- MIT许可证信息
- 第三方库许可证管理
- 版权声明生成
- 许可证合规性检查

### 🚀 快速启动
**文件**: `quick_start.py`
**描述**: 交互式快速启动脚本
**功能**:
- 环境自动检测
- 依赖包自动安装
- 启动模式选择向导

### 🖱️ 平台启动脚本

**Windows**: `start_windows.bat`
- 双击即可运行
- 自动检测Python环境
- 中文界面菜单

**Linux/macOS**: `start_linux_mac.sh`
- 终端运行: `./start_linux_mac.sh`
- 彩色输出和进度显示
- 跨平台兼容性

### 📖 文档
**文件**: `README_SYSTEM.md`
**描述**: 完整的系统使用指南
**内容**:
- 安装说明
- 功能特性介绍
- 详细使用教程
- 高级配置指南
- 故障排除

## 运行方式

### 1. 图形界面模式（推荐新手）
```bash
python blackhole_system_launcher.py --mode gui
```
或使用启动脚本:
- Windows: 双击 `start_windows.bat`
- Linux/macOS: 运行 `./start_linux_mac.sh`

### 2. 命令行模式（推荐高级用户）
```bash
python blackhole_system_launcher.py --mode cli --mass 1.0 --spin 0.5
```

### 3. 演示模式（快速体验）
```bash
python blackhole_system_launcher.py --demo
```

### 4. 批量处理模式
```bash
python blackhole_system_launcher.py --mode batch --config batch_config.json
```

### 5. 系统检查
```bash
python blackhole_system_launcher.py --check-env
```

## 系统要求

### Python版本
- Python 3.7 或更高版本

### 必需依赖
- numpy >= 1.19.0
- matplotlib >= 3.3.0
- tkinter (Python标准库)

### 可选依赖
- scipy >= 1.6.0 (提高计算性能)
- seaborn (更好的可视化效果)
- psutil (系统监控)

### 安装依赖
```bash
pip install numpy matplotlib scipy
```

## 输出文件说明

### 日志文件
- `logs/system.log` - 系统主日志
- `logs/ERROR_YYYYMMDD_HHMMSS_error.json` - 错误报告
- `logs/CRASH_YYYYMMDD_HHMMSS_crash.json` - 崩溃报告

### 输出结果
- JSON格式: 完整的模拟数据
- PNG/PDF/SVG: 可视化图像
- CSV格式: 表格数据

### 配置文件
- `config/default.json` - 默认配置
- `config/current.json` - 当前配置

## 许可证信息

本项目采用 **MIT License**，允许：
- ✅ 商业使用
- ✅ 修改代码
- ✅ 分发软件
- ✅ 私人使用
- ✅ 二次许可

要求：
- 📋 保留版权声明
- 📋 保留许可证文本

## 技术支持

### 系统诊断
```bash
python blackhole_system_launcher.py --check-env --verbose
```

### 性能测试
```bash
python blackhole_system_launcher.py --benchmark
```

### 查看日志
```bash
cat logs/system.log
```

## 更新历史

### v2.0.0 (2025-10-30)
- ✅ 统一主启动器
- ✅ 图形界面优化
- ✅ 批量处理功能
- ✅ 系统环境检查
- ✅ 性能基准测试
- ✅ 跨平台启动脚本
- ✅ 完整文档系统

### v1.0.0 (2025-10-29)
- 基础功能实现
- 命令行模式
- 简单图形界面

## 贡献指南

欢迎社区贡献！请遵循以下步骤：

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 创建 Pull Request

### 开发环境设置
```bash
git clone <repository-url>
cd blackhole-simulation-system
pip install -r requirements.txt
```

### 代码规范
- 遵循 PEP 8
- 添加适当的注释
- 包含单元测试
- 更新文档

---

**作者**: MiniMax AI  
**版本**: 2.0.0  
**许可证**: MIT License

感谢使用黑洞模拟系统！🎉