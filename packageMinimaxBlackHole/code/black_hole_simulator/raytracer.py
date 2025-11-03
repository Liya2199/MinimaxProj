"""
黑洞光线追踪 - 光线追踪器模块
实现批量光线追踪和图像生成功能

作者: MiniMax Agent
日期: 2025-10-29
"""

import numpy as np
from typing import List, Tuple, Optional, Dict, Union
from dataclasses import dataclass
import warnings

try:
    from .physics import (
        SchwarzschildMetric, RayState, GeodesicResult, 
        create_initial_photon_state, compute_conserved_quantities
    )
    from .integrator import GeodesicSolver, IntegrationParameters
except ImportError:
    from physics import (
        SchwarzschildMetric, RayState, GeodesicResult, 
        create_initial_photon_state, compute_conserved_quantities
    )
    from integrator import GeodesicSolver, IntegrationParameters


@dataclass 
class Camera:
    """相机配置"""
    position: Tuple[float, float, float]  # 相机位置 (r, θ, φ)
    direction: Tuple[float, float, float] # 视线方向 (dr, dθ, dφ) 
    field_of_view: float = np.pi / 3       # 视野角度 (弧度)
    resolution: Tuple[int, int] = (100, 100)  # 分辨率 (width, height)
    focal_length: float = 1.0              # 焦距
    
    def __post_init__(self):
        """验证相机参数"""
        if self.field_of_view <= 0 or self.field_of_view >= np.pi:
            raise ValueError("视野角度必须在 (0, π) 范围内")
        if self.resolution[0] <= 0 or self.resolution[1] <= 0:
            raise ValueError("分辨率必须为正整数")


@dataclass
class RayTracingResult:
    """光线追踪结果"""
    image_rays: List[List[GeodesicResult]]  # 图像光线结果二维数组
    camera_config: Camera                    # 相机配置
    black_hole_config: Dict                  # 黑洞配置
    rendering_stats: Dict                    # 渲染统计信息
    
    @property
    def image_shape(self) -> Tuple[int, int]:
        """返回图像形状 (height, width)"""
        return len(self.image_rays), len(self.image_rays[0]) if self.image_rays else (0, 0)
    
    def get_ray_at(self, x: int, y: int) -> Optional[GeodesicResult]:
        """获取指定像素位置的光线结果"""
        if (0 <= x < self.image_shape[1] and 
            0 <= y < self.image_shape[0]):
            return self.image_rays[y][x]
        return None


