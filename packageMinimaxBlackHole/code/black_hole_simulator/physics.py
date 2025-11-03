"""
黑洞光线追踪 - 物理计算模块
基于广义相对论的史瓦西黑洞度规和测地线计算

作者: MiniMax Agent
日期: 2025-10-29
"""

import numpy as np
from dataclasses import dataclass
from typing import Tuple, List, Optional, Dict
import warnings


@dataclass
class RayState:
    """
    光线状态向量
    
    在广义相对论中，光线的状态由位置坐标和四动量描述
    """
    position: np.ndarray      # 4位置坐标 (t, r, θ, φ) 
    direction: np.ndarray     # 4动量/方向 (p^t, p^r, p^θ, p^φ)
    affine_parameter: float   # 仿射参数 λ
    
    def __post_init__(self):
        """初始化后验证数据有效性"""
        if self.position.shape != (4,):
            raise ValueError(f"位置坐标必须是4维，当前维度: {self.position.shape}")
        if self.direction.shape != (4,):
            raise ValueError(f"方向向量必须是4维，当前维度: {self.direction.shape}")
    
    @property
    def spatial_position(self) -> np.ndarray:
        """空间位置 (r, θ, φ)"""
        return self.position[1:]  # 排除时间坐标
    
    @property
    def time_position(self) -> float:
        """时间位置 t"""
        return self.position[0]
    
    def is_valid(self) -> bool:
        """检查状态是否有效"""
        # 检查是否在事件视界内 (r <= 2M)
        return self.position[1] > 2.0001  # 稍微大于2M避免数值问题
    
    def copy(self) -> 'RayState':
        """创建状态的深拷贝"""
        return RayState(
            position=self.position.copy(),
            direction=self.direction.copy(),
            affine_parameter=self.affine_parameter
        )


@dataclass
class GeodesicResult:
    """
    测地线计算结果
    
    包含完整的光线路径、物理量和终止条件信息
    """
    trajectory: List[RayState]              # 完整轨迹
    initial_state: RayState                 # 初始状态
    termination_reason: str                 # 终止原因
    conserved_energy: float                 # 守恒能量
    conserved_angular_momentum: float       # 守恒角动量
    max_radius: float = 0.0                 # 最大径向距离
    min_radius: float = float('inf')        # 最小径向距离
    
    def __post_init__(self):
        """计算轨迹的极值半径"""
        if self.trajectory:
            radii = [state.spatial_position[0] for state in self.trajectory]
            self.max_radius = max(radii)
            self.min_radius = min(radii)
    
    @property
    def spatial_trajectory(self) -> np.ndarray:
        """空间轨迹坐标 (N x 3: r, θ, φ)"""
        if not self.trajectory:
            return np.array([])
        
        coords = []
        for state in self.trajectory:
            coords.append(state.spatial_position)
        
        return np.array(coords)
    
    @property
    def total_steps(self) -> int:
        """轨迹总步数"""
        return len(self.trajectory)
    
    def compute_bending_angle(self) -> float:
        """
        计算光线偏折角度
        
        Returns:
            float: 偏折角度（弧度）
        """
        if len(self.trajectory) < 2:
            return 0.0
        
        # 计算初始和最终方位角的变化
        initial_phi = self.trajectory[0].spatial_position[2]
        final_phi = self.trajectory[-1].spatial_position[2]
        
        # 处理角度环绕
        delta_phi = final_phi - initial_phi
        while delta_phi > np.pi:
            delta_phi -= 2 * np.pi
        while delta_phi < -np.pi:
            delta_phi += 2 * np.pi
            
        return abs(delta_phi)
    
    def escape_to_infinity(self) -> bool:
        """判断光线是否逃逸到无穷远"""
        return self.termination_reason == "infinity"


