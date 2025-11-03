# 黑洞3D可视化模块

一个基于Python和matplotlib的完整黑洞3D可视化系统，实现黑洞渲染、光线轨迹追踪和交互式控制功能。

## 功能特性

### 🌌 核心功能
- **3D黑洞渲染**: 基于matplotlib的实时3D可视化
- **光线轨迹追踪**: 精确计算黑洞附近光线的弯曲轨迹
- **物理参数计算**: 完整的黑洞物理参数计算库
- **交互式控制**: 支持滑块、按钮和键盘快捷键控制
- **立体视觉效果**: 左右眼视角的立体图像生成
- **多格式导出**: 支持PNG、SVG、JSON、HTML等多种格式

### 🌀 可视化组件
- **事件视界**: 黑洞的边界，黑色球体表示
- **吸积盘**: 围绕黑洞的高温物质盘，带颜色渐变
- **光线轨迹**: 展示引力透镜效应的弯曲光线
- **空间弯曲**: 可视化黑洞周围的时空弯曲
- **引力透镜**: 多光源的透镜效应演示
- **光子球**: 稳定光子轨道的光环

### 📊 预设黑洞类型
- **人马座A***: 银河系中心黑洞 (4.3×10⁶ M☉)
- **M87***: 室女座星系团中心黑洞 (6.5×10⁹ M☉)
- **天鹅座X-1**: 恒星质量黑洞 (21.2 M☉)
- **中等质量黑洞**: 1×10⁴ M☉
- **超大质量黑洞**: 1×10⁹ M☉
- **教学演示黑洞**: 标准1 M☉

## 安装依赖

```bash
pip install numpy matplotlib scipy
```

## 快速开始

### 1. 基础使用

```python
from blackhole_3d_renderer import BlackHole3DRenderer

# 创建渲染器
renderer = BlackHole3DRenderer()

# 渲染黑洞
renderer.render_black_hole()

# 显示交互式界面
renderer.run_interactive()
```

### 2. 光线追踪分析

```python
from light_ray_tracer import LightRayTracer

# 创建光线追踪器
tracer = LightRayTracer(mass=1.0)

# 追踪多条光线
rays_data = tracer.trace_multiple_rays(num_rays=50, ray_radius=5.0)

# 分析结果
tracer.analyze_lensing_effects(rays_data)

# 可视化
tracer.visualize_rays(rays_data)
```

### 3. 物理参数计算

```python
from black_hole_physics import BlackHolePhysics

physics = BlackHolePhysics()

# 获取黑洞信息
info = physics.get_black_hole_info('sagittarius_a')
print(f"史瓦西半径: {info['schwarzschild_radius_m']:.2e} m")
```

### 4. 综合演示

```python
from main import BlackHoleVisualizationSuite

suite = BlackHoleVisualizationSuite()

# 运行综合演示
results = suite.run_comprehensive_demo()
```

## 模块结构

### 核心模块

#### 1. `blackhole_3d_renderer.py`
主要的3D渲染引擎
- `BlackHole3DRenderer`: 3D可视化主类
- 事件视界、吸积盘、光线轨迹渲染
- 交互式控件 (滑块、按钮)
- 立体视图生成

#### 2. `light_ray_tracer.py`
光线追踪计算模块
- `LightRayTracer`: 光线轨迹计算
- 测地线方程求解
- 引力透镜效应分析
- 多光线批量处理

#### 3. `black_hole_physics.py`
物理参数计算库
- `BlackHolePhysics`: 物理计算主类
- 史瓦西半径、光子球、ISCO计算
- 霍金温度、蒸发时间
- 光线偏折角计算

#### 4. `interactive_controller.py`
交互式控制界面
- `InteractiveController`: 交互控制主类
- 滑块、按钮、复选框控制
- 键盘快捷键支持
- 预设配置管理

#### 5. `export_manager.py`
导出功能管理
- `ExportManager`: 导出功能主类
- 图像、数据、报告导出
- 批量导出支持
- 演示幻灯片生成

### 辅助文件

#### 6. `main.py`
主程序入口，整合所有功能
- `BlackHoleVisualizationSuite`: 套件主类
- 多种运行模式支持
- 命令行参数解析

#### 7. `examples.py`
使用示例集合
- 8个完整示例
- 涵盖所有主要功能
- 可独立运行的演示

## 使用示例

### 示例1: 基础渲染

```python
python examples.py
# 运行所有示例
```

### 示例2: 自定义参数

```python
from main import BlackHoleVisualizationSuite

suite = BlackHoleVisualizationSuite()

# 创建自定义黑洞可视化
suite.create_basic_visualization(mass=10.0)
```

### 示例3: 光线分析

```python
# 分析特定黑洞的光线轨迹
suite.create_light_ray_analysis(
    mass=4.3e6,  # 人马座A*质量
    num_rays=100,
    ray_radius=10.0
)
```

### 示例4: 交互式模式

```python
# 启动交互式界面
suite.create_interactive_visualization(mass=1.0)
```