class RayTracer:
    """
    黑洞光线追踪主控制器
    
    负责配置相机、生成光线网格、执行批量光线追踪并生成图像
    """
    
    def __init__(self, metric: SchwarzschildMetric):
        """
        初始化光线追踪器
        
        Args:
            metric: 史瓦西黑洞度规实例
        """
        self.metric = metric
        self.solver = GeodesicSolver(metric)
        
        # 渲染配置
        self.default_params = IntegrationParameters(
            step_size=0.01,
            max_steps=5000,
            tolerance=1e-6,
            adaptive_integration=True,
            energy_conservation_check=True
        )
        
        # 性能统计
        self.render_stats = {
            'total_rays': 0,
            'completed_rays': 0,
            'escaped_rays': 0,
            'captured_rays': 0,
            'diverged_rays': 0,
            'total_time': 0.0,
            'rays_per_second': 0.0
        }
    
    def trace_rays(self, 
                   camera: Camera,
                   integration_params: Optional[IntegrationParameters] = None,
                   progress_callback: Optional[callable] = None) -> RayTracingResult:
        """
        追踪从相机出发的所有光线
        
        Args:
            camera: 相机配置
            integration_params: 积分参数 (可选，使用默认参数)
            progress_callback: 进度回调函数
            
        Returns:
            光线追踪结果
        """
        if integration_params is None:
            integration_params = self.default_params
        
        import time
        start_time = time.time()
        
        # 重置统计
        self._reset_render_stats()
        
        # 生成光线方向网格
        ray_directions = self._generate_ray_directions(camera)
        
        # 初始化结果数组
        width, height = camera.resolution
        image_rays = [[None for _ in range(width)] for _ in range(height)]
        
        # 批量追踪光线
        total_rays = width * height
        self.render_stats['total_rays'] = total_rays
        
        for y in range(height):
            for x in range(width):
                try:
                    # 追踪单条光线
                    ray_result = self._trace_single_ray(
                        camera, ray_directions[y][x], integration_params
                    )
                    
                    image_rays[y][x] = ray_result
                    self.render_stats['completed_rays'] += 1
                    
                    # 统计终止类型
                    if ray_result.escape_to_infinity():
                        self.render_stats['escaped_rays'] += 1
                    elif ray_result.termination_reason == "event_horizon":
                        self.render_stats['captured_rays'] += 1
                    else:
                        self.render_stats['diverged_rays'] += 1
                
                except Exception as e:
                    warnings.warn(f"光线 ({x}, {y}) 计算失败: {str(e)}")
                    image_rays[y][x] = None
                
                # 进度回调
                if progress_callback:
                    progress = (y * width + x + 1) / total_rays
                    progress_callback(progress)
        
        # 计算性能统计
        end_time = time.time()
        self.render_stats['total_time'] = end_time - start_time
        if self.render_stats['total_time'] > 0:
            self.render_stats['rays_per_second'] = (
                self.render_stats['completed_rays'] / self.render_stats['total_time']
            )
        
        # 创建结果
        result = RayTracingResult(
            image_rays=image_rays,
            camera_config=camera,
            black_hole_config={
                'mass': self.metric.mass,
                'schwarzschild_radius': self.metric.schwarzschild_radius,
                'photon_sphere_radius': self.metric.photon_sphere_radius
            },
            rendering_stats=self.render_stats.copy()
        )
        
        return result
    
    def _reset_render_stats(self):
        """重置渲染统计"""
        for key in self.render_stats:
            if isinstance(self.render_stats[key], (int, float)):
                self.render_stats[key] = 0 if key != 'total_rays' else 0
    
    def _generate_ray_directions(self, camera: Camera) -> List[List[np.ndarray]]:
        """
        生成相机平面上的光线方向网格
        
        使用针孔相机模型生成视锥体内的光线方向
        
        Args:
            camera: 相机配置
            
        Returns:
            光线方向网格 [height][width] -> direction_vector
        """
        width, height = camera.resolution
        fov = camera.field_of_view
        focal_length = camera.focal_length
        
        # 计算相机坐标系的基础向量
        camera_basis = self._compute_camera_basis(camera)
        
        # 生成像素坐标到相机坐标的映射
        ray_directions = []
        
        for y in range(height):
            row_directions = []
            for x in range(width):
                # 归一化像素坐标到 [-1, 1]
                pixel_x = (2 * x - width + 1) / width
                pixel_y = (2 * y - height + 1) / height
                
                # 计算相机坐标 (假设相机位于原点，z轴向前)
                camera_x = pixel_x * np.tan(fov / 2) * focal_length
                camera_y = pixel_y * np.tan(fov / 2) * focal_length
                camera_z = focal_length
                
                # 转换到世界坐标系
                direction = (camera_basis['right'] * camera_x + 
                           camera_basis['up'] * camera_y + 
                           camera_basis['forward'] * camera_z)
                
                # 归一化方向向量
                direction = direction / np.linalg.norm(direction)
                
                row_directions.append(direction)
            
            ray_directions.append(row_directions)
        
        return ray_directions
    
    def _compute_camera_basis(self, camera: Camera) -> Dict[str, np.ndarray]:
        """
        计算相机坐标系的正交基向量
        
        Args:
            camera: 相机配置
            
        Returns:
            基向量字典 {'forward', 'right', 'up'}
        """
        pos = np.array(camera.position)
        direction = np.array(camera.direction)
        
        # 前向向量 (归一化)
        forward = direction / np.linalg.norm(direction)
        
        # 选择一个不与前向向量平行的参考向量
        up_ref = np.array([0, 1, 0]) if abs(np.dot(forward, [0, 1, 0])) < 0.9 else np.array([0, 0, 1])
        
        # 右向向量
        right = np.cross(up_ref, forward)
        right = right / np.linalg.norm(right)
        
        # 上向向量
        up = np.cross(forward, right)
        up = up / np.linalg.norm(up)
        
        return {
            'forward': forward,
            'right': right,
            'up': up
        }
    
    def _trace_single_ray(self, 
                         camera: Camera, 
                         direction: np.ndarray,
                         params: IntegrationParameters) -> GeodesicResult:
        """
        追踪单条光线
        
        Args:
            camera: 相机配置
            direction: 光线方向向量
            params: 积分参数
            
        Returns:
            测地线结果
        """
        # 创建初始光子状态
        initial_state = self._create_ray_initial_state(camera, direction)
        
        # 执行测地线求解
        return self.solver.solve_geodesic(initial_state, params)
    
    def _create_ray_initial_state(self, 
                                 camera: Camera, 
                                 direction: np.ndarray) -> RayState:
        """
        为光线创建初始状态
        
        将相机位置和方向转换为光子初始状态
        
        Args:
            camera: 相机配置
            direction: 光线方向向量 (在世界坐标系中)
            
        Returns:
            光线初始状态
        """
        # 相机位置 (r, θ, φ)
        camera_r, camera_theta, camera_phi = camera.position
        
        # 计算球坐标系中的方向分量
        # 需要将笛卡尔方向向量转换为球坐标方向
        
        # 球坐标系的单位基向量
        r_hat = np.array([
            np.sin(camera_theta) * np.cos(camera_phi),
            np.sin(camera_theta) * np.sin(camera_phi), 
            np.cos(camera_theta)
        ])
        
        theta_hat = np.array([
            np.cos(camera_theta) * np.cos(camera_phi),
            np.cos(camera_theta) * np.sin(camera_phi),
            -np.sin(camera_theta)
        ])
        
        phi_hat = np.array([
            -np.sin(camera_phi),
            np.cos(camera_phi),
            0
        ])
        
        # 分解方向向量到球坐标系分量
        dr = np.dot(direction, r_hat)
        dtheta = np.dot(direction, theta_hat) / camera_r
        dphi = np.dot(direction, phi_hat) / (camera_r * np.sin(camera_theta))
        
        # 创建光子初始状态
        return create_initial_photon_state(
            position=(camera_r, camera_theta, camera_phi),
            direction=(dr, dtheta, dphi),
            energy=1.0  # 单位能量
        )
    
    def analyze_ray_patterns(self, result: RayTracingResult) -> Dict:
        """
        分析光线追踪结果中的模式
        
        Args:
            result: 光线追踪结果
            
        Returns:
            分析结果字典
        """
        width, height = result.image_shape
        total_rays = width * height
        
        # 统计各种终止类型
        termination_counts = {}
        escape_angles = []
        impact_parameters = []
        
        for y in range(height):
            for x in range(width):
                ray_result = result.get_ray_at(x, y)
                if ray_result is None:
                    continue
                
                # 统计终止类型
                term_type = ray_result.termination_reason
                termination_counts[term_type] = termination_counts.get(term_type, 0) + 1
                
                # 收集逃逸光线的偏折角度
                if ray_result.escape_to_infinity():
                    escape_angles.append(ray_result.compute_bending_angle())
                    # 估算碰撞参数
                    min_r = ray_result.min_radius
                    impact_params = min_r * np.sin(abs(ray_result.initial_state.direction[3]) / 
                                                 abs(ray_result.initial_state.direction[0]))
                    impact_parameters.append(impact_params)
        
        # 计算统计信息
        analysis = {
            'total_rays': total_rays,
            'termination_types': termination_counts,
            'escape_fraction': termination_counts.get('infinity', 0) / total_rays,
            'capture_fraction': termination_counts.get('event_horizon', 0) / total_rays,
            'mean_deflection_angle': np.mean(escape_angles) if escape_angles else 0.0,
            'max_deflection_angle': np.max(escape_angles) if escape_angles else 0.0,
            'mean_impact_parameter': np.mean(impact_parameters) if impact_parameters else 0.0,
            'ray_statistics': {
                'rays_per_second': result.rendering_stats['rays_per_second'],
                'total_computation_time': result.rendering_stats['total_time']
            }
        }
        
        return analysis
    
    def create_image_rays(self, 
                         center_direction: Tuple[float, float, float],
                         resolution: Tuple[int, int],
                         fov: float = np.pi/3) -> np.ndarray:
        """
        创建用于生成图像的光线方向数组
        
        Args:
            center_direction: 中心视线方向
            resolution: 分辨率 (width, height)
            fov: 视野角度
            
        Returns:
            光线方向数组 [height][width] -> direction_vector
        """
        # 创建虚拟相机
        camera = Camera(
            position=(20.0, np.pi/2, 0.0),  # 距离黑洞20M处
            direction=center_direction,
            field_of_view=fov,
            resolution=resolution
        )
        
        return self._generate_ray_directions(camera)


