# 黑洞可视化核心模块

使用matplotlib最佳实践实现的Python黑洞可视化系统，提供高质量的物理精确黑洞渲染功能。

## 主要功能

### 🕳️ 黑洞渲染系统
- **事件视界**: Schwarzschild黑洞的完整事件视界渲染
- **奇点**: 黑洞奇点的可视化表示
- **光子球**: 光子轨道稳定区域的光子球渲染
- **吸积盘**: 高温等离子体吸积盘的温度分布可视化
- **时空弯曲**: 黑洞引力场导致的时空几何变形

### 🎨 高质量渲染
- **非交互模式**: 优化的Agg后端，适合批量生成
- **高分辨率**: 支持300 DPI+高质量输出
- **专业色彩方案**: 多种科学可视化色彩映射
- **跨平台字体**: 自动检测和配置系统字体
- **最佳实践**: 遵循科学可视化标准

### 📊 核心可视化类
- **BlackHoleRenderer**: 核心黑洞渲染器
- **MatplotlibConfig**: matplotlib配置管理
- **ColorSchemes**: 专业色彩方案集合
- **BlackHoleVisualization**: 统一API接口

## 安装依赖

```bash
pip install numpy matplotlib
```

## 快速开始

### 基础使用

```python
from visualization_core import BlackHoleVisualization

# 创建可视化系统
vis = BlackHoleVisualization()

# 生成黑洞可视化
results = vis.create_comprehensive_visualization(
    mass=1.0,  # 1个太阳质量
    save_output=True,
    filename_prefix="my_blackhole"
)

print(f"生成的文件: {results}")
```

### 高级配置

```python
from matplotlib_config import setup_matplotlib
from visualization_core import BlackHoleVisualization
from color_schemes import ColorSchemes

# 自定义matplotlib配置
config = setup_matplotlib(
    dpi=600,                    # 超高分辨率
    figsize=(16, 12),          # 大尺寸图像
    main_font='Times New Roman', # 学术字体
    font_size=14
)

# 创建可视化系统
vis = BlackHoleVisualization(
    config=config,
    scheme_name='scientific_instrument',
    auto_setup=True
)

# 生成综合可视化
results = vis.create_comprehensive_visualization(
    mass=2.5,
    save_output=True
)
```

### 物理参数控制

```python
from black_hole_renderer import BlackHoleRenderer

# 创建黑洞渲染器
renderer = BlackHoleRenderer(config)

# 设置黑洞参数
renderer.update_parameters(
    mass=1.0,              # 质量 (太阳质量)
    spin=0.8,              # 自旋参数 (0-1)
    temperature=1e9,       # 吸积盘温度 (K)
    accretion_rate=0.1     # 吸积率
)

# 生成特定视图
fig = renderer.render_black_hole_overview()
fig_photon = renderer.render_photon_sphere_detail()

# 保存图像
config.save_figure(fig, "blackhole_detailed.png")
config.save_figure(fig_photon, "photon_sphere.png")
```

### 色彩方案

```python
from color_schemes import ColorSchemes

# 获取可用色彩方案
schemes = ColorSchemes()
available = schemes.list_schemes()
print(f"可用方案: {available}")

# 应用特定方案
vis = BlackHoleVisualization(scheme_name='temperature_mapping')

# 自定义颜色映射
cmap = ScientificColormaps.temperature_cmap()
```

### 参数导入导出

```python
# 导出当前参数
export_file = vis.export_parameters("my_config.json")

# 加载参数
vis_new = BlackHoleVisualization()
vis_new.load_parameters("my_config.json")
```

### 质量比较分析

```python
# 比较不同质量黑洞
comparison_results = vis.create_comparison_plot(
    masses=[0.5, 1.0, 2.0, 5.0, 10.0],
    save_output=True
)
```

## 文件结构

```
blackhole_visualization/
├── __init__.py                  # 包初始化和主要导出
├── matplotlib_config.py         # matplotlib配置管理
├── black_hole_renderer.py       # 核心黑洞渲染器
├── color_schemes.py            # 专业色彩方案
├── visualization_core.py        # 统一API接口
├── example_complete.py          # 完整使用示例
└── README.md                   # 本文档
```

## 主要类和函数

### MatplotlibConfig
```python
class MatplotlibConfig:
    def __init__(self, dpi=300, figsize=(12, 8))
    def configure_fonts(self, main_font='DejaVu Sans', size=12)
    def configure_quality(self, dpi=300, transparent=False)
    def create_figure(self, figsize=None, **kwargs)
    def save_figure(self, fig, filename, **kwargs)
```

### BlackHoleRenderer
```python
class BlackHoleRenderer:
    def __init__(self, config: MatplotlibConfig)
    def update_parameters(self, **kwargs)
    def render_black_hole_overview(self) -> plt.Figure
    def render_photon_sphere_detail(self) -> plt.Figure
    def get_parameters(self) -> Dict[str, Any]
```

