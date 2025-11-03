# 黑洞光线追踪算法架构设计

## 架构概述

基于前期深入的理论研究和C++实现分析，设计一个模块化的Python黑洞光线追踪系统。该架构采用"物理模型→数值计算→可视化"的流水线设计，确保代码的清晰性、可维护性和科学准确性。

## 核心模块设计

### 1. 物理计算模块 (Physics)

#### 1.1 Schwarzschild度规类 (SchwarzschildMetric)
```python
class SchwarzschildMetric:
    """史瓦西黑洞度规计算器"""
    
    def __init__(self, mass: float = 1.0):
        """初始化黑洞质量 (几何化单位 G=c=1)"""
        self.mass = mass
        self.schwarzschild_radius = 2 * mass
    
    def gmunu(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """计算度规张量 g_μν 在给定(r, θ)处的值"""
        # 返回4x4度规矩阵
        
    def inverse_gmunu(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """计算逆度规张量 g^μν"""
        
    def christoffel_symbols(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """计算克里斯托费尔符号 Γ^μ_ναρ"""
        
    def is_in_event_horizon(self, r: float) -> bool:
        """检查是否在事件视界内"""
        
    def photon_sphere_radius(self) -> float:
        """计算光子球半径 r=3M"""
```

#### 1.2 测地线求解器 (GeodesicSolver)
```python
class GeodesicSolver:
    """测地线积分求解器"""
    
    def __init__(self, metric: SchwarzschildMetric):
        self.metric = metric
        self.integrator = RK4Integrator()
    
    def solve_geodesic(self, 
                      initial_position: tuple,
                      initial_direction: tuple, 
                      max_steps: int = 10000,
                      step_size: float = 0.01) -> GeodesicResult:
        """求解光线测地线轨迹"""
        
    def compute_conserved_quantities(self, state: np.ndarray) -> dict:
        """计算守恒量(能量、角动量)"""
        
    def adaptive_step_size(self, error: float) -> float:
        """自适应步长调整"""
```

### 2. 光线追踪模块 (RayTracer)

#### 2.1 光线追踪器 (RayTracer)
```python
class RayTracer:
    """黑洞光线追踪主控制器"""
    
    def __init__(self, metric: SchwarzschildMetric):
        self.metric = metric
        self.solver = GeodesicSolver(metric)
    
    def trace_rays(self, 
                   camera_position: tuple,
                   ray_directions: list,
                   max_distance: float = 100.0) -> List[GeodesicResult]:
        """追踪多条光线"""
        
    def create_image_plane(self, 
                          center_direction: np.ndarray,
                          resolution: tuple,
                          fov: float = np.pi/3) -> np.ndarray:
        """创建光线初始方向矩阵"""
        
    def detect_termination_conditions(self, geodesic: GeodesicResult) -> str:
        """检测光线终止条件：事件视界、无限远、数值发散"""
```

### 3. 数值积分模块 (Numerics)

#### 3.1 RK4积分器 (RK4Integrator)
```python
class RK4Integrator:
    """四阶龙格-库塔积分器"""
    
    def integrate(self, 
                  derivative_func: callable,
                  initial_state: np.ndarray,
                  step_size: float,
                  num_steps: int) -> np.ndarray:
        """执行RK4积分"""
        
    def step_rk4(self, 
                f: callable, 
                y: np.ndarray, 
                h: float) -> np.ndarray:
        """单步RK4计算"""
        
    def estimate_error(self, y_h: np.ndarray, y_2h: np.ndarray) -> float:
        """误差估计用于自适应步长"""
```

### 4. 可视化模块 (Visualization)

#### 4.1 黑洞可视化器 (BlackHoleVisualizer)
```python
class BlackHoleVisualizer:
    """黑洞3D可视化器"""
    
    def __init__(self, metric: SchwarzschildMetric):
        self.metric = metric
        
    def plot_geodesics(self, 
                      geodesics: List[GeodesicResult],
                      save_path: str = None) -> None:
        """绘制光线路径"""
        
    def plot_space_time_curvature(self, 
                                 r_range: tuple,
                                 save_path: str = None) -> None:
        """绘制时空弯曲可视化"""
        
    def animate_light_propagation(self, 
                                 geodesics: List[GeodesicResult],
                                 output_path: str) -> None:
        """创建光线传播动画"""
        
    def add_physical_features(self, ax: plt.Axes) -> None:
        """添加物理特征标识：事件视界、光子球、ISCO"""
```