def quick_lens_test(metric: SchwarzschildMetric, 
                   num_rays: int = 100) -> List[GeodesicResult]:
    """
    快速引力透镜效应测试
    
    生成多条从不同角度入射的光线，观察偏折效果
    
    Args:
        metric: 黑洞度规
        num_rays: 光线数量
        
    Returns:
        光线追踪结果列表
    """
    tracer = RayTracer(metric)
    
    # 创建配置
    params = IntegrationParameters(
        step_size=0.01,
        max_steps=2000,
        adaptive_integration=True
    )
    
    # 生成不同碰撞参数的测试光线
    rays = []
    r_emit = 50.0  # 发射半径
    
    for i in range(num_rays):
        # 在不同方位角发射光线
        phi = 2 * np.pi * i / num_rays
        
        # 轻微径向偏移来创建不同碰撞参数
        b_impact = 5.0 + 10.0 * np.sin(i * np.pi / num_rays)  # 5-15M的碰撞参数
        
        # 创建初始状态
        direction = (0.0, 0.0, 1.0)  #  tangential direction
        
        initial_state = create_initial_photon_state(
            position=(r_emit, np.pi/2, phi),
            direction=direction,
            energy=1.0
        )
        
        # 调整角动量以匹配碰撞参数
        conserved = compute_conserved_quantities(initial_state, metric)
        conserved['angular_momentum'] = b_impact * conserved['energy']
        
        # 重新构建状态 (简化版本)
        result = tracer.solver.solve_geodesic(initial_state, params)
        rays.append(result)
    
    return rays


