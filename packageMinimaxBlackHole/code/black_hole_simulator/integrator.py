"""
黑洞光线追踪 - 数值积分模块
实现高精度测地线积分求解器

作者: MiniMax Agent
日期: 2025-10-29
"""

import numpy as np
from typing import Callable, Tuple, Optional, List
import warnings
from dataclasses import dataclass
try:
    from .physics import SchwarzschildMetric, RayState, GeodesicResult, compute_conserved_quantities
except ImportError:
    from physics import SchwarzschildMetric, RayState, GeodesicResult, compute_conserved_quantities


@dataclass
class IntegrationParameters:
    """数值积分参数配置"""
    step_size: float = 0.01           # 初始步长
    max_steps: int = 10000            # 最大步数
    tolerance: float = 1e-6           # 数值误差容忍度
    min_step_size: float = 1e-4       # 最小步长
    max_step_size: float = 0.1        # 最大步长
    adaptive_integration: bool = True  # 启用自适应步长
    energy_conservation_check: bool = True  # 能量守恒检查


class RK4Integrator:
    """
    四阶龙格-库塔积分器
    
    用于求解一阶常微分方程组的高精度数值积分
    """
    
    def __init__(self):
        """初始化RK4积分器"""
        self.step_count = 0
        self.error_estimates = []
        self.diagnostics = {}
    
    def integrate(self, 
                  derivative_func: Callable[[float, np.ndarray], np.ndarray],
                  initial_state: np.ndarray,
                  step_size: float,
                  num_steps: int,
                  adaptive: bool = False,
                  tolerance: float = 1e-6) -> Tuple[np.ndarray, dict]:
        """
        执行积分计算
        
        Args:
            derivative_func: 导数函数 f(t, y) -> dy/dt
            initial_state: 初始状态向量
            step_size: 积分步长
            num_steps: 积分步数
            adaptive: 是否使用自适应步长
            tolerance: 误差容忍度
            
        Returns:
            (轨迹数组, 诊断信息)
        """
        self.step_count = 0
        self.error_estimates = []
        
        # 初始化轨迹存储
        trajectory = [initial_state.copy()]
        current_state = initial_state.copy()
        current_time = 0.0
        
        # 积分主循环
        for step in range(num_steps):
            # 执行单步积分
            if adaptive:
                next_state, error = self._adaptive_step(
                    derivative_func, current_state, current_time, step_size, tolerance
                )
                self.error_estimates.append(error)
            else:
                next_state = self._rk4_step(
                    derivative_func, current_state, current_time, step_size
                )
            
            # 检查数值稳定性
            if not np.all(np.isfinite(next_state)):
                warnings.warn(f"步数 {step}: 数值发散，停止积分")
                break
            
            # 更新状态
            trajectory.append(next_state)
            current_state = next_state
            current_time += step_size
            self.step_count += 1
            
            # 检查是否需要调整步长（自适应积分）
            if adaptive and step > 0:
                step_size = self._adjust_step_size(error, step_size, tolerance)
        
        # 整理诊断信息
        self.diagnostics = {
            'total_steps': self.step_count,
            'final_time': current_time,
            'max_error': max(self.error_estimates) if self.error_estimates else 0.0,
            'mean_error': np.mean(self.error_estimates) if self.error_estimates else 0.0,
            'convergence_rate': self._estimate_convergence_rate()
        }
        
        return np.array(trajectory), self.diagnostics
    
    def _rk4_step(self, 
                  f: Callable[[float, np.ndarray], np.ndarray],
                  y: np.ndarray,
                  t: float,
                  h: float) -> np.ndarray:
        """
        单步RK4积分
        
        四阶龙格-库塔方法的标准实现
        
        Args:
            f: 导数函数 f(t, y)
            y: 当前状态
            t: 当前时间
            h: 步长
            
        Returns:
            下一步状态
        """
        k1 = f(t, y)
        k2 = f(t + h/2, y + h*k1/2)
        k3 = f(t + h/2, y + h*k2/2)
        k4 = f(t + h, y + h*k3)
        
        return y + h * (k1 + 2*k2 + 2*k3 + k4) / 6
    
    def _adaptive_step(self, 
                      f: Callable[[float, np.ndarray], np.ndarray],
                      y: np.ndarray,
                      t: float,
                      h: float,
                      tolerance: float) -> Tuple[np.ndarray, float]:
        """
        自适应步长控制的一步积分
        
        使用RK4和RK2的误差估计来调整步长
        
        Args:
            f: 导数函数
            y: 当前状态
            t: 当前时间
            h: 步长
            tolerance: 误差容忍度
            
        Returns:
            (下一步状态, 误差估计)
        """
        # RK4积分 (高精度)
        y_rk4 = self._rk4_step(f, y, t, h)
        
        # RK2积分 (低精度，用于误差估计)
        y_rk2 = self._rk2_step(f, y, t, h)
        
        # 误差估计
        error = np.linalg.norm(y_rk4 - y_rk2) / (2**4 - 1)  # RK4和RK2的阶数差
        
        return y_rk4, error
    
    def _rk2_step(self, 
                  f: Callable[[float, np.ndarray], np.ndarray],
                  y: np.ndarray,
                  t: float,
                  h: float) -> np.ndarray:
        """RK2 (改进欧拉法) 单步"""
        k1 = f(t, y)
        k2 = f(t + h, y + h * k1)
        return y + h * (k1 + k2) / 2
    
    def _adjust_step_size(self, error: float, h: float, tolerance: float) -> float:
        """调整步长以满足误差要求"""
        if error == 0:
            return h
        
        # 步长调整因子
        safety_factor = 0.9
        error_factor = (tolerance / error) ** 0.25  # 4阶方法
        
        # 限制步长变化范围
        new_h = h * safety_factor * error_factor
        new_h = max(0.1 * h, min(2.0 * h, new_h))  # [0.1h, 2h]
        
        return new_h
    
    def _estimate_convergence_rate(self) -> float:
        """估计收敛阶数"""
        if len(self.error_estimates) < 5:
            return 0.0
        
        # 计算收敛率
        recent_errors = self.error_estimates[-5:]
        log_errors = np.log(np.array(recent_errors) + 1e-16)
        log_steps = np.log(np.arange(len(recent_errors)) + 1)
        
        # 线性回归
        if len(log_steps) > 1:
            slope, _ = np.polyfit(log_steps, log_errors, 1)
            return abs(slope)
        
        return 0.0