### 示例5: 导出结果

```python
# 导出综合仿真结果
suite.export_comprehensive_simulation(
    mass=1.0,
    black_hole_type='educational',
    include_analysis=True
)
```

## 命令行使用

```bash
# 基础模式
python main.py --mode basic --mass 2.0

# 交互式模式
python main.py --mode interactive --mass 1.0

# 光线分析
python main.py --mode rays --mass 4.3e6 --num-rays 100

# 物理比较
python main.py --mode physics

# 立体视图
python main.py --mode stereo --mass 1.0

# 导出模式
python main.py --mode export --black-hole-type sagittarius_a

# 综合演示
python main.py --mode demo
```

## 交互式控件

### 键盘快捷键
- `空格键`: 播放/暂停动画
- `r`: 重置参数
- `s`: 保存当前图像
- `↑/↓/←/→`: 旋转视角
- `+ / -`: 缩放视图

### 鼠标控件
- **滚轮**: 缩放
- **拖拽**: 旋转视角
- **滑块**: 调整参数

### 控制面板
- **质量滑块**: 调整黑洞质量 (0.1 - 1000 M☉)
- **光线数量**: 调整光线轨迹数量 (10 - 200)
- **时间步长**: 调整计算精度 (50 - 500)
- **旋转速度**: 调整自动旋转速度
- **质量级别**: 选择渲染质量 (低/中/高)
- **显示选项**: 控制各组件的显示/隐藏

## 导出格式

### 图像格式
- **PNG**: 高质量位图
- **SVG**: 矢量图形
- **PDF**: 矢量文档
- **JPEG**: 压缩图像

### 数据格式
- **JSON**: 结构化数据
- **CSV**: 表格数据
- **TXT**: 文本报告

### 报告格式
- **HTML**: 交互式网页报告
- **Markdown**: 文档格式

### 动画格式
- **GIF**: 循环动画
- **MP4**: 视频格式

## 物理计算

### 主要参数
- **史瓦西半径**: `r_s = 2GM/c²`
- **光子球**: `r_ph = 1.5r_s`
- **最内稳定圆轨道**: `r_isco = 3r_s`
- **霍金温度**: `T = ħc³/(8πGMk_B)`

### 光线追踪
- 使用测地线方程计算轨迹
- 支持牛顿近似和广义相对论修正
- 事件视界检测和捕获判定
- 偏折角和碰撞参数计算

### 引力透镜效应
- 多光源透镜计算
- 透镜截面估算
- 观测效应预测

## 性能优化

### 计算优化
- 使用scipy的`solve_ivp`进行数值求解
- 事件检测优化轨迹计算
- 向量化计算提高效率

### 渲染优化
- 分层渲染减少计算负担
- LOD (细节层次) 质量控制
- 内存管理优化

### 交互优化
- 异步计算保持界面响应
- 增量更新减少重绘
- 缓存机制提高性能

## 扩展功能

### 自定义黑洞
可以添加新的黑洞类型到配置中：

```python
suite.black_hole_configs['custom_bh'] = {
    'mass': 1e7,
    'description': '自定义黑洞',
    'distance': '10 Mpc',
    'characteristics': '特殊属性描述'
}
```

### 自定义渲染
扩展渲染功能：

```python
class CustomRenderer(BlackHole3DRenderer):
    def render_custom_feature(self):
        # 添加自定义渲染逻辑
        pass
```

### 物理模型扩展
添加新的物理计算：

```python
class ExtendedPhysics(BlackHolePhysics):
    def calculate_kerr_parameters(self, spin_parameter):
        # 计算Kerr黑洞参数
        pass
```

## 故障排除

### 常见问题

1. **图像不显示**
   - 确保matplotlib后端设置正确
   - 在Jupyter中使用`%matplotlib widget`

2. **计算速度慢**
   - 减少光线数量
   - 降低时间步长
   - 选择低质量渲染

3. **内存不足**
   - 关闭其他应用程序
   - 分批处理大量光线
   - 使用更小的坐标系

4. **导出失败**
   - 检查文件写入权限
   - 确保输出目录存在
   - 验证格式参数

### 错误日志
模块会输出详细的错误信息和建议解决方案。

## 开发信息

### 版本信息
- 当前版本: 1.0.0
- Python要求: ≥3.7
- 依赖版本: numpy≥1.19, matplotlib≥3.3, scipy≥1.7

### 测试覆盖
- 单元测试覆盖核心功能
- 集成测试验证完整流程
- 性能测试确保效率

### 贡献指南
1. Fork项目仓库
2. 创建功能分支
3. 添加测试用例
4. 提交Pull Request

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue到项目仓库
- 发送邮件到开发者

## 致谢

感谢以下开源项目：
- matplotlib: 强大的可视化库
- numpy: 数值计算基础
- scipy: 科学计算工具
- 爱因斯坦广义相对论理论

---

*本模块仅用于教育和科研目的，所有物理计算基于广义相对论的经典理论。*