#### 4.2 物理特征叠加器 (PhysicalFeatures)
```python
class PhysicalFeatures:
    """物理特征几何绘制"""
    
    def add_event_horizon(self, ax: plt.Axes, mass: float) -> None:
        """绘制事件视界 (r=2M)"""
        
    def add_photon_sphere(self, ax: plt.Axes, mass: float) -> None:
        """绘制光子球 (r=3M)"""
        
    def add_accretion_disk(self, ax: plt.Axes, 
                          inner_radius: float, 
                          outer_radius: float) -> None:
        """绘制吸积盘示意"""
```

## 数据结构设计

### 1. 光线状态 (RayState)
```python
@dataclass
class RayState:
    """光线状态向量"""
    position: np.ndarray  # 4位置坐标 (t, r, θ, φ)
    direction: np.ndarray  # 4动量/方向 (p^t, p^r, p^θ, p^φ)
    affine_parameter: float  # 仿射参数 λ
    
    @property
    def spatial_position(self) -> np.ndarray:
        """空间位置 (r, θ, φ)"""
        
    def is_valid(self) -> bool:
        """检查状态有效性"""
```

### 2. 测地线结果 (GeodesicResult)
```python
@dataclass
class GeodesicResult:
    """测地线计算结果"""
    trajectory: List[RayState]  # 完整轨迹
    initial_state: RayState  # 初始状态
    termination_reason: str  # 终止原因
    conserved_energy: float  # 守恒能量
    conserved_angular_momentum: float  # 守恒角动量
    
    @property
    def spatial_trajectory(self) -> np.ndarray:
        """空间轨迹坐标"""
        
    def compute_bending_angle(self) -> float:
        """计算光线偏折角度"""
```

## 算法流程设计

### 主要执行流程
```
1. 系统初始化
   ├── 创建SchwarzschildMetric实例
   ├── 设置黑洞质量参数
   └── 配置可视化参数

2. 光线追踪配置
   ├── 定义相机位置和方向
   ├── 创建图像平面光线网格
   ├── 设置终止条件阈值

3. 批量光线追踪
   ├── For each ray direction:
   │   ├── 计算初始状态
   │   ├── 执行RK4积分
   │   ├── 应用终止检测
   │   └── 记录轨迹数据

4. 可视化处理
   ├── 绘制3D光线路径
   ├── 叠加物理特征
   ├── 添加数值标注
   └── 输出高质量图像
```

### 数值稳定性保障
```
1. 自适应步长控制
   ├── 初始步长估算
   ├── 误差阈值监控
   └── 动态步长调整

2. 边界条件处理
   ├── 事件视界检测
   ├── 数值发散预警
   └── 仿射参数饱和

3. 精度管理
   ├── 双精度浮点计算
   ├── 守恒量监控
   └── 误差传播跟踪
```

## 性能优化策略

### 1. 计算优化
- **向量化计算**：使用NumPy进行批量光线计算
- **内存管理**：轨迹数据高效存储和访问
- **并行计算**：多进程处理光线批量追踪

### 2. 可视化优化
- **3D渲染加速**：利用Matplotlib 3D功能
- **图形质量控制**：平衡渲染质量与性能
- **交互性设计**：用户友好的参数调节界面

## 扩展性设计

### 1. 物理模型扩展
- **克尔黑洞**：支持旋转黑洞的Kerr度规
- **带电黑洞**：支持Reissner-Nordström度规
- **宇宙学背景**：支持FRW度规

### 2. 数值方法扩展
- **高阶积分器**：RK5/6阶方法
- **辛积分器**：保持几何性质的积分方法
- **机器学习增强**：神经网络辅助预测

### 3. 可视化增强
- **VR/AR支持**：沉浸式可视化体验
- **实时交互**：动态参数调整
- **科学出版**：高质量图像导出

## 质量保证

### 1. 代码质量
- **类型提示**：完整的Python类型标注
- **文档字符串**：详细的docstring说明
- **单元测试**：核心函数的测试覆盖

### 2. 科学验证
- **基准测试**：与已知结果对比验证
- **物理一致性**：守恒量检验
- **数值精度**：收敛性分析

### 3. 用户体验
- **示例脚本**：完整的使用示例
- **参数说明**：详细的参数文档
- **错误处理**：友好的错误提示

---

**架构优势总结**：
1. **模块化设计**：清晰的代码结构，易于维护和扩展
2. **物理准确性**：基于严格的广义相对论理论
3. **数值稳定性**：robust的积分算法和误差控制
4. **可视化质量**：专业级的科学可视化
5. **教育价值**：适合学习和演示的清晰实现