### BlackHoleVisualization
```python
class BlackHoleVisualization:
    def __init__(self, config=None, scheme_name='black_hole_deep_space')
    def create_comprehensive_visualization(self, mass=1.0) -> Dict[str, str]
    def create_comparison_plot(self, masses: List[float]) -> Dict[str, str]
    def export_parameters(self, filename: str) -> str
    def get_system_info(self) -> Dict[str, Any]
```

## 物理参数说明

### 黑洞参数 (BlackHoleParams)
- **mass**: 黑洞质量，以太阳质量为单位
- **rs**: Schwarzschild半径，事件视界半径
- **photon_sphere**: 光子球半径，约为1.5×rs
- **spin**: 自旋参数，0(非自旋) 到 1(最大自旋)
- **temperature**: 吸积盘特征温度
- **accretion_rate**: 质量吸积率

### 默认值
- 质量: 1.0 M☉
- Schwarzschild半径: 2.95 km per M☉
- 光子球半径: 1.5 × rs
- 内稳定轨道: 3 × rs (非自旋情况下)

## 色彩方案

### 内置方案
1. **black_hole_deep_space**: 深空黑洞主题
2. **scientific_instrument**: 科学仪器主题
3. **temperature_mapping**: 温度分布映射
4. **field_visualization**: 场可视化
5. **modern_clean**: 现代简洁风格

### 颜色映射
- **温度映射**: 低温蓝→高温红
- **场强映射**: 负场→零场→正场
- **黑洞映射**: 黑色→彩色谱
- **时空弯曲**: 浅色→深色梯度

## 输出格式

### 支持的图像格式
- **PNG**: 默认，支持透明度
- **PDF**: 矢量格式，适合印刷
- **SVG**: 矢量格式，可缩放
- **JPG**: 有损压缩格式

### 默认设置
- 分辨率: 300 DPI
- 尺寸: 12×8 英寸
- 背景: 白色
- 字体: DejaVu Sans (跨平台)

## 性能优化

### 渲染速度
- 单张概览图: ~0.5-2秒
- 光子球详细图: ~1-3秒
- 3D视图: ~3-8秒

### 内存使用
- 基础渲染: ~50-100MB
- 复杂3D: ~200-500MB
- 大批量渲染: 建议分批处理

## 最佳实践

### 1. 分辨率选择
- **演示**: 150 DPI
- **论文**: 300 DPI
- **海报**: 600+ DPI

### 2. 色彩方案选择
- **科学展示**: scientific_instrument
- **艺术效果**: black_hole_deep_space
- **数据分析**: temperature_mapping

### 3. 参数设置
- **小质量黑洞** (<1 M☉): 展示详细结构
- **中等质量** (1-10 M☉): 平衡效果和细节
- **大质量黑洞** (>10 M☉): 展示物理尺度

### 4. 批量处理
```python
# 批量生成不同质量的可视化
masses = [0.5, 1.0, 2.0, 5.0, 10.0]
for mass in masses:
    results = vis.create_comprehensive_visualization(
        mass=mass,
        save_output=True,
        filename_prefix=f"blackhole_M{mass:.1f}"
    )
```

## 故障排除

### 常见问题

**Q: 字体显示不正确**
A: 配置系统字体路径或使用matplotlib默认字体

**Q: 图像质量模糊**
A: 增加DPI设置，检查输出文件格式

**Q: 内存不足**
A: 减少网格分辨率，分批处理大型图像

**Q: 色彩方案不存在**
A: 检查方案名称，使用list_schemes()获取可用方案

### 错误代码
- `ValueError`: 无效的物理参数或配置
- `FileNotFoundError`: 输出目录不存在
- `ImportError`: 缺少必要依赖

## 示例运行

```bash
# 运行完整示例
python example_complete.py

# 检查依赖
python -c "from blackhole_visualization import check_dependencies; print(check_dependencies())"

# 快速测试
python -c "from blackhole_visualization import quick_start_example; result = quick_start_example(); print('成功生成', len(result['files_created']), '个文件')"
```

## 技术规格

### 系统要求
- Python 3.8+
- NumPy 1.20+
- Matplotlib 3.5+
- 支持平台: Windows, macOS, Linux

### 输出规格
- 最大分辨率: 3000 DPI
- 最大图像尺寸: 100×100 英寸
- 支持色彩空间: RGB, RGBA, CMYK

### 物理精度
- 事件视界: 精确到Schwarzschild度规
- 光子球: 1.5×rs (相对论修正)
- 吸积盘: Shakura-Sunyaev盘模型

## 版本历史

### v1.0.0
- 初始版本
- 基础黑洞渲染
- matplotlib配置
- 色彩方案系统
- 统一API接口

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- 创建GitHub Issue
- 发送邮件至项目维护者

---

*本模块致力于提供高质量的物理精确黑洞可视化工具，助力科学研究和教学。*