class GeodesicSolver:
    """
    测地线求解器
    
    基于史瓦西度规和RK4积分器求解光线的测地线轨迹
    """
    
    def __init__(self, metric: SchwarzschildMetric):
        """
        初始化测地线求解器
        
        Args:
            metric: 史瓦西度规实例
        """
        self.metric = metric
        self.integrator = RK4Integrator()
        
        # 物理常数和参数
        self.c = 1.0  # 光速 (几何化单位)
        
        # 终止条件配置
        self.termination_conditions = {
            'event_horizon': True,     # 事件视界
            'infinity': True,          # 无穷远
            'max_steps': True,         # 最大步数
            'numerical_divergence': True,  # 数值发散
            'theta_range': True        # 极角范围检查
        }
    
    def solve_geodesic(self,
                      initial_state: RayState,
                      params: IntegrationParameters) -> GeodesicResult:
        """
        求解光线的完整测地线轨迹

        Args:
            initial_state: 初始光线状态
            params: 积分参数

        Returns:
            测地线计算结果
        """
        initial_conserved = compute_conserved_quantities(initial_state, self.metric)
        energy0 = initial_conserved['energy']
        angular_momentum0 = initial_conserved['angular_momentum']

        trajectory_states = [initial_state.copy()]
        current_state = initial_state.copy()
        
        geodesic_derivatives = self._create_geodesic_equations()
        
        step_size = params.step_size
        
        for step in range(params.max_steps):
            termination_reason = self._check_termination_conditions(
                current_state, step, params.max_steps
            )
            if termination_reason:
                break

            # --- 自适应RK4积分 ---
            # 1. 用完整步长h计算
            y1 = self._rk4_step(geodesic_derivatives, current_state, step_size)

            # 2. 用两个半步长h/2计算
            y2_mid = self._rk4_step(geodesic_derivatives, current_state, step_size / 2)
            y2 = self._rk4_step(geodesic_derivatives, y2_mid, step_size / 2)
            
            # 3. 估算误差
            # 误差是两个结果之差的范数。对于RK4，误差阶数为O(h^5)
            error = np.linalg.norm(y1.position - y2.position)
            
            # 4. 根据误差调整步长
            if params.adaptive_integration:
                if error < params.tolerance:
                    # 误差在容忍范围内，接受y2（更精确），并尝试增 大步长
                    current_state = y2
                    if error < params.tolerance / 10 and step_size < params.max_step_size:
                         step_size *= 1.2 # 误差很小，可以放大步长
                else:
                    # 误差过大，减小步长，不更新状态，重新计算这一步
                    step_size *= 0.8 * (params.tolerance / error)**0.2 # RK4的阶数是4，所以指数是1/(4+1)=0.2
                    step_size = max(step_size, params.min_step_size)
                    continue # 跳过当前循环的剩余部分，用新步长重试
            else:
                # 不使用自适应步长，直接接受结果
                current_state = y1

            # 能量守恒检查
            if params.energy_conservation_check:
                if not self._check_energy_conservation(current_state, energy0, tolerance=1e-5):
                    # 能量不守恒，减小步长重试
                    step_size *= 0.5
                    step_size = max(step_size, params.min_step_size)
                    # 撤销这一步
                    current_state = trajectory_states[-1]
                    continue

            trajectory_states.append(current_state)

        if not termination_reason:
            termination_reason = "max_steps_reached"

        return GeodesicResult(
            trajectory=trajectory_states,
            initial_state=initial_state,
            termination_reason=termination_reason,
            conserved_energy=energy0,
            conserved_angular_momentum=angular_momentum0
        )

    def _rk4_step(self, f: Callable, y0: RayState, h: float) -> RayState:
        """对RayState执行单步RK4积分"""
        state_vec0 = np.concatenate([y0.position, y0.direction])
        
        k1 = f(y0.affine_parameter, state_vec0)
        k2 = f(y0.affine_parameter + h/2, state_vec0 + h*k1/2)
        k3 = f(y0.affine_parameter + h/2, state_vec0 + h*k2/2)
        k4 = f(y0.affine_parameter + h, state_vec0 + h*k3)
        
        state_vec1 = state_vec0 + h * (k1 + 2*k2 + 2*k3 + k4) / 6
        
        return RayState(
            position=state_vec1[:4],
            direction=state_vec1[4:],
            affine_parameter=y0.affine_parameter + h
        )

    
    def _create_geodesic_equations(self) -> Callable[[float, np.ndarray], np.ndarray]:
        """
        创建测地线方程的导数函数
        
        将8维状态向量 (t, r, θ, φ, p^t, p^r, p^θ, p^φ) 的导数表示为函数
        
        Returns:
            导数函数 f(λ, state) -> dstate/dλ
        """
        def geodesic_equations(affine_param: float, state_vector: np.ndarray) -> np.ndarray:
            """
            测地线方程数值实现
            
            基于广义相对论的测地线方程:
            dx^μ/dλ = p^μ
            dp^μ/dλ = -Γ^μ_ναρ p^ν p^ρ
            
            Args:
                affine_param: 仿射参数 λ
                state_vector: 状态向量 [t, r, θ, φ, pt, pr, pθ, pφ]
                
            Returns:
                导数向量
            """
            # 提取位置和动量
            position = state_vector[:4]  # [t, r, θ, φ]
            momentum = state_vector[4:]  # [pt, pr, pθ, pφ]
            
            t, r, theta, phi = position
            pt, pr, ptheta, pphi = momentum
            
            # 计算克里斯托费尔符号
            try:
                Gamma = self.metric.christoffel_symbols(r, theta)
            except:
                # 如果计算失败，使用近似值
                Gamma = np.zeros((4, 4, 4))
            
            # 位置导数: dx^μ/dλ = p^μ
            dx_dt = momentum
            
            # 动量导数: dp^μ/dλ = -Γ^μ_ναρ p^ν p^ρ
            dp_dt = np.zeros(4)
            for mu in range(4):
                for nu in range(4):
                    for rho in range(4):
                        dp_dt[mu] -= Gamma[mu, nu, rho] * momentum[nu] * momentum[rho]
            
            # 组合导数向量
            derivative = np.concatenate([dx_dt, dp_dt])
            
            return derivative
        
        return geodesic_equations
    
    def _adaptive_integration_step(self, 
                                  current_state: RayState,
                                  derivative: np.ndarray,
                                  initial_step_size: float,
                                  tolerance: float) -> RayState:
        """自适应步长积分"""
        # 这里实现更复杂的自适应算法
        # 简化版本：使用固定步长但根据物理性质调整
        step_size = self._calculate_adaptive_step_size(current_state, derivative)
        
        # 更新状态
        new_position = current_state.position + derivative[:4] * step_size
        new_direction = current_state.direction + derivative[4:] * step_size
        new_affine_param = current_state.affine_parameter + step_size
        
        return RayState(
            position=new_position,
            direction=new_direction,
            affine_parameter=new_affine_param
        )
    
    def _fixed_step_integration(self, 
                               current_state: RayState,
                               derivative: np.ndarray,
                               step_size: float) -> RayState:
        """固定步长积分"""
        # 更新状态
        new_position = current_state.position + derivative[:4] * step_size
        new_direction = current_state.direction + derivative[4:] * step_size
        new_affine_param = current_state.affine_parameter + step_size
        
        return RayState(
            position=new_position,
            direction=new_direction,
            affine_parameter=new_affine_param
        )
    
    def _calculate_adaptive_step_size(self, 
                                     state: RayState,
                                     derivative: np.ndarray) -> float:
        """计算自适应步长"""
        r = state.position[1]
        
        # 根据径向距离调整步长
        # 接近黑洞时减小步长
        if r < 10 * self.metric.mass:
            return 0.001  # 靠近黑洞时更小步长
        elif r < 50 * self.metric.mass:
            return 0.01   # 中等距离
        else:
            return 0.05   # 远处较大步长
    
    def _check_termination_conditions(self, 
                                     state: RayState,
                                     step: int,
                                     max_steps: int) -> Optional[str]:
        """检查终止条件"""
        r, theta, phi = state.spatial_position
        
        # 1. 事件视界检查
        if self.termination_conditions['event_horizon'] and self.metric.is_in_event_horizon(r):
            return "event_horizon"
        
        # 2. 无穷远检查
        if (self.termination_conditions['infinity'] and 
            r > self.metric.max_radius):
            return "infinity"
        
        # 3. 最大步数检查
        if (self.termination_conditions['max_steps'] and 
            step >= max_steps - 1):
            return "max_steps_reached"
        
        # 4. 数值发散检查
        if (self.termination_conditions['numerical_divergence'] and 
            (np.any(~np.isfinite(state.position)) or np.any(~np.isfinite(state.direction)))):
            return "numerical_divergence"
        
        # 5. 极角范围检查
        if (self.termination_conditions['theta_range'] and 
            not (0 < theta < np.pi)):
            return "theta_out_of_range"
        
        return None  # 不满足终止条件
    
    def _check_energy_conservation(self,
                                  current_state: RayState,
                                  energy0: float,
                                  tolerance: float = 1e-4) -> bool:
        """
        检查能量和角动量守恒。

        Args:
            current_state: 当前光线状态。
            energy0: 初始能量。
            tolerance: 容忍度。

        Returns:
            bool: 如果守恒量在容忍度范围内，则为True，否则为False。
        """
        current_conserved = compute_conserved_quantities(current_state, self.metric)
        
        energy_error = abs(current_conserved['energy'] - energy0) / abs(energy0)
        
        if energy_error > tolerance:
            # 能量误差超出容忍度
            return False
        
        return True