class SchwarzschildMetric:
    """
    史瓦西黑洞度规计算器
    
    实现史瓦西黑洞周围的时空几何计算，包括：
    - 度规张量计算
    - 克里斯托费尔符号
    - 物理特征检测
    """
    
    def __init__(self, mass: float = 1.0):
        """
        初始化史瓦西黑洞
        
        Args:
            mass: 黑洞质量 (几何化单位 G=c=1)
        """
        if mass <= 0:
            raise ValueError("黑洞质量必须为正数")
        
        self.mass = mass
        self.schwarzschild_radius = 2 * mass  # 事件视界半径
        
        # 预计算关键物理半径
        self.photon_sphere_radius = 3 * mass  # 光子球半径
        self.isco_radius = 6 * mass           # 最内稳定圆轨道
        
        # 数值稳定性阈值
        self.min_radius = 2.01 * mass  # 略微大于事件视界
        self.max_radius = 100 * mass   # 远距离近似
        
        print(f"史瓦西黑洞初始化完成:")
        print(f"  质量: {self.mass}")
        print(f"  事件视界: r = {self.schwarzschild_radius}")
        print(f"  光子球: r = {self.photon_sphere_radius}")
    
    def gmunu(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """
        计算史瓦西度规张量 g_μν
        
        ds² = -(1-2M/r)dt² + (1-2M/r)⁻¹dr² + r²(dθ² + sin²θ dφ²)
        
        Args:
            r: 径向坐标
            theta: 极角坐标 (默认赤道面)
            
        Returns:
            4x4度规张量矩阵
        """
        if r <= self.min_radius:
            warnings.warn(f"半径 r={r} 接近或小于事件视界，可能导致数值不稳定")
        
        # 计算度规分量
        g_tt = -(1 - 2 * self.mass / r)
        g_rr = 1 / (1 - 2 * self.mass / r)
        g_thetatheta = r**2
        g_phiphi = r**2 * np.sin(theta)**2
        
        # 构建度规矩阵
        g = np.zeros((4, 4))
        g[0, 0] = g_tt      # g_tt
        g[1, 1] = g_rr      # g_rr  
        g[2, 2] = g_thetatheta  # g_θθ
        g[3, 3] = g_phiphi  # g_φφ
        
        return g
    
    def inverse_gmunu(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """
        计算逆度规张量 g^μν
        
        Args:
            r: 径向坐标
            theta: 极角坐标
            
        Returns:
            4x4逆度规张量矩阵
        """
        if r <= self.min_radius:
            warnings.warn(f"半径 r={r} 接近或小于事件视界，可能导致数值不稳定")
        
        # 史瓦西度规的逆度规解析形式
        g_inv = np.zeros((4, 4))
        g_inv[0, 0] = -1 / (1 - 2 * self.mass / r)  # g^tt
        g_inv[1, 1] = 1 - 2 * self.mass / r         # g^rr
        g_inv[2, 2] = 1 / r**2                      # g^θθ
        g_inv[3, 3] = 1 / (r**2 * np.sin(theta)**2)  # g^φφ
        
        return g_inv
    
    def christoffel_symbols(self, r: float, theta: float = np.pi/2) -> np.ndarray:
        """
        计算克里斯托费尔符号 Γ^μ_να
        
        基于度规张量的偏导数计算联络系数
        
        Args:
            r: 径向坐标
            theta: 极角坐标
            
        Returns:
            4x4x4张量 Γ^μ_να
        """
        if r <= self.min_radius:
            warnings.warn(f"半径 r={r} 接近或小于事件视界")
        
        # 获取度规张量
        g = self.gmunu(r, theta)
        g_inv = self.inverse_gmunu(r, theta)
        
        # 计算度规的偏导数
        dg_dr = self._metric_derivatives(r, theta)
        
        # 计算克里斯托费尔符号
        Gamma = np.zeros((4, 4, 4))
        for mu in range(4):
            for nu in range(4):
                for alpha in range(4):
                    for beta in range(4):
                        for rho in range(4):
                            Gamma[mu, nu, alpha] += g_inv[mu, rho] * (
                                dg_dr[beta, nu, rho] + 
                                dg_dr[alpha, beta, rho] - 
                                dg_dr[nu, alpha, rho]
                            ) / 2
        
        return Gamma
    
    def _metric_derivatives(self, r: float, theta: float) -> np.ndarray:
        """
        计算度规张量对r的偏导数 ∂g/∂r
        
        Args:
            r: 径向坐标
            theta: 极角坐标
            
        Returns:
            度规偏导数张量
        """
        h = 1e-6 * r  # 数值微分步长
        
        # 计算在 r±h 处的度规
        g_plus = self.gmunu(r + h, theta)
        g_minus = self.gmunu(r - h, theta)
        
        # 数值微分
        dg_dr = (g_plus - g_minus) / (2 * h)
        
        # 扩展为4x4x4张量
        dg_dr_expanded = np.zeros((4, 4, 4))
        for i in range(4):
            for j in range(4):
                dg_dr_expanded[i, j, 0] = dg_dr[i, j]  # ∂/∂r分量
        
        return dg_dr_expanded
    
    def is_in_event_horizon(self, r: float) -> bool:
        """检查是否在事件视界内"""
        return r <= self.schwarzschild_radius
    
    def is_in_photon_sphere(self, r: float) -> bool:
        """检查是否在光子球内"""
        return abs(r - self.photon_sphere_radius) < 0.1 * self.mass
    
    def photon_sphere_radius(self) -> float:
        """返回光子球半径"""
        return self.photon_sphere_radius
    
    def proper_distance(self, r1: float, r2: float) -> float:
        """
        计算径向固有时距离
        
        在史瓦西时空中，从r1到r2的径向固有时距离
        
        Args:
            r1: 起始半径
            r2: 终止半径
            
        Returns:
            固有时距离
        """
        if r1 <= self.schwarzschild_radius or r2 <= self.schwarzschild_radius:
            return float('inf')  # 事件视界内固有时距离无穷大
        
        # 数值积分计算固有时距离
        from scipy import integrate
        
        def integrand(r):
            return 1 / np.sqrt(1 - 2 * self.mass / r)
        
        try:
            distance, _ = integrate.quad(integrand, r1, r2)
            return distance
        except:
            return abs(r2 - r1)  # 近似值
    
    def light_deflection_angle(self, impact_parameter: float) -> float:
        """
        计算光线偏折角度 (弱场近似)
        
        使用牛顿近似：δφ = 4GM/(c²b)
        在几何化单位中：δφ = 4M/b
        
        Args:
            impact_parameter: 碰撞参数
            
        Returns:
            偏折角度（弧度）
        """
        if impact_parameter <= 0:
            return 0.0
        
        # 弱场近似
        delta_phi = 4 * self.mass / impact_parameter
        
        # 对于小碰撞参数，修正强场效应
        if impact_parameter < 3 * self.mass:  # 光子球附近
            delta_phi *= 1.5  # 粗略修正
        
        return delta_phi


def create_initial_photon_state(position: Tuple[float, float, float], 
                              direction: Tuple[float, float, float],
                              energy: float = 1.0) -> RayState:
    """
    创建光子初始状态
    
    基于给定的空间位置和方向创建四动量
    
    Args:
        position: 空间位置 (r, θ, φ)
        direction: 空间方向单位向量 (dr, dθ, dφ)
        energy: 光子能量
        
    Returns:
        初始光线状态
    """
    r, theta, phi = position
    dr, dtheta, dphi = direction
    
    # 归一化方向向量
    direction_vec = np.array([dr, dtheta, dphi])
    norm = np.linalg.norm(direction_vec)
    if norm == 0:
        raise ValueError("方向向量不能为零向量")
    direction_vec /= norm
    
    # 计算史瓦西度规下的四动量
    # 对于光子：g_μν p^μ p^ν = 0
    g = SchwarzschildMetric().gmunu(r, theta)
    
    # 估算时间分量 (基于能量守恒)
    g_tt = g[0, 0]
    g_rr = g[1, 1]
    g_tt_spatial = g[1:, 1:]  # 空间部分度规
    
    # p^t 从零测地线条件求解
    spatial_momentum = np.array([
        np.sqrt(abs(g_tt)) * energy * direction_vec[0] / np.sqrt(abs(g_rr)),
        energy * r * direction_vec[1],
        energy * r * np.sin(theta) * direction_vec[2]
    ])
    
    # 时间动量由零测地线条件决定
    pt_sq = -np.dot(spatial_momentum, np.linalg.solve(g_tt_spatial, spatial_momentum)) / g_tt
    if pt_sq < 0:
        pt = 0.0  # 避免复数
    else:
        pt = np.sqrt(pt_sq)
    
    # 构建四动量
    four_momentum = np.array([pt, spatial_momentum[0], spatial_momentum[1], spatial_momentum[2]])
    
    return RayState(
        position=np.array([0.0, r, theta, phi]),
        direction=four_momentum,
        affine_parameter=0.0
    )


def compute_conserved_quantities(state: RayState, metric: SchwarzschildMetric) -> Dict[str, float]:
    """
    计算守恒量
    
    在史瓦西时空中，时间平移和轴对称性给出两个守恒量
    
    Args:
        state: 光线状态
        metric: 史瓦西度规
        
    Returns:
        守恒量字典 {energy: E, angular_momentum: L}
    """
    r, theta, phi = state.spatial_position
    four_momentum = state.direction
    
    # 能量守恒量：E = -ξ_t · p = -g_tt p^t
    g_tt = metric.gmunu(r, theta)[0, 0]
    energy = -g_tt * four_momentum[0]
    
    # 角动量守恒量：L = ξ_φ · p = g_φφ p^φ
    g_phiphi = metric.gmunu(r, theta)[3, 3]
    angular_momentum = g_phiphi * four_momentum[3]
    
    return {
        'energy': energy,
        'angular_momentum': angular_momentum
    }


if __name__ == "__main__":
    # 简单测试
    print("=== 史瓦西黑洞物理模块测试 ===")
    
    # 创建黑洞
    black_hole = SchwarzschildMetric(mass=1.0)
    
    # 测试度规计算
    r_test = 5.0
    g = black_hole.gmunu(r_test)
    print(f"\n在 r={r_test} 处的度规张量:")
    print(g)
    
    # 测试光子初始状态
    initial_state = create_initial_photon_state(
        position=(10.0, np.pi/2, 0.0),
        direction=(0.0, 0.0, 1.0),
        energy=1.0
    )
    print(f"\n初始光子状态:")
    print(f"位置: {initial_state.position}")
    print(f"动量: {initial_state.direction}")
    
    # 测试守恒量计算
    conserved = compute_conserved_quantities(initial_state, black_hole)
    print(f"\n守恒量:")
    print(f"能量: {conserved['energy']:.6f}")
    print(f"角动量: {conserved['angular_momentum']:.6f}")
    
    print("\n=== 测试完成 ===")