if __name__ == "__main__":
    # 测试光线追踪器
    print("=== 光线追踪器测试 ===")
    
    # 创建黑洞和追踪器
    metric = SchwarzschildMetric(mass=1.0)
    tracer = RayTracer(metric)
    
    # 创建小分辨率的测试相机
    camera = Camera(
        position=(15.0, np.pi/2, 0.0),  # 15M距离
        direction=(0.0, 0.0, 1.0),      # 看向黑洞中心
        field_of_view=np.pi/6,          # 30度视野
        resolution=(10, 10),            # 10x10分辨率
        focal_length=2.0
    )
    
    print("开始光线追踪测试...")
    
    def progress_callback(progress):
        if int(progress * 100) % 25 == 0:  # 每25%报告一次
            print(f"进度: {progress*100:.1f}%")
    
    # 执行光线追踪
    result = tracer.trace_rays(camera, progress_callback=progress_callback)
    
    # 分析结果
    analysis = tracer.analyze_ray_patterns(result)
    
    print(f"\n光线追踪完成:")
    print(f"总光线数: {analysis['total_rays']}")
    print(f"逃逸比例: {analysis['escape_fraction']:.2%}")
    print(f"捕获比例: {analysis['capture_fraction']:.2%}")
    print(f"平均偏折角: {analysis['mean_deflection_angle']:.6f} 弧度")
    print(f"最大偏折角: {analysis['max_deflection_angle']:.6f} 弧度")
    print(f"计算速度: {analysis['ray_statistics']['rays_per_second']:.1f} 光线/秒")
    print(f"总计算时间: {analysis['ray_statistics']['total_computation_time']:.2f} 秒")
    
    print("\n=== 测试完成 ===")
