#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
光线追踪模块
实现黑洞附近光线的精确轨迹计算
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

class LightRayTracer:
    """光线追踪器"""
    
    def __init__(self, mass=1.0):
        """
        初始化光线追踪器
        
        参数:
            mass: 黑洞质量（无量纲化单位）
        """
        self.mass = mass
        self.schwarzschild_radius = 2 * mass
        
    def geodesic_equation(self, t, y):
        """
        测地线方程（光线的弯曲轨迹）
        
        参数:
            t: 参数（仿射参数）
            y: 状态向量 [x, y, z, vx, vy, vz]
            
        返回:
            dy/dt: 状态导数
        """
        x, y_pos, z, vx, vy, vz = y
        
        # 当前位置的径向距离
        r = np.sqrt(x**2 + y_pos**2 + z**2)
        
        # 避免在事件视界内计算
        if r <= self.schwarzschild_radius:
            return [0, 0, 0, 0, 0, 0]
            
        # 史瓦西度规下的Christoffel符号（简化版本）
        # 这里使用牛顿近似，但包含广义相对论修正
        G_tt = -(1 - self.schwarzschild_radius / r)
        G_rr = 1 / (1 - self.schwarzschild_radius / r)
        G_thth = r**2
        G_phph = r**2 * np.sin(y_pos**2 / (r**2) if r > 0 else 1)  # 简化的sin^2(theta)
        
        # 引力加速度（广义相对论修正）
        a_mag = self.mass / r**2
        
        # 单位向量（从黑洞指向光线位置）
        if r > 0:
            n_x = x / r
            n_y = y_pos / r
            n_z = z / r
        else:
            n_x = n_y = n_z = 0
            
        # 光速约束下的运动
        speed = np.sqrt(vx**2 + vy**2 + vz**2)
        if speed > 0.99:  # 接近光速
            vx = 0.99 * vx / speed
            vy = 0.99 * vy / speed
            vz = 0.99 * vz / speed
            
        # 测地线方程
        dx_dt = vx
        dy_dt = vy
        dz_dt = vz
        
        dvx_dt = -a_mag * n_x * (1 + 3 * self.schwarzschild_radius / r)  # GR修正
        dvy_dt = -a_mag * n_y * (1 + 3 * self.schwarzschild_radius / r)
        dvz_dt = -a_mag * n_z * (1 + 3 * self.schwarzschild_radius / r)
        
        return [dx_dt, dy_dt, dz_dt, dvx_dt, dvy_dt, dvz_dt]
        
    def trace_ray(self, initial_position, initial_velocity, 
                  t_span=(0, 100), max_steps=1000):
        """
        追踪光线轨迹
        
        参数:
            initial_position: 初始位置 [x0, y0, z0]
            initial_velocity: 初始速度 [vx0, vy0, vz0]
            t_span: 时间范围
            max_steps: 最大步数
            
        返回:
            trajectory: 轨迹点坐标
        """
        # 初始状态
        y0 = np.concatenate([initial_position, initial_velocity])
        
        # 事件函数：检测光线是否进入事件视界
        def event(t, y):
            x, y_pos, z, vx, vy, vz = y
            r = np.sqrt(x**2 + y_pos**2 + z**2)
            return r - self.schwarzschild_radius - 0.01  # 稍微大于事件视界
            
        event.terminal = True
        event.direction = -1  # 从外向内触发
        
        # 求解测地线方程
        try:
            solution = solve_ivp(
                self.geodesic_equation,
                t_span,
                y0,
                dense_output=True,
                events=event,
                max_step=0.1,
                rtol=1e-8,
                atol=1e-10
            )
            
            # 检查是否成功收敛
            if solution.success:
                # 生成密集轨迹
                t_eval = np.linspace(t_span[0], t_span[1], max_steps)
                y_sol = solution.sol(t_eval)
                
                # 提取位置坐标
                trajectory = y_sol[:3].T  # x, y, z坐标
                
                # 检查光线是否被捕获
                r_final = np.linalg.norm(trajectory[-1])
                captured = r_final <= self.schwarzschild_radius + 0.01
                
                return {
                    'trajectory': trajectory,
                    'captured': captured,
                    'impact_parameter': self._calculate_impact_parameter(initial_position, initial_velocity),
                    'deflection_angle': self._calculate_deflection_angle(trajectory, initial_velocity),
                    'success': True
                }
            else:
                return {'success': False, 'error': solution.message}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
            
    def _calculate_impact_parameter(self, pos0, vel0):
        """计算光线与黑洞的碰撞参数"""
        # 碰撞参数 = 初始位置矢量与初始速度方向的垂直距离
        pos_vec = np.array(pos0)
        vel_vec = np.array(vel0)
        
        # 单位速度方向
        if np.linalg.norm(vel_vec) > 0:
            vel_unit = vel_vec / np.linalg.norm(vel_vec)
        else:
            vel_unit = np.array([1, 0, 0])
            
        # 距离黑洞中心的最小距离（碰撞参数）
        cross = np.linalg.norm(np.cross(pos_vec, vel_unit))
        
        return cross
        
    def _calculate_deflection_angle(self, trajectory, initial_velocity):
        """计算光线偏折角"""
        if len(trajectory) < 10:
            return 0
            
        # 初始和最终方向
        initial_dir = np.array(initial_velocity)
        final_pos = trajectory[-1]
        
        # 计算最终方向（简化：使用轨迹末尾的切向方向）
        if len(trajectory) > 5:
            # 使用最后几个点计算方向
            final_dir = trajectory[-1] - trajectory[-5]
        else:
            final_dir = final_pos
            
        # 计算偏折角
        if np.linalg.norm(initial_dir) > 0 and np.linalg.norm(final_dir) > 0:
            initial_dir_unit = initial_dir / np.linalg.norm(initial_dir)
            final_dir_unit = final_dir / np.linalg.norm(final_dir)
            
            dot_product = np.dot(initial_dir_unit, final_dir_unit)
            # 限制在[-1, 1]范围内
            dot_product = np.clip(dot_product, -1, 1)
            
            deflection_angle = np.arccos(dot_product)
            return np.degrees(deflection_angle)
        else:
            return 0
            
    def trace_multiple_rays(self, num_rays=50, ray_radius=5.0):
        """追踪多条光线"""
        rays_data = []
        
        print(f"追踪 {num_rays} 条光线...")
        
        for i in range(num_rays):
            # 角度分布
            angle = 2 * np.pi * i / num_rays
            
            # 初始位置（在黑洞周围的圆上）
            x0 = ray_radius * np.cos(angle)
            y0 = ray_radius * np.sin(angle)
            z0 = 0
            
            # 初始速度（朝向观察者方向，略有随机性）
            speed = 1.0
            vx = 0  # 径向速度设为0
            vy = 0
            vz = speed
            
            # 添加微小的径向扰动
            radial_noise = 0.1 * np.random.normal(0, 1, 3)
            vx += radial_noise[0] * 0.1
            vy += radial_noise[1] * 0.1
            vz += radial_noise[2] * 0.1
            
            # 追踪光线
            result = self.trace_ray(
                [x0, y0, z0],
                [vx, vy, vz],
                t_span=(0, 50),
                max_steps=500
            )
            
            if result['success']:
                result['ray_id'] = i
                result['initial_angle'] = angle
                rays_data.append(result)
                
                # 打印进度
                if (i + 1) % 10 == 0:
                    print(f"已处理 {i + 1}/{num_rays} 条光线")
            else:
                print(f"光线 {i} 计算失败: {result.get('error', '未知错误')}")
                
        print(f"成功追踪 {len(rays_data)} 条光线")
        return rays_data
        
    def analyze_lensing_effects(self, rays_data):
        """分析引力透镜效应"""
        captured_rays = [r for r in rays_data if r['captured']]
        escaped_rays = [r for r in rays_data if not r['captured']]
        
        print(f"\n=== 引力透镜效应分析 ===")
        print(f"总光线数: {len(rays_data)}")
        print(f"被捕获光线: {len(captured_rays)}")
        print(f"逃逸光线: {len(escaped_rays)}")
        print(f"捕获率: {len(captured_rays)/len(rays_data)*100:.1f}%")
        
        # 计算偏折角统计
        if escaped_rays:
            deflection_angles = [r['deflection_angle'] for r in escaped_rays]
            print(f"平均偏折角: {np.mean(deflection_angles):.2f}°")
            print(f"最大偏折角: {np.max(deflection_angles):.2f}°")
            print(f"最小偏折角: {np.min(deflection_angles):.2f}°")
            
        # 分析碰撞参数分布
        if rays_data:
            impact_parameters = [r['impact_parameter'] for r in rays_data]
            print(f"平均碰撞参数: {np.mean(impact_parameters):.2f}")
            print(f"碰撞参数范围: {np.min(impact_parameters):.2f} - {np.max(impact_parameters):.2f}")
            
    def visualize_rays(self, rays_data, save_path=None):
        """可视化光线轨迹"""
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # 绘制黑洞事件视界
        u = np.linspace(0, 2 * np.pi, 30)
        v = np.linspace(0, np.pi, 20)
        r_s = self.schwarzschild_radius
        
        x_sphere = r_s * np.outer(np.cos(u), np.sin(v))
        y_sphere = r_s * np.outer(np.sin(u), np.sin(v))
        z_sphere = r_s * np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax.plot_surface(x_sphere, y_sphere, z_sphere, 
                       color='black', alpha=0.7)
        
        # 绘制光线轨迹
        colors = plt.cm.plasma(np.linspace(0, 1, len(rays_data)))
        
        for i, ray_data in enumerate(rays_data):
            trajectory = ray_data['trajectory']
            
            if ray_data['captured']:
                # 被捕获的光线（红色）
                ax.plot(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2], 
                       color='red', alpha=0.6, linewidth=1)
            else:
                # 逃逸的光线（渐变色）
                ax.plot(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2], 
                       color=colors[i], alpha=0.7, linewidth=1.5)
                
        # 设置坐标轴
        ax.set_xlabel('X (史瓦西半径单位)')
        ax.set_ylabel('Y (史瓦西半径单位)')
        ax.set_zlabel('Z (史瓦西半径单位)')
        ax.set_title(f'黑洞光线追踪 - {len(rays_data)} 条光线', fontsize=14)
        
        # 设置相等的坐标比例
        max_range = 8 * self.mass
        ax.set_xlim([-max_range, max_range])
        ax.set_ylim([-max_range, max_range])
        ax.set_zlim([-max_range, max_range])
        
        # 添加图例
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color='black', lw=5, label='事件视界'),
            Line2D([0], [0], color='red', lw=2, label='被捕获光线'),
            Line2D([0], [0], color='blue', lw=2, label='逃逸光线')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        # 设置视角
        ax.view_init(elev=20, azim=45)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"图像已保存到: {save_path}")
            
        plt.tight_layout()
        return fig, ax


def test_light_tracer():
    """测试光线追踪器"""
    print("测试光线追踪器...")
    
    # 创建光线追踪器
    tracer = LightRayTracer(mass=1.0)
    
    # 测试单条光线
    result = tracer.trace_ray(
        initial_position=[3.0, 0.0, 0.0],
        initial_velocity=[0.0, 0.0, 1.0],
        t_span=(0, 20)
    )
    
    print("单条光线测试结果:")
    if result['success']:
        print(f"  轨迹长度: {len(result['trajectory'])}")
        print(f"  被捕获: {result['captured']}")
        print(f"  碰撞参数: {result['impact_parameter']:.3f}")
        print(f"  偏折角: {result['deflection_angle']:.2f}°")
    else:
        print(f"  错误: {result['error']}")
    
    # 测试多条光线
    rays_data = tracer.trace_multiple_rays(num_rays=20, ray_radius=4.0)
    
    # 分析结果
    tracer.analyze_lensing_effects(rays_data)
    
    # 可视化
    fig, ax = tracer.visualize_rays(rays_data, save_path='light_rays_test.png')
    plt.show()
    
    return tracer, rays_data


if __name__ == "__main__":
    test_light_tracer()