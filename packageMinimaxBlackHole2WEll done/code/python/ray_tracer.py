"""
光线轨迹计算模块
实现光线在史瓦西黑洞引力场中的轨迹计算
"""

import numpy as np
from typing import List, Tuple, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import math

from config import Config

class RayType(Enum):
    """光线类型枚举"""
    WEAK_DEFLECTION = "weak_deflection"
    STRONG_DEFLECTION = "strong_deflection"
    CAPTURED = "captured"
    ESCAPED = "escaped"

@dataclass
class RayState:
    """光线状态"""
    position: np.ndarray  # 位置 (x, y)
    velocity: np.ndarray  # 速度 (vx, vy)
    acceleration: np.ndarray  # 加速度 (ax, ay)
    time: float  # 时间
    type: RayType  # 光线类型

@dataclass
class RayTrajectory:
    """光线轨迹"""
    states: List[RayState]  # 状态序列
    start_position: np.ndarray  # 起始位置
    start_direction: np.ndarray  # 起始方向
    ray_type: RayType  # 光线类型
    is_finite: bool = True  # 是否有限
    total_time: float = 0.0  # 总时间
    total_distance: float = 0.0  # 总距离

class SchwarzschildRayTracer:
    """史瓦西黑洞光线追踪器"""
    
    def __init__(self, config: Config = None):
        """初始化光线追踪器"""
        self.config = config or Config()
        self.schwarzschild_radius = self.config.SCHWARZSCHILD_RADIUS
        self.mass = self.config.MASS
        self.c = self.config.C
        
    def calculate_metric(self, r: float) -> float:
        """计算史瓦西度规的g_tt分量"""
        if r <= self.schwarzschild_radius:
            return 0.0  # 事件视界内
        return 1.0 - self.schwarzschild_radius / r
    
    def calculate_christoffel_symbols(self, r: float, theta: float) -> Dict[str, float]:
        """计算克里斯托费尔符号"""
        # 在赤道平面 (theta = pi/2) 计算
        sin_theta = np.sin(theta)
        cos_theta = np.cos(theta)
        
        # 只计算需要的非零分量
        symbols = {
            'G_ttr': -self.schwarzschild_radius / (2 * r * (r - self.schwarzschild_radius)),
            'G_rrt': self.schwarzschild_radius / (2 * r * (r - self.schwarzschild_radius)),
            'G_rtt': -self.schwarzschild_radius * (r - self.schwarzschild_radius) / (2 * r**3)
        }
        
        return symbols
    
    def geodesic_equation(self, state: np.ndarray) -> np.ndarray:
        """测地线方程"""
        # state = [x, y, vx, vy]
        x, y, vx, vy = state
        
        # 转换为极坐标
        r = np.sqrt(x**2 + y**2)
        theta = np.arctan2(y, x)
        
        if r <= self.schwarzschild_radius:
            # 在事件视界内，返回零加速度
            return np.array([vx, vy, 0.0, 0.0])
        
        # 计算克里斯托费尔符号
        symbols = self.calculate_christoffel_symbols(r, theta)
        
        # 测地线方程
        # d²x^μ/dτ² = -Γ^μ_νρ dx^ν/dτ dx^ρ/dτ
        # 对于度规中其他分量的近似处理
        G_ttr = symbols.get('G_ttr', 0.0)
        G_rrt = symbols.get('G_rrt', 0.0)
        
        # 简化的引力加速度计算
        # 使用牛顿近似进行修正
        r_cubed = r**3
        grav_factor = -self.schwarzschild_radius / r_cubed
        
        # 转换为笛卡尔坐标的加速度
        r_cubed = r**3
        ax = grav_factor * x * (1 + 2 * self.schwarzschild_radius / r) * self.c**2
        ay = grav_factor * y * (1 + 2 * self.schwarzschild_radius / r) * self.c**2
        
        return np.array([vx, vy, ax, ay])
    
    def rk4_step(self, state: np.ndarray, dt: float) -> np.ndarray:
        """四阶龙格-库塔积分"""
        k1 = self.geodesic_equation(state)
        k2 = self.geodesic_equation(state + 0.5 * dt * k1)
        k3 = self.geodesic_equation(state + 0.5 * dt * k2)
        k4 = self.geodesic_equation(state + dt * k3)
        
        return state + (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
    
    def classify_ray(self, initial_position: np.ndarray, initial_velocity: np.ndarray) -> RayType:
        """分类光线类型"""
        r0 = np.linalg.norm(initial_position)
        v_magnitude = np.linalg.norm(initial_velocity)
        
        # 计算撞击参数
        impact_parameter = r0 * v_magnitude / self.c
        critical_impact = 3 * np.sqrt(3) * self.schwarzschild_radius / 2
        
        if impact_parameter > 5 * self.schwarzschild_radius:
            return RayType.WEAK_DEFLECTION
        elif impact_parameter > critical_impact:
            return RayType.STRONG_DEFLECTION
        else:
            return RayType.CAPTURED
    
    def trace_ray(self, 
                  initial_position: np.ndarray, 
                  initial_velocity: np.ndarray,
                  max_steps: int = None,
                  step_size: float = None) -> RayTrajectory:
        """追踪单条光线"""
        max_steps = max_steps or self.config.MAX_STEPS
        step_size = step_size or self.config.STEP_SIZE
        
        # 初始化状态
        state = np.array([
            initial_position[0], initial_position[1],
            initial_velocity[0], initial_velocity[1]
        ])
        
        states = []
        current_time = 0.0
        total_distance = 0.0
        previous_position = initial_position.copy()
        
        # 分类光线类型
        ray_type = self.classify_ray(initial_position, initial_velocity)
        
        for step in range(max_steps):
            # 检查边界条件
            r = np.linalg.norm(state[:2])
            if r > self.config.BOUNDARY_RADIUS:
                ray_type = RayType.ESCAPED
                break
            
            if r <= self.schwarzschild_radius:
                ray_type = RayType.CAPTURED
                break
            
            # 计算当前状态
            position = state[:2]
            velocity = state[2:]
            
            # 添加到轨迹
            ray_state = RayState(
                position=position.copy(),
                velocity=velocity.copy(),
                acceleration=self.geodesic_equation(state)[2:],
                time=current_time,
                type=ray_type
            )
            states.append(ray_state)
            
            # 更新总距离
            total_distance += np.linalg.norm(position - previous_position)
            previous_position = position.copy()
            
            # 使用龙格-库塔方法积分
            new_state = self.rk4_step(state, step_size)
            
            # 检查数值稳定性
            if np.any(np.isnan(new_state)) or np.any(np.isinf(new_state)):
                break
            
            state = new_state
            current_time += step_size
        
        return RayTrajectory(
            states=states,
            start_position=initial_position.copy(),
            start_direction=initial_velocity.copy() / np.linalg.norm(initial_velocity),
            ray_type=ray_type,
            total_time=current_time,
            total_distance=total_distance
        )
    
    def trace_multiple_rays(self, 
                          initial_conditions: List[Tuple[np.ndarray, np.ndarray]],
                          max_steps: int = None,
                          step_size: float = None) -> List[RayTrajectory]:
        """追踪多条光线"""
        trajectories = []
        for i, (pos, vel) in enumerate(initial_conditions):
            print(f"追踪光线 {i+1}/{len(initial_conditions)}...")
            trajectory = self.trace_ray(pos, vel, max_steps, step_size)
            trajectories.append(trajectory)
        return trajectories
    
    def generate_initial_rays(self, 
                             num_rays: int = 50,
                             source_distance: float = 20.0,
                             impact_parameters: List[float] = None) -> List[Tuple[np.ndarray, np.ndarray]]:
        """生成初始光线条件"""
        if impact_parameters is None:
            impact_parameters = np.linspace(0.1, 10.0, num_rays)
        
        initial_conditions = []
        
        for b in impact_parameters:
            # 光源位置（在左边）
            start_x = -source_distance
            start_y = b
            
            # 初始速度（向右）
            velocity = np.array([1.0, 0.0])
            
            initial_conditions.append((
                np.array([start_x, start_y]),
                velocity
            ))
        
        return initial_conditions