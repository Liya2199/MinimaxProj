# 黑洞光线轨迹动画系统

一个基于Python的光线轨迹动画系统，用于可视化和模拟光线在史瓦西黑洞引力场中的传播过程。

## 功能特性

### 核心功能
- 🔬 **物理模拟**: 基于广义相对论的史瓦西黑洞光线追踪
- 🎬 **实时光线轨迹绘制**: 动态展示光线传播过程
- 🎨 **分类显示**: 支持弱偏转、强偏转、捕获、逃逸四种光线类型
- ⚡ **动画参数控制**: 可调节帧率、时长、轨迹长度等
- 💾 **多格式导出**: 支持GIF、MP4、AVI、PNG、JSON、报告等格式

### 高级功能
- 🎮 **图形界面**: 友好的GUI控制系统
- 📊 **统计分析**: 自动分析光线轨迹数据
- 🎭 **预设场景**: 演示、多角度、密集光束等预设
- 📁 **批量导出**: 一键导出多种格式
- 🔧 **参数自定义**: 灵活的光源位置、撞击参数设置

## 安装依赖

```bash
# 安装核心依赖
pip install -r requirements.txt

# 可选：安装视频导出支持
pip install ffmpeg-python imageio-ffmpeg
```

## 快速开始

### 1. 命令行方式

```bash
# 创建演示动画
python main_animation.py --rays 30 --fps 25 --duration 10 --show

# 导出动画
python main_animation.py --rays 20 --format gif --output my_animation

# 导出所有格式
python main_animation.py --rays 25 --export-all --output ray_demo
```

### 2. 图形界面方式

```bash
# 启动GUI
python gui_controller.py
```

### 3. 编程方式

```python
from main_animation import RayAnimationSystem

# 创建系统
system = RayAnimationSystem()

# 初始化
system.initialize_system()

# 生成光线
trajectories = system.create_sample_rays(30)

# 播放动画
system.run_animation(fps=25, duration=10)

# 保存动画
system.save_animation("animation.gif", format_type="gif")
```

## 命令行参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--rays` | 20 | 光线数量 |
| `--fps` | 20 | 动画帧率 |
| `--duration` | 8.0 | 动画时长(秒) |
| `--output` | animation | 输出文件名 |
| `--format` | gif | 输出格式(gif/mp4/avi) |
| `--mode` | demo | 运行模式(demo/custom/static) |
| `--show` | False | 显示动画 |
| `--export-all` | False | 导出所有格式 |

## 文件结构

```
python/
├── config.py              # 配置文件
├── ray_tracer.py          # 光线追踪模块
├── animation_renderer.py  # 动画渲染器
├── export_utils.py        # 导出功能
├── main_animation.py      # 主程序
├── gui_controller.py      # 图形界面
├── requirements.txt       # 依赖包
└── README.md             # 说明文档
```

## 物理原理

### 史瓦西黑洞
- 球对称静止黑洞解
- 史瓦西半径：Rs = 2GM/c²
- 事件视界：光线无法逃脱的边界

### 光线分类
1. **弱偏转**: 撞击参数 > 5 Rs
2. **强偏转**: 撞击参数在临界值和5 Rs之间
3. **捕获**: 撞击参数 < 临界值 (~2.6 Rs)
4. **逃逸**: 超出模拟边界的光线

### 测地线方程
```
d²x^μ/dτ² = -Γ^μ_νρ dx^ν/dτ dx^ρ/dτ
```

## GUI界面使用

### 主要选项卡
- **基础设置**: 系统信息和光线数量
- **光线参数**: 光源位置和撞击参数
- **动画控制**: 播放设置和进度监控
- **导出设置**: 文件输出和格式选择

### 预设场景
- **演示场景**: 标准的光线偏转演示
- **多角度场景**: 不同入射角的光线束
- **密集光束**: 高密度光线追踪

## 导出格式说明

| 格式 | 说明 | 适用场景 |
|------|------|----------|
| GIF | 通用动画格式 | 简单分享、网页展示 |
| MP4 | 高质量视频 | 演示、教学材料 |
| AVI | 传统视频格式 | 兼容性好 |
| PNG | 静态图像 | 分析、报告 |
| JSON | 原始数据 | 进一步分析 |
| MD | 分析报告 | 文档记录 |

## 性能优化

### 参数调整
- 减少光线数量以提高计算速度
- 减小动画时长以减少文件大小
- 调整积分步长以平衡精度和性能

### 系统要求
- Python 3.7+
- 内存: 建议4GB+
- 处理器: 多核CPU推荐

## 示例用法

### 创建自定义场景

```python
import numpy as np
from main_animation import RayAnimationSystem

# 创建系统
system = RayAnimationSystem()
system.initialize_system()

# 自定义初始条件
initial_conditions = [
    (np.array([-20, 5]), np.array([1, 0])),   # 光源位置, 方向
    (np.array([-20, -5]), np.array([1, 0])),
    (np.array([-25, 0]), np.array([1, 0.1])),
]

# 追踪光线
trajectories = system.create_custom_rays(initial_conditions)

# 保存结果
system.export_all("custom_scene", ["gif", "png", "json"])
```

### 批量处理

```python
# 生成多个不同参数的场景
for i, num_rays in enumerate([10, 20, 30, 50]):
    trajectories = system.create_sample_rays(num_rays)
    system.save_animation(f"scene_{i+1}.gif")
```

## 故障排除

### 常见问题

1. **ImportError**: 确保安装了所有依赖包
2. **动画播放慢**: 减少光线数量或帧率
3. **导出失败**: 检查输出目录权限和磁盘空间
4. **计算时间长**: 调整积分步长或光线数量

### 性能优化建议

- 使用较少的轨迹点进行预览
- 调整步长以平衡精度和速度
- 关闭其他占用内存的程序
- 使用SSD存储大文件

## 开发指南

### 扩展系统

```python
# 添加新的光线类型
from ray_tracer import RayType

# 扩展渲染器
class CustomRenderer(RayAnimationRenderer):
    def custom_draw_method(self):
        # 自定义绘制逻辑
        pass
```

### 自定义物理模型

```python
# 修改物理参数
config = Config()
config.SCHWARZSCHILD_RADIUS = 2.0  # 更大的黑洞
system = RayAnimationSystem(config)
```

## 贡献指南

欢迎提交问题报告和改进建议！

### 开发环境设置

```bash
git clone <repository>
cd python
pip install -r requirements.txt
```

### 测试

```bash
python -m pytest tests/
```

## 许可证

本项目采用MIT许可证。

## 致谢

基于广义相对论的物理原理构建，感谢开源社区提供的优秀工具。

---

**注意**: 本系统仅用于教育和科研目的。计算结果为近似值，实际物理过程可能更复杂。