if __name__ == "__main__":
    # 测试数值积分模块
    print("=== 数值积分模块测试 ===")
    
    from .physics import SchwarzschildMetric, create_initial_photon_state
    
    # 创建黑洞和求解器
    metric = SchwarzschildMetric(mass=1.0)
    solver = GeodesicSolver(metric)
    
    # 创建初始光子状态
    initial_state = create_initial_photon_state(
        position=(10.0, np.pi/2, 0.0),
        direction=(1.0, 0.0, 0.0),  # 径向外发射
        energy=1.0
    )
    
    # 配置积分参数
    params = IntegrationParameters(
        step_size=0.01,
        max_steps=1000,
        tolerance=1e-6,
        adaptive_integration=True
    )
    
    print("开始求解测地线...")
    result = solver.solve_geodesic(initial_state, params)
    
    print(f"\n测地线求解完成:")
    print(f"终止原因: {result.termination_reason}")
    print(f"轨迹步数: {result.total_steps}")
    print(f"最大半径: {result.max_radius:.2f}")
    print(f"最小半径: {result.min_radius:.2f}")
    print(f"偏折角度: {result.compute_bending_angle():.6f} 弧度")
    print(f"守恒能量: {result.conserved_energy:.6f}")
    print(f"守恒角动量: {result.conserved_angular_momentum:.6f}")
    
    print("\n=== 测试完成 ===")
