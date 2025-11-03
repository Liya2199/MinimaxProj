# 扩展开发指南

本指南详细介绍了如何扩展黑洞模拟系统的功能，包括添加新的物理模型、可视化组件和集成方式。

## 📋 目录

- [架构设计](#架构设计)
- [添加新物理模型](#添加新物理模型)
- [扩展可视化系统](#扩展可视化系统)
- [Python-C++集成](#python-cpp集成)
- [插件开发](#插件开发)
- [API设计](#api设计)
- [测试和验证](#测试和验证)
- [文档编写](#文档编写)

## 架构设计

### 系统架构

```python
"""
黑洞模拟系统架构

核心层 (Core Layer)
├── BlackHolePhysics      - 物理计算引擎
├── LightRayTracer        - 光线追踪引擎  
├── GeodesicSolver        - 测地线求解器
└── NumericalIntegrator   - 数值积分器

可视化层 (Visualization Layer)
├── BlackHole3DRenderer   - 3D渲染器
├── InteractiveController - 交互控制器
├── AnimationManager      - 动画管理器
└── ExportManager         - 导出管理器

应用层 (Application Layer)
├── VisualizationSuite    - 可视化套件
├── BatchProcessor        - 批处理器
├── WorkflowManager       - 工作流管理器
└── ConfigurationManager  - 配置管理器

扩展层 (Extension Layer)
├── PluginSystem          - 插件系统
├── ModelRegistry         - 模型注册
└── CustomHooks           - 自定义钩子
"""
```

### 设计原则

1. **模块化**: 每个组件都有明确的职责
2. **可扩展**: 支持动态添加新功能
3. **可测试**: 所有组件都有对应的测试
4. **可配置**: 支持灵活的参数配置
5. **高性能**: 关键路径优化

### 接口定义

```python
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
import numpy as np

class BlackHoleInterface(ABC):
    """黑洞模型接口"""
    
    @abstractmethod
    def get_mass(self) -> float:
        """获取黑洞质量"""
        pass
    
    @abstractmethod
    def get_horizon_radius(self) -> float:
        """获取事件视界半径"""
        pass
    
    @abstractmethod
    def get_photon_sphere_radius(self) -> float:
        """获取光子球半径"""
        pass
    
    @abstractmethod
    def calculate_geodesic(self, initial_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """计算测地线"""
        pass

class RendererInterface(ABC):
    """渲染器接口"""
    
    @abstractmethod
    def render(self, black_hole: BlackHoleInterface) -> Any:
        """渲染黑洞"""
        pass
    
    @abstractmethod
    def export(self, format: str, filename: str) -> bool:
        """导出图像"""
        pass

class PhysicsEngineInterface(ABC):
    """物理引擎接口"""
    
    @abstractmethod
    def trace_ray(self, initial_position: np.ndarray, initial_direction: np.ndarray, 
                  black_hole: BlackHoleInterface) -> Dict[str, Any]:
        """追踪光线"""
        pass
    
    @abstractmethod
    def calculate_deflection_angle(self, impact_parameter: float, 
                                  black_hole: BlackHoleInterface) -> float:
        """计算偏折角"""
        pass
```

## 添加新物理模型

### 新建黑洞类型

```python
class KerrBlackHole(BlackHoleInterface):
    """克尔黑洞 (旋转黑洞) 模型"""
    
    def __init__(self, mass: float, spin_parameter: float):
        """
        初始化克尔黑洞
        
        Args:
            mass: 黑洞质量 (太阳质量单位)
            spin_parameter: 自旋参数 a/M (0-1之间)
        """
        self.mass = mass
        self.spin = spin_parameter
        self.a = spin_parameter * mass
        self._validate_parameters()
    
    def _validate_parameters(self):
        """验证参数有效性"""
        if self.mass <= 0:
            raise ValueError("质量必须为正数")
        if not 0 <= self.spin <= 1:
            raise ValueError("自旋参数必须在0-1之间")
        if self.spin > 0.998:  # 极值黑洞
            print("警告: 接近极值黑洞，可能存在数值问题")
    
    def get_mass(self) -> float:
        return self.mass
    
    def get_horizon_radius(self) -> float:
        """计算外事件视界半径"""
        return self.mass + np.sqrt(self.mass**2 - self.a**2)
    
    def get_photon_sphere_radius(self) -> float:
        """计算光子球半径"""
        # 简化的光子球计算
        r_ph = 1.5 * self.mass * (1 + 0.5 * self.spin)
        return r_ph
    
    def calculate_geodesic(self, initial_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """计算克尔黑洞测地线"""
        position = np.array(initial_conditions['position'])
        direction = np.array(initial_conditions['direction'])
        
        # 使用Kerr度规计算测地线
        trajectory = self._integrate_kerr_geodesic(position, direction)
        
        return {
            'positions': trajectory,
            'deflection_angle': self._calculate_deflection(trajectory),
            'orbit_type': self._classify_orbit(trajectory)
        }
    
    def _integrate_kerr_geodesic(self, position: np.ndarray, direction: np.ndarray) -> List[np.ndarray]:
        """积分Kerr度规下的测地线"""
        # 实现Kerr测地线积分
        # 这里使用简化的实现
        trajectory = [position]
        current_pos = position.copy()
        current_dir = direction.copy()
        
        # 简化的积分步骤
        for _ in range(1000):
            # 计算Kerr度规下的加速度
            acceleration = self._calculate_kerr_acceleration(current_pos, current_dir)
            
            # 更新位置和方向
            current_dir += 0.01 * acceleration
            current_dir /= np.linalg.norm(current_dir)
            current_pos += 0.01 * current_dir
            
            # 检查边界条件
            r = np.linalg.norm(current_pos)
            if r > 50 or r < self.get_horizon_radius() * 0.9:
                break
            
            trajectory.append(current_pos.copy())
        
        return trajectory
    
    def _calculate_kerr_acceleration(self, position: np.ndarray, direction: np.ndarray) -> np.ndarray:
        """计算Kerr度规下的加速度"""
        # 简化的Kerr加速度计算
        r = np.linalg.norm(position)
        if r == 0:
            return np.zeros(3)
        
        # 基本引力加速度
        basic_accel = -self.mass * position / r**3
        
        # 自旋引起的参考系拖拽效应
        spin_accel = np.zeros(3)
        if self.spin > 0:
            # 简化的拖拽效应
            angular_velocity = self.a / r**3
            spin_direction = np.array([0, 0, 1])  # 假设自旋沿z轴
            spin_accel = 2 * angular_velocity * np.cross(spin_direction, direction)
        
        return basic_accel + spin_accel
    
    def _calculate_deflection(self, trajectory: List[np.ndarray]) -> float:
        """计算偏折角"""
        if len(trajectory) < 2:
            return 0.0
        
        initial_dir = trajectory[1] - trajectory[0]
        final_dir = trajectory[-1] - trajectory[-2]
        
        # 计算角度
        cos_angle = np.dot(initial_dir, final_dir) / (
            np.linalg.norm(initial_dir) * np.linalg.norm(final_dir)
        )
        
        return np.arccos(np.clip(cos_angle, -1, 1))
    
    def _classify_orbit(self, trajectory: List[np.ndarray]) -> str:
        """分类轨道类型"""
        if not trajectory:
            return "UNKNOWN"
        
        min_radius = min(np.linalg.norm(pos) for pos in trajectory)
        horizon_radius = self.get_horizon_radius()
        
        if min_radius < horizon_radius:
            return "CAPTURED"
        elif min_radius < 1.5 * self.get_photon_sphere_radius():
            return "STRONG_DEFLECTION"
        else:
            return "WEAK_DEFLECTION"

# 注册新模型
class BlackHoleModelRegistry:
    """黑洞模型注册表"""
    
    _models = {}
    
    @classmethod
    def register(cls, name: str, model_class: type):
        """注册模型"""
        cls._models[name] = model_class
    
    @classmethod
    def create_model(cls, name: str, **kwargs) -> BlackHoleInterface:
        """创建模型实例"""
        if name not in cls._models:
            raise ValueError(f"未知模型: {name}")
        
        return cls._models[name](**kwargs)
    
    @classmethod
    def list_models(cls) -> List[str]:
        """列出可用模型"""
        return list(cls._models.keys())

# 注册克尔黑洞模型
BlackHoleModelRegistry.register('kerr', KerrBlackHole)

# 使用示例
kerr_bh = BlackHoleModelRegistry.create_model('kerr', 
                                              mass=6.5e9, 
                                              spin_parameter=0.9)
print(f"克尔黑洞视界半径: {kerr_bh.get_horizon_radius():.2e} m")
```

### 新建物理引擎

```python
class RelativisticRayTracer:
    """相对论光线追踪引擎"""
    
    def __init__(self, integration_method: str = 'RK4'):
        """
        初始化光线追踪器
        
        Args:
            integration_method: 积分方法 ('Euler', 'RK4', 'RK45', 'Leapfrog')
        """
        self.integration_method = integration_method
        self.step_size = 1e-3
        self.tolerance = 1e-6
        self.max_steps = 10000
    
    def trace_ray(self, initial_position: np.ndarray, initial_direction: np.ndarray,
                  black_hole: BlackHoleInterface, 
                  save_trajectory: bool = True) -> Dict[str, Any]:
        """
        追踪光线轨迹
        
        Args:
            initial_position: 初始位置
            initial_direction: 初始方向 (单位向量)
            black_hole: 黑洞模型
            save_trajectory: 是否保存完整轨迹
            
        Returns:
            包含轨迹信息的字典
        """
        # 验证输入
        self._validate_input(initial_position, initial_direction, black_hole)
        
        # 初始化轨迹
        trajectory = {
            'positions': [initial_position.copy()] if save_trajectory else [],
            'directions': [initial_direction.copy()],
            'affine_parameters': [0.0],
            'ray_type': 'UNKNOWN',
            'deflection_angle': 0.0,
            'impact_parameter': 0.0,
            'num_orbits': 0
        }
        
        # 设置积分器
        integrator = self._create_integrator(black_hole)
        
        # 积分循环
        current_pos = initial_position.copy()
        current_dir = initial_direction.copy()
        lambda_param = 0.0
        
        for step in range(self.max_steps):
            # 计算下一个点
            next_pos, next_dir, next_lambda = integrator.step(
                current_pos, current_dir, lambda_param
            )
            
            # 检查终止条件
            if self._should_terminate(current_pos, next_pos, black_hole):
                trajectory['ray_type'] = self._classify_ray(current_pos, black_hole)
                break
            
            # 更新轨迹
            if save_trajectory:
                trajectory['positions'].append(next_pos.copy())
            trajectory['directions'].append(next_dir.copy())
            trajectory['affine_parameters'].append(next_lambda)
            
            # 更新当前位置
            current_pos = next_pos
            current_dir = next_dir
            lambda_param = next_lambda
        
        # 计算最终结果
        trajectory['deflection_angle'] = self._calculate_deflection_angle(
            initial_direction, current_dir
        )
        trajectory['impact_parameter'] = self._calculate_impact_parameter(
            initial_position, initial_direction, black_hole
        )
        trajectory['num_orbits'] = self._count_orbits(trajectory['positions'])
        
        return trajectory
    
    def _validate_input(self, position: np.ndarray, direction: np.ndarray, 
                       black_hole: BlackHoleInterface):
        """验证输入参数"""
        if not isinstance(position, np.ndarray) or position.shape != (3,):
            raise ValueError("初始位置必须是3维numpy数组")
        
        if not isinstance(direction, np.ndarray) or direction.shape != (3,):
            raise ValueError("初始方向必须是3维numpy数组")
        
        if np.linalg.norm(direction) == 0:
            raise ValueError("初始方向不能为零向量")
        
        if np.linalg.norm(position) <= black_hole.get_horizon_radius():
            raise ValueError("初始位置不能在事件视界内")
    
    def _create_integrator(self, black_hole: BlackHoleInterface):
        """创建数值积分器"""
        if self.integration_method == 'Euler':
            return EulerIntegrator(black_hole, self.step_size)
        elif self.integration_method == 'RK4':
            return RK4Integrator(black_hole, self.step_size)
        elif self.integration_method == 'RK45':
            return RK45Integrator(black_hole, self.tolerance)
        elif self.integration_method == 'Leapfrog':
            return LeapfrogIntegrator(black_hole, self.step_size)
        else:
            raise ValueError(f"未知积分方法: {self.integration_method}")
    
    def _should_terminate(self, current_pos: np.ndarray, next_pos: np.ndarray,
                         black_hole: BlackHoleInterface) -> bool:
        """判断是否应该终止积分"""
        r_current = np.linalg.norm(current_pos)
        r_next = np.linalg.norm(next_pos)
        horizon = black_hole.get_horizon_radius()
        
        # 进入事件视界
        if r_next <= horizon:
            return True
        
        # 逃逸到无穷远
        if r_next > 100 * horizon:
            return True
        
        # 计算步长过大
        step_size = np.linalg.norm(next_pos - current_pos)
        if step_size > 0.1 * r_current:
            return True
        
        return False
    
    def _classify_ray(self, final_position: np.ndarray, 
                     black_hole: BlackHoleInterface) -> str:
        """分类光线类型"""
        r_final = np.linalg.norm(final_position)
        horizon = black_hole.get_horizon_radius()
        photon_sphere = black_hole.get_photon_sphere_radius()
        
        if r_final <= horizon:
            return "CAPTURED"
        elif r_final <= photon_sphere * 1.1:
            return "STRONG_DEFLECTION"
        else:
            return "WEAK_DEFLECTION"
    
    def _calculate_deflection_angle(self, initial_dir: np.ndarray, 
                                  final_dir: np.ndarray) -> float:
        """计算偏折角"""
        initial_dir_norm = initial_dir / np.linalg.norm(initial_dir)
        final_dir_norm = final_dir / np.linalg.norm(final_dir)
        
        cos_angle = np.dot(initial_dir_norm, final_dir_norm)
        cos_angle = np.clip(cos_angle, -1, 1)
        
        return np.arccos(cos_angle)
    
    def _calculate_impact_parameter(self, initial_position: np.ndarray,
                                  initial_direction: np.ndarray,
                                  black_hole: BlackHoleInterface) -> float:
        """计算冲击参数"""
        r0 = np.linalg.norm(initial_position)
        b = r0 * np.linalg.norm(initial_direction) * np.sin(
            np.arccos(np.dot(initial_position, initial_direction) / r0)
        )
        return b
    
    def _count_orbits(self, positions: List[np.ndarray]) -> int:
        """计算轨道圈数"""
        if len(positions) < 2:
            return 0
        
        # 计算方位角变化
        angles = [np.arctan2(pos[1], pos[0]) for pos in positions]
        
        # 计算总角度变化
        total_angle = 0
        for i in range(1, len(angles)):
            delta = angles[i] - angles[i-1]
            # 处理角度跳跃
            if delta > np.pi:
                delta -= 2*np.pi
            elif delta < -np.pi:
                delta += 2*np.pi
            total_angle += delta
        
        return int(total_angle / (2*np.pi))

# 积分器基类
class GeodesicIntegrator(ABC):
    """测地线积分器基类"""
    
    def __init__(self, black_hole: BlackHoleInterface, step_size: float):
        self.black_hole = black_hole
        self.step_size = step_size
    
    @abstractmethod
    def step(self, position: np.ndarray, direction: np.ndarray, 
            lambda_param: float) -> tuple:
        """执行一步积分"""
        pass
    
    def _calculate_acceleration(self, position: np.ndarray, direction: np.ndarray) -> np.ndarray:
        """计算测地线加速度"""
        # 这里需要根据具体度规实现
        r = np.linalg.norm(position)
        if r == 0:
            return np.zeros(3)
        
        # 史瓦西黑洞的加速度 (简化)
        mass = self.black_hole.get_mass()
        return -mass * position / r**3

# 具体积分器实现
class RK4Integrator(GeodesicIntegrator):
    """四阶龙格-库塔积分器"""
    
    def step(self, position: np.ndarray, direction: np.ndarray, 
            lambda_param: float) -> tuple:
        """执行一步RK4积分"""
        k1_pos = direction
        k1_vel = self._calculate_acceleration(position, direction)
        
        pos_temp = position + 0.5 * self.step_size * k1_pos
        vel_temp = direction + 0.5 * self.step_size * k1_vel
        
        k2_pos = vel_temp
        k2_vel = self._calculate_acceleration(pos_temp, vel_temp)
        
        pos_temp = position + 0.5 * self.step_size * k2_pos
        vel_temp = direction + 0.5 * self.step_size * k2_vel
        
        k3_pos = vel_temp
        k3_vel = self._calculate_acceleration(pos_temp, vel_temp)
        
        pos_temp = position + self.step_size * k3_pos
        vel_temp = direction + self.step_size * k3_vel
        
        k4_pos = vel_temp
        k4_vel = self._calculate_acceleration(pos_temp, vel_temp)
        
        # RK4公式
        new_position = position + (self.step_size / 6) * (
            k1_pos + 2*k2_pos + 2*k3_pos + k4_pos
        )
        new_direction = direction + (self.step_size / 6) * (
            k1_vel + 2*k2_vel + 2*k3_vel + k4_vel
        )
        new_lambda = lambda_param + self.step_size
        
        # 重新归一化方向
        new_direction = new_direction / np.linalg.norm(new_direction)
        
        return new_position, new_direction, new_lambda

# 使用新的光线追踪引擎
tracer = RelativisticRayTracer(integration_method='RK4')
trajectory = tracer.trace_ray(
    initial_position=np.array([0, -20, 0]),
    initial_direction=np.array([0, 1, 0]),
    black_hole=kerr_bh
)

print(f"光线类型: {trajectory['ray_type']}")
print(f"偏折角: {np.degrees(trajectory['deflection_angle']):.2f} 度")
print(f"轨道圈数: {trajectory['num_orbits']}")
```

## 扩展可视化系统

### 自定义渲染器

```python
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from matplotlib.colors import LightSource

class AdvancedBlackHoleRenderer(RendererInterface):
    """高级黑洞渲染器"""
    
    def __init__(self, figure_size=(12, 8), dpi=150):
        self.figure_size = figure_size
        self.dpi = dpi
        self.color_schemes = {
            'default': plt.cm.plasma,
            'scientific': plt.cm.viridis,
            'temperature': plt.cm.hot,
            'distance': plt.cm.coolwarm
        }
        self.current_scheme = 'default'
        
    def render(self, black_hole: BlackHoleInterface, 
               ray_trajectories: List[Dict[str, Any]] = None,
               show_animation: bool = False) -> Any:
        """
        渲染黑洞和光线轨迹
        
        Args:
            black_hole: 黑洞模型
            ray_trajectories: 光线轨迹列表
            show_animation: 是否显示动画
        """
        fig = plt.figure(figsize=self.figure_size, dpi=self.dpi)
        
        if show_animation:
            return self._create_animation(fig, black_hole, ray_trajectories)
        else:
            return self._create_static_render(fig, black_hole, ray_trajectories)
    
    def _create_static_render(self, fig: plt.Figure, 
                            black_hole: BlackHoleInterface,
                            ray_trajectories: List[Dict[str, Any]] = None) -> plt.Figure:
        """创建静态渲染"""
        # 创建多个子图
        gs = fig.add_gridspec(2, 2, height_ratios=[2, 1], width_ratios=[2, 1])
        
        # 主视角 (3D)
        ax1 = fig.add_subplot(gs[0, 0], projection='3d')
        self._render_black_hole_3d(ax1, black_hole)
        self._render_light_rays_3d(ax1, ray_trajectories)
        ax1.set_title('3D 视图')
        
        # 侧视图 (2D)
        ax2 = fig.add_subplot(gs[0, 1])
        self._render_black_hole_2d(ax2, black_hole, view='side')
        self._render_light_rays_2d(ax2, ray_trajectories, view='side')
        ax2.set_title('侧视图')
        
        # 俯视图 (2D)
        ax3 = fig.add_subplot(gs[1, 0])
        self._render_black_hole_2d(ax3, black_hole, view='top')
        self._render_light_rays_2d(ax3, ray_trajectories, view='top')
        ax3.set_title('俯视图')
        
        # 参数信息
        ax4 = fig.add_subplot(gs[1, 1])
        self._render_info_panel(ax4, black_hole, ray_trajectories)
        
        plt.tight_layout()
        return fig
    
    def _render_black_hole_3d(self, ax: Axes3D, black_hole: BlackHoleInterface):
        """渲染3D黑洞"""
        horizon_r = black_hole.get_horizon_radius()
        photon_sphere_r = black_hole.get_photon_sphere_radius()
        
        # 事件视界 (黑色球体)
        u = np.linspace(0, 2 * np.pi, 20)
        v = np.linspace(0, np.pi, 20)
        x_horizon = horizon_r * np.outer(np.cos(u), np.sin(v))
        y_horizon = horizon_r * np.outer(np.sin(u), np.sin(v))
        z_horizon = horizon_r * np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax.plot_surface(x_horizon, y_horizon, z_horizon, 
                       color='black', alpha=0.8)
        
        # 光子球 (半透明环)
        if photon_sphere_r > horizon_r:
            phi = np.linspace(0, 2*np.pi, 50)
            x_photon = photon_sphere_r * np.cos(phi)
            y_photon = photon_sphere_r * np.sin(phi)
            z_photon = np.zeros_like(x_photon)
            
            ax.plot(x_photon, y_photon, z_photon, 'r--', linewidth=2, 
                   label='光子球', alpha=0.7)
        
        # 设置坐标轴
        max_r = photon_sphere_r * 1.5 if photon_sphere_r > horizon_r else horizon_r * 2
        ax.set_xlim([-max_r, max_r])
        ax.set_ylim([-max_r, max_r])
        ax.set_zlim([-max_r, max_r])
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        
        # 设置视角
        ax.view_init(elev=30, azim=45)
        
        ax.legend()
    
    def _render_light_rays_3d(self, ax: Axes3D, ray_trajectories: List[Dict[str, Any]]):
        """渲染3D光线轨迹"""
        if not ray_trajectories:
            return
        
        color_map = self.color_schemes[self.current_scheme]
        
        for i, trajectory in enumerate(ray_trajectories):
            if 'positions' not in trajectory or len(trajectory['positions']) < 2:
                continue
            
            positions = np.array(trajectory['positions'])
            ray_type = trajectory.get('ray_type', 'UNKNOWN')
            
            # 根据光线类型选择颜色
            if ray_type == 'CAPTURED':
                color = 'red'
                alpha = 0.8
                linewidth = 2
            elif ray_type == 'STRONG_DEFLECTION':
                color = 'orange'
                alpha = 0.7
                linewidth = 1.5
            else:
                color = 'blue'
                alpha = 0.5
                linewidth = 1
            
            # 绘制轨迹
            ax.plot(positions[:, 0], positions[:, 1], positions[:, 2],
                   color=color, alpha=alpha, linewidth=linewidth)
            
            # 标记起点和终点
            if len(positions) > 0:
                ax.scatter(positions[0, 0], positions[0, 1], positions[0, 2],
                          color='green', s=50, marker='o', label='起点' if i == 0 else "")
                ax.scatter(positions[-1, 0], positions[-1, 1], positions[-1, 2],
                          color='purple', s=50, marker='s', label='终点' if i == 0 else "")
    
    def _render_black_hole_2d(self, ax: plt.Axes, black_hole: BlackHoleInterface, view='top'):
        """渲染2D黑洞视图"""
        horizon_r = black_hole.get_horizon_radius()
        photon_sphere_r = black_hole.get_photon_sphere_radius()
        
        # 选择投影平面
        if view == 'top':
            # 俯视图 (xy平面)
            circle = plt.Circle((0, 0), horizon_r, color='black', alpha=0.8)
            ax.add_patch(circle)
            
            if photon_sphere_r > horizon_r:
                photon_circle = plt.Circle((0, 0), photon_sphere_r, 
                                         fill=False, color='red', 
                                         linestyle='--', linewidth=2)
                ax.add_patch(photon_circle)
        
        elif view == 'side':
            # 侧视图 (xz平面)
            circle = plt.Circle((0, 0), horizon_r, color='black', alpha=0.8)
            ax.add_patch(circle)
        
        # 设置坐标轴
        max_r = photon_sphere_r * 1.2 if photon_sphere_r > horizon_r else horizon_r * 1.5
        ax.set_xlim([-max_r, max_r])
        ax.set_ylim([-max_r, max_r])
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
    
    def _render_light_rays_2d(self, ax: plt.Axes, ray_trajectories: List[Dict[str, Any]], 
                             view='top'):
        """渲染2D光线轨迹"""
        if not ray_trajectories:
            return
        
        for trajectory in ray_trajectories:
            if 'positions' not in trajectory or len(trajectory['positions']) < 2:
                continue
            
            positions = np.array(trajectory['positions'])
            ray_type = trajectory.get('ray_type', 'UNKNOWN')
            
            # 投影到2D
            if view == 'top':
                x = positions[:, 0]
                y = positions[:, 1]
            elif view == 'side':
                x = positions[:, 0]
                y = positions[:, 2]
            
            # 根据类型选择样式
            if ray_type == 'CAPTURED':
                color = 'red'
                alpha = 0.8
            elif ray_type == 'STRONG_DEFLECTION':
                color = 'orange'
                alpha = 0.7
            else:
                color = 'blue'
                alpha = 0.5
            
            ax.plot(x, y, color=color, alpha=alpha, linewidth=1)
    
    def _render_info_panel(self, ax: plt.Axes, black_hole: BlackHoleInterface,
                          ray_trajectories: List[Dict[str, Any]]):
        """渲染信息面板"""
        ax.axis('off')
        
        # 黑洞信息
        info_text = f"""黑洞参数:
质量: {black_hole.get_mass():.2e} M☉
视界半径: {black_hole.get_horizon_radius():.2e} m
光子球: {black_hole.get_photon_sphere_radius():.2e} m"""
        
        # 光线统计
        if ray_trajectories:
            ray_types = [traj.get('ray_type', 'UNKNOWN') for traj in ray_trajectories]
            captured = ray_types.count('CAPTURED')
            strong_def = ray_types.count('STRONG_DEFLECTION')
            weak_def = ray_types.count('WEAK_DEFLECTION')
            
            info_text += f"""
            
光线统计:
总光线: {len(ray_trajectories)}
捕获: {captured}
强偏折: {strong_def}
弱偏折: {weak_def}"""
        
        ax.text(0.05, 0.95, info_text, transform=ax.transAxes, 
               fontsize=10, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))
    
    def _create_animation(self, fig: plt.Figure, black_hole: BlackHoleInterface,
                         ray_trajectories: List[Dict[str, Any]] = None) -> animation.FuncAnimation:
        """创建旋转动画"""
        ax = fig.add_subplot(111, projection='3d')
        
        def animate(frame):
            ax.clear()
            
            # 渲染黑洞
            self._render_black_hole_3d(ax, black_hole)
            self._render_light_rays_3d(ax, ray_trajectories)
            
            # 旋转视角
            azim = frame * 2
            ax.view_init(elev=30, azim=azim)
            
            return []
        
        # 创建动画
        anim = animation.FuncAnimation(fig, animate, frames=180, 
                                     interval=50, blit=False)
        
        return anim
    
    def export(self, format: str, filename: str) -> bool:
        """导出图像"""
        try:
            if format.lower() in ['png', 'jpg', 'jpeg']:
                plt.savefig(filename, dpi=self.dpi, bbox_inches='tight')
            elif format.lower() == 'pdf':
                plt.savefig(filename, format='pdf', bbox_inches='tight')
            elif format.lower() == 'svg':
                plt.savefig(filename, format='svg', bbox_inches='tight')
            elif format.lower() == 'gif':
                # 需要先创建动画
                raise NotImplementedError("GIF导出需要动画对象")
            else:
                raise ValueError(f"不支持的格式: {format}")
            
            print(f"图像已保存到: {filename}")
            return True
            
        except Exception as e:
            print(f"导出失败: {e}")
            return False
    
    def set_color_scheme(self, scheme: str):
        """设置颜色方案"""
        if scheme in self.color_schemes:
            self.current_scheme = scheme
        else:
            raise ValueError(f"未知颜色方案: {scheme}")

# 使用高级渲染器
renderer = AdvancedBlackHoleRenderer(figure_size=(16, 12), dpi=200)
renderer.set_color_scheme('scientific')

fig = renderer.render(kerr_bh, ray_trajectories)
renderer.export('png', 'kerr_blackhole_render.png')
```

## Python-C++集成

### C++扩展模块

```cpp
// blackhole_tracer.hpp
#ifndef BLACKHOLE_TRACER_HPP
#define BLACKHOLE_TRACER_HPP

#include <vector>
#include <array>
#include <memory>
#include <cmath>

namespace BlackHoleTracer {

// 向量类型定义
using Vec3 = std::array<double, 3>;
using RayPoint = struct {
    Vec3 position;
    Vec3 direction;
    double affine_parameter;
};

// 光线类型枚举
enum class RayType {
    WEAK_DEFLECTION,
    STRONG_DEFLECTION,
    CAPTURED,
    ESCAPED
};

// 黑洞类
class BlackHole {
public:
    BlackHole(double mass) : mass_(mass) {
        schwarzschild_radius_ = 2.0 * mass_;  // 几何单位
        photon_sphere_radius_ = 3.0 * mass_;
    }
    
    double get_mass() const { return mass_; }
    double get_schwarzschild_radius() const { return schwarzschild_radius_; }
    double get_photon_sphere_radius() const { return photon_sphere_radius_; }
    
private:
    double mass_;
    double schwarzschild_radius_;
    double photon_sphere_radius_;
};

// 积分参数结构
struct IntegrationParams {
    double step_size = 1e-3;
    int max_steps = 10000;
    double escape_radius = 50.0;
    double tolerance = 1e-6;
};

// 轨迹类
class RayTrajectory {
public:
    std::vector<RayPoint> points;
    RayType type;
    double deflection_angle = 0.0;
    double impact_parameter = 0.0;
    
    void clear() {
        points.clear();
        type = RayType::ESCAPED;
        deflection_angle = 0.0;
        impact_parameter = 0.0;
    }
};

// 光线追踪器类
class RayTracker {
public:
    explicit RayTracker(const BlackHole& black_hole);
    
    // 设置积分参数
    void set_integration_params(const IntegrationParams& params);
    
    // 追踪单条光线
    RayTrajectory trace_ray(const Vec3& initial_position, const Vec3& initial_direction);
    
    // 批量追踪
    std::vector<RayTrajectory> trace_rays_batch(const std::vector<std::pair<Vec3, Vec3>>& ray_data);
    
    // 导出功能
    void export_to_vtk(const std::string& filename, const RayTrajectory& trajectory);
    void export_to_csv(const std::string& filename, const RayTrajectory& trajectory);
    void export_to_json(const std::string& filename, const std::vector<RayTrajectory>& trajectories);
    
    // 统计信息
    void print_statistics(const std::vector<RayTrajectory>& trajectories);
    
private:
    BlackHole black_hole_;
    IntegrationParams params_;
    
    // 内部计算函数
    Vec3 calculate_acceleration(const Vec3& position, const Vec3& direction);
    bool should_terminate(const Vec3& position);
    RayType classify_ray(const RayTrajectory& trajectory);
    double calculate_deflection_angle(const Vec3& initial_direction, const Vec3& final_direction);
    
    // 数值积分方法
    std::tuple<Vec3, Vec3, double> rk4_step(const Vec3& position, const Vec3& direction, double lambda);
    
    // 工具函数
    static double norm(const Vec3& v);
    static Vec3 normalize(const Vec3& v);
    static Vec3 add(const Vec3& a, const Vec3& b);
    static Vec3 sub(const Vec3& a, const Vec3& b);
    static Vec3 scale(const Vec3& v, double s);
};

} // namespace BlackHoleTracer

#endif // BLACKHOLE_TRACER_HPP
```

```cpp
// blackhole_tracer.cpp
#include "blackhole_tracer.hpp"
#include <fstream>
#include <sstream>
#include <iomanip>
#include <algorithm>

namespace BlackHoleTracer {

// RayTracker实现
RayTracker::RayTracker(const BlackHole& black_hole) 
    : black_hole_(black_hole) {}

void RayTracker::set_integration_params(const IntegrationParams& params) {
    params_ = params;
}

RayTrajectory RayTracker::trace_ray(const Vec3& initial_position, const Vec3& initial_direction) {
    RayTrajectory trajectory;
    trajectory.clear();
    
    Vec3 position = initial_position;
    Vec3 direction = normalize(initial_direction);
    double lambda = 0.0;
    
    // 初始点
    RayPoint initial_point{position, direction, lambda};
    trajectory.points.push_back(initial_point);
    
    // 主积分循环
    for (int step = 0; step < params_.max_steps; ++step) {
        // 计算下一步
        auto [new_position, new_direction, new_lambda] = rk4_step(position, direction, lambda);
        
        // 检查终止条件
        if (should_terminate(new_position)) {
            break;
        }
        
        // 添加新点
        RayPoint new_point{new_position, new_direction, new_lambda};
        trajectory.points.push_back(new_point);
        
        // 更新状态
        position = new_position;
        direction = new_direction;
        lambda = new_lambda;
    }
    
    // 分类光线类型
    trajectory.type = classify_ray(trajectory);
    
    // 计算偏折角
    if (trajectory.points.size() >= 2) {
        const Vec3& initial_dir = trajectory.points[0].direction;
        const Vec3& final_dir = trajectory.points.back().direction;
        trajectory.deflection_angle = calculate_deflection_angle(initial_dir, final_dir);
        
        // 计算冲击参数
        double r0 = norm(initial_position);
        trajectory.impact_parameter = r0 * norm(sub(initial_direction, 
            scale(normalize(initial_position), 
                  dot(initial_direction, normalize(initial_position)))));
    }
    
    return trajectory;
}

std::vector<RayTrajectory> RayTracker::trace_rays_batch(
    const std::vector<std::pair<Vec3, Vec3>>& ray_data) {
    
    std::vector<RayTrajectory> trajectories;
    trajectories.reserve(ray_data.size());
    
    for (const auto& [position, direction] : ray_data) {
        auto trajectory = trace_ray(position, direction);
        trajectories.push_back(std::move(trajectory));
    }
    
    return trajectories;
}

Vec3 RayTracker::calculate_acceleration(const Vec3& position, const Vec3& direction) {
    double r = norm(position);
    if (r < black_hole_.get_schwarzschild_radius()) {
        return {0, 0, 0};  // 进入事件视界，停止计算
    }
    
    // 简化的牛顿引力 (实际应该用广义相对论)
    double r3 = r * r * r;
    Vec3 accel = scale(position, -black_hole_.get_mass() / r3);
    
    return accel;
}

bool RayTracker::should_terminate(const Vec3& position) {
    double r = norm(position);
    
    // 进入事件视界
    if (r <= black_hole_.get_schwarzschild_radius()) {
        return true;
    }
    
    // 逃逸到无穷远
    if (r >= params_.escape_radius) {
        return true;
    }
    
    return false;
}

RayType RayTracker::classify_ray(const RayTrajectory& trajectory) {
    if (trajectory.points.empty()) {
        return RayType::ESCAPED;
    }
    
    double min_radius = std::numeric_limits<double>::max();
    for (const auto& point : trajectory.points) {
        double r = norm(point.position);
        min_radius = std::min(min_radius, r);
    }
    
    double horizon = black_hole_.get_schwarzschild_radius();
    double photon_sphere = black_hole_.get_photon_sphere_radius();
    
    if (min_radius <= horizon) {
        return RayType::CAPTURED;
    } else if (min_radius <= photon_sphere * 1.1) {
        return RayType::STRONG_DEFLECTION;
    } else {
        return RayType::WEAK_DEFLECTION;
    }
}

std::tuple<Vec3, Vec3, double> RayTracker::rk4_step(const Vec3& position, const Vec3& direction, double lambda) {
    Vec3 k1_pos = direction;
    Vec3 k1_vel = calculate_acceleration(position, direction);
    
    Vec3 pos_temp = add(position, scale(k1_pos, params_.step_size / 2.0));
    Vec3 vel_temp = add(direction, scale(k1_vel, params_.step_size / 2.0));
    Vec3 k2_pos = vel_temp;
    Vec3 k2_vel = calculate_acceleration(pos_temp, vel_temp);
    
    pos_temp = add(position, scale(k2_pos, params_.step_size / 2.0));
    vel_temp = add(direction, scale(k2_vel, params_.step_size / 2.0));
    Vec3 k3_pos = vel_temp;
    Vec3 k3_vel = calculate_acceleration(pos_temp, vel_temp);
    
    pos_temp = add(position, scale(k3_pos, params_.step_size));
    vel_temp = add(direction, scale(k3_vel, params_.step_size));
    Vec3 k4_pos = vel_temp;
    Vec3 k4_vel = calculate_acceleration(pos_temp, vel_temp);
    
    // RK4公式
    Vec3 new_position = add(position, scale(add(add(k1_pos, 
                                                   scale(add(k2_pos, k3_pos), 2.0)), 
                                               k4_pos), params_.step_size / 6.0));
    
    Vec3 new_direction = add(direction, scale(add(add(k1_vel, 
                                                     scale(add(k2_vel, k3_vel), 2.0)), 
                                                 k4_vel), params_.step_size / 6.0));
    
    new_direction = normalize(new_direction);
    double new_lambda = lambda + params_.step_size;
    
    return {new_position, new_direction, new_lambda};
}

// 工具函数实现
double RayTracker::norm(const Vec3& v) {
    return std::sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2]);
}

Vec3 RayTracker::normalize(const Vec3& v) {
    double n = norm(v);
    if (n > 0) {
        return {v[0]/n, v[1]/n, v[2]/n};
    }
    return {0, 0, 0};
}

Vec3 RayTracker::add(const Vec3& a, const Vec3& b) {
    return {a[0] + b[0], a[1] + b[1], a[2] + b[2]};
}

Vec3 RayTracker::sub(const Vec3& a, const Vec3& b) {
    return {a[0] - b[0], a[1] - b[1], a[2] - b[2]};
}

Vec3 RayTracker::scale(const Vec3& v, double s) {
    return {v[0]*s, v[1]*s, v[2]*s};
}

void RayTracker::export_to_vtk(const std::string& filename, const RayTrajectory& trajectory) {
    std::ofstream file(filename);
    if (!file.is_open()) {
        return;
    }
    
    file << "# vtk DataFile Version 3.0\n";
    file << "Black hole ray trajectory\n";
    file << "ASCII\n";
    file << "DATASET POLYDATA\n";
    file << "POINTS " << trajectory.points.size() << " double\n";
    
    for (const auto& point : trajectory.points) {
        file << point.position[0] << " " << point.position[1] << " " << point.position[2] << "\n";
    }
    
    if (trajectory.points.size() > 1) {
        file << "LINES 1 " << (trajectory.points.size() + 1) << "\n";
        file << trajectory.points.size() << " ";
        for (size_t i = 0; i < trajectory.points.size(); ++i) {
            file << i << " ";
        }
        file << "\n";
    }
    
    file.close();
}

void RayTracker::export_to_csv(const std::string& filename, const RayTrajectory& trajectory) {
    std::ofstream file(filename);
    if (!file.is_open()) {
        return;
    }
    
    // 写入头部
    file << "lambda,x,y,z,vx,vy,vz\n";
    
    // 写入数据
    for (const auto& point : trajectory.points) {
        file << std::fixed << std::setprecision(6);
        file << point.affine_parameter << ","
             << point.position[0] << "," << point.position[1] << "," << point.position[2] << ","
             << point.direction[0] << "," << point.direction[1] << "," << point.direction[2] << "\n";
    }
    
    file.close();
}

void RayTracker::print_statistics(const std::vector<RayTrajectory>& trajectories) {
    std::cout << "=== 光线轨迹统计信息 ===\n";
    std::cout << "总光线数量: " << trajectories.size() << "\n\n";
    
    // 统计各类型光线
    int weak_count = 0, strong_count = 0, captured_count = 0, escaped_count = 0;
    double total_deflection = 0.0;
    
    for (const auto& traj : trajectories) {
        switch (traj.type) {
            case RayType::WEAK_DEFLECTION:
                weak_count++;
                break;
            case RayType::STRONG_DEFLECTION:
                strong_count++;
                break;
            case RayType::CAPTURED:
                captured_count++;
                break;
            case RayType::ESCAPED:
                escaped_count++;
                break;
        }
        total_deflection += traj.deflection_angle;
    }
    
    std::cout << "光线类型分布:\n";
    std::cout << "弱偏转: " << weak_count << "\n";
    std::cout << "强偏转: " << strong_count << "\n";
    std::cout << "捕获: " << captured_count << "\n";
    std::cout << "逃逸: " << escaped_count << "\n\n";
    
    if (!trajectories.empty()) {
        std::cout << "平均偏折角: " << (total_deflection * 180.0 / M_PI / trajectories.size()) << " 度\n";
    }
    
    std::cout << "\n黑洞参数:\n";
    std::cout << "质量: " << black_hole_.get_mass() << "\n";
    std::cout << "史瓦西半径: " << black_hole_.get_schwarzschild_radius() << "\n";
    std::cout << "光子球半径: " << black_hole_.get_photon_sphere_radius() << "\n";
}

} // namespace BlackHoleTracer
```

### Python接口

```python
# cpp_interface.py
import ctypes
import numpy as np
import os
from typing import List, Dict, Any, Tuple

class CppRayTracer:
    """C++光线追踪器Python接口"""
    
    def __init__(self, library_path: str = None):
        """
        初始化C++光线追踪器
        
        Args:
            library_path: C++共享库路径
        """
        if library_path is None:
            # 尝试自动查找库文件
            library_path = self._find_library()
        
        self.lib = ctypes.CDLL(library_path)
        self._setup_function_signatures()
        
        # 创建黑洞实例 (使用默认参数)
        self.black_hole = None
        self._create_black_hole(1.0)  # 默认1太阳质量
    
    def _find_library(self) -> str:
        """自动查找C++库文件"""
        import platform
        system = platform.system()
        
        lib_name = "libblackhole_tracer.so"  # Linux
        if system == "Darwin":  # macOS
            lib_name = "libblackhole_tracer.dylib"
        elif system == "Windows":
            lib_name = "blackhole_tracer.dll"
        
        # 尝试在不同位置查找
        search_paths = [
            "./ray_tracker/build",
            "../ray_tracker/build", 
            "./cpp/blackhole",
            "../cpp/blackhole"
        ]
        
        for path in search_paths:
            lib_path = os.path.join(path, lib_name)
            if os.path.exists(lib_path):
                return lib_path
        
        raise FileNotFoundError(f"找不到C++库文件 {lib_name}")
    
    def _setup_function_signatures(self):
        """设置C++函数签名"""
        # BlackHole构造函数
        self.lib.create_black_hole.argtypes = [ctypes.c_double]
        self.lib.create_black_hole.restype = ctypes.c_void_p
        
        # RayTracker构造函数
        self.lib.create_ray_tracker.argtypes = [ctypes.c_void_p]
        self.lib.create_ray_tracker.restype = ctypes.c_void_p
        
        # 设置积分参数
        self.lib.set_integration_params.argtypes = [
            ctypes.c_void_p, ctypes.c_double, ctypes.c_int, 
            ctypes.c_double, ctypes.c_double
        ]
        
        # 追踪光线
        self.lib.trace_ray.restype = ctypes.c_void_p
        
        # 批量追踪
        self.lib.trace_rays_batch.restype = ctypes.POINTER(ctypes.c_void_p)
        
        # 导出函数
        self.lib.export_to_vtk.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
        self.lib.export_to_csv.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
        
        # 统计信息
        self.lib.print_statistics.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int]
        
        # 清理函数
        self.lib.delete_trajectory.argtypes = [ctypes.c_void_p]
        self.lib.delete_trajectory_array.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int]
    
    def _create_black_hole(self, mass: float):
        """创建黑洞实例"""
        self.black_hole = self.lib.create_black_hole(ctypes.c_double(mass))
    
    def _create_ray_tracker(self) -> ctypes.c_void_p:
        """创建光线追踪器实例"""
        if self.black_hole is None:
            raise ValueError("黑洞实例未创建")
        return self.lib.create_ray_tracker(self.black_hole)
    
    def trace_ray(self, initial_position: np.ndarray, initial_direction: np.ndarray,
                 step_size: float = 1e-3, max_steps: int = 10000,
                 escape_radius: float = 50.0) -> Dict[str, Any]:
        """
        追踪单条光线
        
        Args:
            initial_position: 初始位置 [x, y, z]
            initial_direction: 初始方向 [dx, dy, dz]
            step_size: 步长
            max_steps: 最大步数
            escape_radius: 逃逸半径
            
        Returns:
            轨迹数据字典
        """
        # 转换numpy数组为ctypes
        pos_array = (ctypes.c_double * 3)(*initial_position.astype(float))
        dir_array = (ctypes.c_double * 3)(*initial_direction.astype(float))
        
        # 创建追踪器
        tracker = self._create_ray_tracker()
        
        # 设置参数
        self.lib.set_integration_params(
            tracker, 
            ctypes.c_double(step_size),
            ctypes.c_int(max_steps),
            ctypes.c_double(escape_radius),
            ctypes.c_double(1e-6)  # tolerance
        )
        
        # 追踪光线
        trajectory_ptr = self.lib.trace_ray(tracker, pos_array, dir_array)
        
        # 提取结果 (这里需要相应的C++ API来获取轨迹数据)
        # 简化实现
        result = {
            'positions': [initial_position],  # 需要从C++获取
            'directions': [initial_direction],
            'ray_type': 'UNKNOWN',
            'deflection_angle': 0.0,
            'impact_parameter': 0.0
        }
        
        # 清理内存
        self.lib.delete_trajectory(trajectory_ptr)
        
        return result
    
    def trace_rays_batch(self, ray_configs: List[Dict[str, np.ndarray]],
                        step_size: float = 1e-3, max_steps: int = 10000) -> List[Dict[str, Any]]:
        """
        批量追踪光线
        
        Args:
            ray_configs: 光线配置列表，每个包含position和direction
            step_size: 步长
            max_steps: 最大步数
            
        Returns:
            轨迹数据列表
        """
        # 创建追踪器
        tracker = self._create_ray_tracker()
        
        # 设置参数
        self.lib.set_integration_params(
            tracker, 
            ctypes.c_double(step_size),
            ctypes.c_int(max_steps),
            ctypes.c_double(50.0),
            ctypes.c_double(1e-6)
        )
        
        # 准备光线数据
        ray_data = []
        for config in ray_configs:
            pos = (ctypes.c_double * 3)(*config['position'].astype(float))
            direction = (ctypes.c_double * 3)(*config['direction'].astype(float))
            ray_data.append((pos, direction))
        
        # 调用批量追踪 (这里需要相应的C++ API)
        # results_ptr = self.lib.trace_rays_batch(tracker, ray_data, len(ray_data))
        
        # 简化实现
        results = []
        for config in ray_configs:
            result = self.trace_ray(config['position'], config['direction'], 
                                  step_size, max_steps)
            results.append(result)
        
        return results
    
    def export_trajectory_vtk(self, trajectory: Dict[str, Any], filename: str):
        """导出轨迹为VTK格式"""
        # 这里需要实现轨迹数据的转换和导出
        print(f"导出轨迹到VTK文件: {filename}")
    
    def export_trajectory_csv(self, trajectory: Dict[str, Any], filename: str):
        """导出轨迹为CSV格式"""
        # 这里需要实现轨迹数据的转换和导出
        print(f"导出轨迹到CSV文件: {filename}")

# Python集成示例
class HybridRayTracer:
    """混合光线追踪器 (Python + C++)"""
    
    def __init__(self, use_cpp: bool = True):
        """
        初始化混合追踪器
        
        Args:
            use_cpp: 是否使用C++加速
        """
        self.use_cpp = use_cpp
        
        if use_cpp:
            try:
                self.cpp_tracer = CppRayTracer()
                print("C++光线追踪器已启用")
            except Exception as e:
                print(f"C++追踪器初始化失败: {e}")
                print("回退到Python实现")
                self.use_cpp = False
        
        if not use_cpp:
            from light_ray_tracer import LightRayTracer
            self.python_tracer = LightRayTracer(mass=1.0)
    
    def trace_ray(self, initial_position: np.ndarray, initial_direction: np.ndarray,
                 **kwargs) -> Dict[str, Any]:
        """追踪单条光线"""
        if self.use_cpp:
            try:
                return self.cpp_tracer.trace_ray(initial_position, initial_direction, **kwargs)
            except Exception as e:
                print(f"C++追踪失败，回退到Python: {e}")
        
        # 回退到Python实现
        return self.python_tracer.trace_ray(initial_position, initial_direction, **kwargs)
    
    def trace_rays_batch(self, ray_configs: List[Dict[str, np.ndarray]], **kwargs) -> List[Dict[str, Any]]:
        """批量追踪光线"""
        if self.use_cpp and hasattr(self.cpp_tracer, 'trace_rays_batch'):
            try:
                return self.cpp_tracer.trace_rays_batch(ray_configs, **kwargs)
            except Exception as e:
                print(f"C++批量追踪失败，回退到Python: {e}")
        
        # 回退到Python实现
        results = []
        for config in ray_configs:
            result = self.python_tracer.trace_ray(config['position'], config['direction'], **kwargs)
            results.append(result)
        
        return results

# 使用示例
if __name__ == "__main__":
    # 创建混合追踪器
    tracer = HybridRayTracer(use_cpp=True)
    
    # 追踪单条光线
    position = np.array([0, -20, 0])
    direction = np.array([0, 1, 0])
    
    trajectory = tracer.trace_ray(position, direction)
    print(f"光线类型: {trajectory['ray_type']}")
    print(f"轨迹点数: {len(trajectory['positions'])}")
```

## 插件系统

```python
# plugin_system.py
import importlib
import inspect
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Callable

class PluginInterface(ABC):
    """插件接口基类"""
    
    @property
    @abstractmethod
    def name(self) -> str:
        """插件名称"""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """插件版本"""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """插件描述"""
        pass
    
    @abstractmethod
    def initialize(self, context: Dict[str, Any]) -> bool:
        """初始化插件"""
        pass
    
    @abstractmethod
    def cleanup(self) -> bool:
        """清理资源"""
        pass

class PluginManager:
    """插件管理器"""
    
    def __init__(self):
        self.plugins: Dict[str, PluginInterface] = {}
        self.hooks: Dict[str, List[Callable]] = {}
        self.context: Dict[str, Any] = {}
    
    def register_plugin(self, plugin: PluginInterface) -> bool:
        """注册插件"""
        try:
            if plugin.name in self.plugins:
                print(f"警告: 插件 {plugin.name} 已存在，将被覆盖")
            
            # 初始化插件
            if plugin.initialize(self.context):
                self.plugins[plugin.name] = plugin
                print(f"插件 {plugin.name} v{plugin.version} 注册成功")
                return True
            else:
                print(f"插件 {plugin.name} 初始化失败")
                return False
                
        except Exception as e:
            print(f"注册插件 {plugin.name} 时发生错误: {e}")
            return False
    
    def unregister_plugin(self, name: str) -> bool:
        """注销插件"""
        if name in self.plugins:
            try:
                self.plugins[name].cleanup()
                del self.plugins[name]
                print(f"插件 {name} 已注销")
                return True
            except Exception as e:
                print(f"注销插件 {name} 时发生错误: {e}")
                return False
        return False
    
    def add_hook(self, hook_name: str, callback: Callable):
        """添加钩子"""
        if hook_name not in self.hooks:
            self.hooks[hook_name] = []
        self.hooks[hook_name].append(callback)
    
    def execute_hook(self, hook_name: str, *args, **kwargs):
        """执行钩子"""
        if hook_name not in self.hooks:
            return
        
        results = []
        for callback in self.hooks[hook_name]:
            try:
                result = callback(*args, **kwargs)
                results.append(result)
            except Exception as e:
                print(f"执行钩子 {hook_name} 时发生错误: {e}")
        
        return results
    
    def load_plugin_from_module(self, module_path: str) -> bool:
        """从模块加载插件"""
        try:
            module = importlib.import_module(module_path)
            
            # 查找插件类
            plugin_classes = []
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if (issubclass(obj, PluginInterface) and 
                    obj != PluginInterface):
                    plugin_classes.append(obj)
            
            if not plugin_classes:
                print(f"在模块 {module_path} 中未找到插件类")
                return False
            
            # 实例化并注册插件
            success = True
            for plugin_class in plugin_classes:
                plugin_instance = plugin_class()
                success &= self.register_plugin(plugin_instance)
            
            return success
            
        except Exception as e:
            print(f"加载模块 {module_path} 时发生错误: {e}")
            return False
    
    def list_plugins(self) -> List[Dict[str, str]]:
        """列出所有插件"""
        return [
            {
                'name': plugin.name,
                'version': plugin.version,
                'description': plugin.description
            }
            for plugin in self.plugins.values()
        ]

# 示例插件
class RenderingPlugin(PluginInterface):
    """渲染插件示例"""
    
    @property
    def name(self) -> str:
        return "enhanced_rendering"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    @property
    def description(self) -> str:
        return "增强渲染功能插件"
    
    def initialize(self, context: Dict[str, Any]) -> bool:
        print("初始化增强渲染插件")
        self.render_settings = context.get('render_settings', {})
        return True
    
    def cleanup(self) -> bool:
        print("清理增强渲染插件")
        return True
    
    def enhance_rendering(self, figure, black_hole):
        """增强渲染功能"""
        print(f"使用 {self.name} 插件增强渲染")
        # 添加自定义渲染效果
        return figure

# 插件使用示例
def setup_plugins():
    """设置插件系统"""
    manager = PluginManager()
    
    # 注册插件
    plugin = RenderingPlugin()
    manager.register_plugin(plugin)
    
    # 添加钩子
    manager.add_hook('pre_render', lambda fig, bh: print("开始渲染"))
    manager.add_hook('post_render', lambda fig, bh: print("渲染完成"))
    
    return manager

# 使用插件系统
plugin_manager = setup_plugins()
plugins = plugin_manager.list_plugins()
print("已加载插件:")
for plugin in plugins:
    print(f"  - {plugin['name']} v{plugin['version']}: {plugin['description']}")
```

---

*扩展开发指南最后更新: 2025年10月30日*