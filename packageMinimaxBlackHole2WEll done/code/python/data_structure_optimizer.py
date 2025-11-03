"""
数据结构和算法优化模块
专门针对黑洞物理计算的数据结构优化
"""

import numpy as np
from typing import List, Tuple, Dict, Optional, Union, Any
from dataclasses import dataclass
from collections import deque, defaultdict
import heapq
from enum import Enum
import time

try:
    import numba
    from numba import jit, prange, vectorize, float64, int64
    NUMBA_AVAILABLE = True
except ImportError:
    NUMBA_AVAILABLE = False
    print("Warning: Numba not available, JIT compilation optimizations disabled")


class DataStructureType(Enum):
    """数据结构类型枚举"""
    ARRAY_BASED = "array_based"
    LINKED_LIST = "linked_list"
    HEAP_BASED = "heap_based"
    HASH_TABLE = "hash_table"
    TREE_BASED = "tree_based"


@dataclass
class OptimizationProfile:
    """优化配置档案"""
    use_simd: bool = True
    cache_alignment: int = 64  # 缓存行大小
    prefetch_distance: int = 16
    batch_size: int = 256
    compression_threshold: float = 0.7
    enable_lazy_loading: bool = True


class CacheOptimizedDataContainer:
    """
    缓存优化的数据容器
    使用结构化数组和内存映射减少缓存未命中
    """
    
    def __init__(self, max_size: int = 10000, dtype: str = 'float64'):
        self.max_size = max_size
        self.dtype = dtype
        self.size = 0
        
        # 使用连续的numpy数组，缓存友好
        self.positions = np.zeros((max_size, 3), dtype=dtype)
        self.velocities = np.zeros((max_size, 3), dtype=dtype)
        self.scalars = np.zeros((max_size, 4), dtype=dtype)  # lambda, time, affine, extra
        
        # 索引优化
        self.active_indices = np.arange(max_size, dtype=np.int32)
        self.free_indices = deque()
        
        # 初始化空闲索引列表
        for i in range(max_size):
            self.free_indices.append(i)
    
    def allocate(self) -> int:
        """分配一个槽位"""
        if not self.free_indices:
            raise MemoryError("数据容器已满")
        
        idx = self.free_indices.popleft()
        self.size += 1
        return idx
    
    def deallocate(self, idx: int) -> None:
        """释放一个槽位"""
        if 0 <= idx < self.max_size:
            self.free_indices.append(idx)
            self.size -= 1
            
            # 清理数据
            self.positions[idx] = 0
            self.velocities[idx] = 0
            self.scalars[idx] = 0
    
    def store_point(self, idx: int, position: np.ndarray, 
                   velocity: np.ndarray, lambda_val: float, 
                   time_val: float) -> None:
        """存储一个轨迹点"""
        if idx >= self.max_size:
            raise IndexError("索引超出范围")
        
        self.positions[idx] = position
        self.velocities[idx] = velocity
        self.scalars[idx, 0] = lambda_val
        self.scalars[idx, 1] = time_val
    
    def get_point(self, idx: int) -> Tuple[np.ndarray, np.ndarray, float, float]:
        """获取一个轨迹点"""
        if idx >= self.max_size:
            raise IndexError("索引超出范围")
        
        return (self.positions[idx], 
                self.velocities[idx], 
                self.scalars[idx, 0], 
                self.scalars[idx, 1])
    
    def batch_operations(self, indices: List[int], operation: str = 'distance'):
        """批量操作优化"""
        if operation == 'distance':
            return self._batch_distance_calculation(indices)
        elif operation == 'magnitude':
            return self._batch_magnitude_calculation(indices)
        elif operation == 'normalize':
            return self._batch_normalize_calculation(indices)
        else:
            raise ValueError(f"不支持的批量操作: {operation}")
    
    def _batch_distance_calculation(self, indices: List[int]) -> np.ndarray:
        """批量距离计算"""
        if len(indices) < 2:
            return np.array([0.0])
        
        positions = self.positions[indices[:-1]]
        next_positions = self.positions[indices[1:]]
        
        # 向量化距离计算
        diff = next_positions - positions
        distances = np.linalg.norm(diff, axis=1)
        
        return distances
    
    def _batch_magnitude_calculation(self, indices: List[int]) -> np.ndarray:
        """批量模长计算"""
        velocities = self.velocities[indices]
        magnitudes = np.linalg.norm(velocities, axis=1)
        return magnitudes
    
    def _batch_normalize_calculation(self, indices: List[int]) -> None:
        """批量归一化计算"""
        velocities = self.velocities[indices]
        norms = np.linalg.norm(velocities, axis=1, keepdims=True)
        
        # 避免除零
        norms[norms == 0] = 1
        self.velocities[indices] = velocities / norms


class FastGeodesicCalculator:
    """
    快速测地线计算器
    使用预计算和缓存优化计算性能
    """
    
    def __init__(self, profile: OptimizationProfile):
        self.profile = profile
        self.cache = {}
        self.precomputed_values = {}
        
        # 预计算常用的数学常数
        self.constants = {
            'pi': np.pi,
            'two_pi': 2 * np.pi,
            'sqrt_pi': np.sqrt(np.pi),
            'inv_sqrt_pi': 1.0 / np.sqrt(np.pi)
        }
        
        # 预计算单位球面点
        if profile.use_simd:
            self._precompute_spherical_basis()
    
    def _precompute_spherical_basis(self) -> None:
        """预计算球面基向量"""
        # 生成均匀分布的球面点
        n_points = 1000
        theta = np.arccos(1 - 2 * np.random.random(n_points))
        phi = 2 * np.pi * np.random.random(n_points)
        
        self.spherical_points = np.column_stack([
            np.sin(theta) * np.cos(phi),
            np.sin(theta) * np.sin(phi),
            np.cos(theta)
        ])
        
        # 预计算对应的柱坐标
        self.cylindrical_points = np.column_stack([
            np.sqrt(self.spherical_points[:, 0]**2 + self.spherical_points[:, 1]**2),
            np.atan2(self.spherical_points[:, 1], self.spherical_points[:, 0]),
            self.spherical_points[:, 2]
        ])
    
    def _cache_key(self, *args) -> str:
        """生成缓存键"""
        return "|".join(str(arg) for arg in args)
    
    def calculate_christoffel_symbols_batch(self, r_values: np.ndarray, 
                                          theta_values: np.ndarray) -> np.ndarray:
        """批量计算克里斯托费尔符号"""
        cache_key = self._cache_key('christoffel', r_values.shape, theta_values.shape)
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        # 向量化计算
        r_inv = 1.0 / r_values
        r_inv_sq = r_inv * r_inv
        sin_theta = np.sin(theta_values)
        cos_theta = np.cos(theta_values)
        
        # 预计算常用组合
        rs_factor = np.outer(r_values, np.ones_like(theta_values))
        
        christoffel = np.zeros((len(r_values), len(theta_values), 4, 4, 4))
        
        # Γ^r_tt
        christoffel[:, :, 1, 0, 0] = np.outer(
            1.0 / (r_values**2) * (r_values - 2.0), 
            np.ones_like(theta_values)
        )
        
        # Γ^r_rr
        christoffel[:, :, 1, 1, 1] = -np.outer(
            1.0 / (r_values * (r_values - 2.0)), 
            np.ones_like(theta_values)
        )
        
        # Γ^r_θθ
        christoffel[:, :, 1, 2, 2] = -np.outer(
            r_values - 2.0, 
            np.ones_like(theta_values)
        )
        
        # Γ^r_φφ
        christoffel[:, :, 1, 3, 3] = -np.outer(
            (r_values - 2.0) * sin_theta**2, 
            np.ones_like(theta_values)
        )
        
        # Γ^t_rt
        christoffel[:, :, 0, 1, 0] = np.outer(
            1.0 / (r_values * (r_values - 2.0)), 
            np.ones_like(theta_values)
        )
        
        # Γ^θ_rθ
        christoffel[:, :, 2, 1, 2] = np.outer(
            1.0 / r_values, 
            np.ones_like(theta_values)
        )
        
        # Γ^θ_φφ
        christoffel[:, :, 2, 3, 3] = -np.outer(
            np.ones_like(r_values), 
            sin_theta * cos_theta
        )
        
        # Γ^φ_rφ
        christoffel[:, :, 3, 1, 3] = np.outer(
            1.0 / r_values, 
            np.ones_like(theta_values)
        )
        
        # Γ^φ_θφ
        christoffel[:, :, 3, 2, 3] = np.outer(
            np.ones_like(r_values), 
            1.0 / np.tan(theta_values)
        )
        
        self.cache[cache_key] = christoffel
        return christoffel
    
    def integrate_geodesic_fast(self, initial_conditions: np.ndarray,
                               time_steps: np.ndarray,
                               black_hole_mass: float) -> np.ndarray:
        """快速测地线积分"""
        n_steps = len(time_steps)
        n_rays = len(initial_conditions)
        
        # 使用Numba JIT编译优化
        if NUMBA_AVAILABLE:
            return self._jit_integrate_geodesic(initial_conditions, time_steps, black_hole_mass)
        else:
            return self._python_integrate_geodesic(initial_conditions, time_steps, black_hole_mass)
    
    @staticmethod
    @jit(nopython=True, parallel=True)
    def _jit_integrate_geodesic(initial_conditions, time_steps, black_hole_mass):
        """JIT编译的测地线积分"""
        n_steps = len(time_steps)
        n_rays = len(initial_conditions)
        results = np.zeros((n_rays, n_steps, 6))  # [ray, step, (t, r, theta, phi, dt, dr)]
        
        G = 6.67430e-11
        c = 299792458.0
        rs = 2.0 * G * black_hole_mass / (c * c)
        
        for i in prange(n_rays):
            t, r, theta, phi = initial_conditions[i]
            dt_dlambda, dr_dlambda = 1.0, 0.0
            
            for j in range(n_steps):
                dt = time_steps[j]
                
                # 存储当前状态
                results[i, j, 0] = t
                results[i, j, 1] = r
                results[i, j, 2] = theta
                results[i, j, 3] = phi
                results[i, j, 4] = dt_dlambda
                results[i, j, 5] = dr_dlambda
                
                # 计算加速度（简化版本）
                if r > rs * 1.01:
                    accel_r = -G * black_hole_mass / (r * r * c * c)
                    dr_dlambda += accel_r * dt
                    dt_dlambda = 1.0  # 保持单位
                
                # 更新位置
                r += dr_dlambda * dt
                t += dt_dlambda * dt
                
                # 检查数值稳定性
                if r <= rs or r > 1000.0 * rs:
                    break
        
        return results
    
    def _python_integrate_geodesic(self, initial_conditions, time_steps, black_hole_mass):
        """Python版本的测地线积分（备选方案）"""
        n_steps = len(time_steps)
        n_rays = len(initial_conditions)
        results = np.zeros((n_rays, n_steps, 6))
        
        G = 6.67430e-11
        c = 299792458.0
        rs = 2.0 * G * black_hole_mass / (c * c)
        
        for i in range(n_rays):
            t, r, theta, phi = initial_conditions[i]
            dt_dlambda, dr_dlambda = 1.0, 0.0
            
            for j in range(n_steps):
                dt = time_steps[j]
                
                # 存储当前状态
                results[i, j, 0] = t
                results[i, j, 1] = r
                results[i, j, 2] = theta
                results[i, j, 3] = phi
                results[i, j, 4] = dt_dlambda
                results[i, j, 5] = dr_dlambda
                
                # 计算加速度
                if r > rs * 1.01:
                    accel_r = -G * black_hole_mass / (r * r * c * c)
                    dr_dlambda += accel_r * dt
                
                # 更新位置
                r += dr_dlambda * dt
                t += dt_dlambda * dt
                
                # 检查数值稳定性
                if r <= rs or r > 1000.0 * rs:
                    break
        
        return results


class AdaptiveMeshOptimizer:
    """
    自适应网格优化器
    动态调整计算网格以提高效率
    """
    
    def __init__(self, profile: OptimizationProfile):
        self.profile = profile
        self.mesh_levels = {}
        self.coarsening_threshold = 0.1
        self.refinement_threshold = 0.8
        
    def build_adaptive_mesh(self, 
                           points: np.ndarray, 
                           error_estimates: np.ndarray,
                           max_levels: int = 5) -> Dict[int, np.ndarray]:
        """构建自适应网格"""
        mesh = {0: points}  # 初始网格
        
        for level in range(max_levels):
            # 识别需要细化的区域
            refinement_indices = np.where(error_estimates > self.refinement_threshold)[0]
            
            if len(refinement_indices) == 0:
                break
            
            # 生成细化网格
            refined_points = self._refine_points(
                mesh[level], refinement_indices
            )
            
            if refined_points.size > 0:
                mesh[level + 1] = refined_points
            else:
                break
        
        return mesh
    
    def _refine_points(self, points: np.ndarray, indices: np.ndarray) -> np.ndarray:
        """细化点集"""
        refined_points = []
        
        for idx in indices:
            center = points[idx]
            # 在中心点周围生成细化点
            radius = 0.1
            angles = np.linspace(0, 2*np.pi, 8, endpoint=False)
            
            for angle in angles:
                offset = np.array([
                    radius * np.cos(angle),
                    radius * np.sin(angle),
                    radius * 0.1  # 较小的Z偏移
                ])
                refined_points.append(center + offset)
        
        return np.array(refined_points) if refined_points else np.array([]).reshape(0, 3)
    
    def coarsen_mesh(self, mesh: Dict[int, np.ndarray]) -> Dict[int, np.ndarray]:
        """网格粗化"""
        coarse_mesh = {}
        
        for level, points in mesh.items():
            if len(points) > 1000:  # 大网格才考虑粗化
                # 使用网格简化算法
                coarse_points = self._grid_simplification(points)
                coarse_mesh[level] = coarse_points
            else:
                coarse_mesh[level] = points
        
        return coarse_mesh
    
    def _grid_simplification(self, points: np.ndarray) -> np.ndarray:
        """网格简化算法"""
        if len(points) < 100:
            return points
        
        # 使用随机采样进行简化
        target_size = max(100, len(points) // 4)
        indices = np.random.choice(len(points), target_size, replace=False)
        return points[indices]


class SpaceTimeTree:
    """
    时空树数据结构
    用于高效的空间查询和邻近搜索
    """
    
    def __init__(self, max_points: int = 1000):
        self.max_points = max_points
        self.root = None
        self.point_count = 0
    
    class Node:
        def __init__(self, center: np.ndarray, radius: float):
            self.center = center
            self.radius = radius
            self.points = []
            self.children = []
            self.is_leaf = True
            self.depth = 0
        
        def contains_point(self, point: np.ndarray) -> bool:
            """检查点是否在节点范围内"""
            return np.linalg.norm(point - self.center) <= self.radius
    
    def insert_point(self, point: np.ndarray, data: Any) -> None:
        """插入点"""
        if self.root is None:
            self.root = self.Node(np.zeros(3), 10.0)
        
        self._insert_recursive(self.root, point, data, 0)
    
    def _insert_recursive(self, node: Node, point: np.ndarray, 
                         data: Any, depth: int) -> None:
        """递归插入点"""
        if not node.contains_point(point):
            return
        
        if node.is_leaf and len(node.points) < self.max_points:
            node.points.append((point, data))
        elif node.is_leaf and len(node.points) >= self.max_points:
            # 分裂节点
            self._split_node(node)
            self._insert_recursive(node, point, data, depth + 1)
        else:
            # 插入到子节点
            for child in node.children:
                if child.contains_point(point):
                    self._insert_recursive(child, point, data, depth + 1)
                    break
    
    def _split_node(self, node: Node) -> None:
        """分裂节点"""
        node.is_leaf = False
        node.children = []
        
        # 创建8个子节点（3D网格）
        for dx in [-1, 1]:
            for dy in [-1, 1]:
                for dz in [-1, 1]:
                    offset = node.radius * 0.5 * np.array([dx, dy, dz])
                    child_center = node.center + offset
                    child_radius = node.radius * 0.5
                    
                    child = self.Node(child_center, child_radius)
                    child.depth = node.depth + 1
                    node.children.append(child)
        
        # 重新分配现有点
        existing_points = node.points.copy()
        node.points.clear()
        
        for point, data in existing_points:
            self._insert_recursive(node, point, data, node.depth + 1)
    
    def query_range(self, center: np.ndarray, radius: float) -> List[Tuple[np.ndarray, Any]]:
        """范围查询"""
        if self.root is None:
            return []
        
        return self._query_recursive(self.root, center, radius)
    
    def _query_recursive(self, node: Node, center: np.ndarray, 
                        radius: float) -> List[Tuple[np.ndarray, Any]]:
        """递归范围查询"""
        results = []
        
        # 检查当前节点的点
        for point, data in node.points:
            if np.linalg.norm(point - center) <= radius:
                results.append((point, data))
        
        # 递归查询子节点
        if not node.is_leaf:
            for child in node.children:
                if self._node_intersects_sphere(child, center, radius):
                    results.extend(self._query_recursive(child, center, radius))
        
        return results
    
    def _node_intersects_sphere(self, node: Node, center: np.ndarray, radius: float) -> bool:
        """检查节点是否与球体相交"""
        distance = np.linalg.norm(node.center - center)
        return distance <= node.radius + radius


class PerformanceBenchmark:
    """
    性能基准测试器
    用于测试和比较不同数据结构的性能
    """
    
    def __init__(self):
        self.benchmarks = {}
        
    def benchmark_data_structure(self, 
                                name: str,
                                test_function: callable,
                                test_sizes: List[int],
                                iterations: int = 10) -> Dict[str, Any]:
        """基准测试数据结构"""
        results = {
            'name': name,
            'sizes': test_sizes,
            'times': [],
            'memory_usage': [],
            'operations_per_second': []
        }
        
        for size in test_sizes:
            size_results = []
            memory_results = []
            
            for _ in range(iterations):
                start_time = time.time()
                start_memory = self._get_memory_usage()
                
                test_function(size)
                
                end_time = time.time()
                end_memory = self._get_memory_usage()
                
                size_results.append(end_time - start_time)
                memory_results.append(end_memory - start_memory)
            
            avg_time = np.mean(size_results)
            avg_memory = np.mean(memory_results)
            
            results['times'].append(avg_time)
            results['memory_usage'].append(avg_memory)
            results['operations_per_second'].append(size / avg_time if avg_time > 0 else 0)
        
        self.benchmarks[name] = results
        return results
    
    def _get_memory_usage(self) -> float:
        """获取内存使用量（MB）"""
        import psutil
        process = psutil.Process()
        return process.memory_info().rss / (1024 * 1024)
    
    def compare_benchmarks(self) -> Dict[str, Any]:
        """比较所有基准测试结果"""
        comparison = {
            'fastest_operations': {},
            'lowest_memory': {},
            'best_scalability': {}
        }
        
        if not self.benchmarks:
            return comparison
        
        names = list(self.benchmarks.keys())
        
        # 找出最快操作的测试
        avg_ops = {name: np.mean(bench['operations_per_second']) 
                  for name, bench in self.benchmarks.items()}
        comparison['fastest_operations'] = max(avg_ops, key=avg_ops.get)
        
        # 找出内存使用最低的测试
        avg_memory = {name: np.mean(bench['memory_usage']) 
                     for name, bench in self.benchmarks.items()}
        comparison['lowest_memory'] = min(avg_memory, key=avg_memory.get)
        
        return comparison


# 全局性能基准测试器实例
_global_benchmark = PerformanceBenchmark()

def benchmark_data_structure(name: str, test_sizes: List[int] = [100, 1000, 10000]):
    """数据结构的基准测试装饰器"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            return _global_benchmark.benchmark_data_structure(
                name, lambda size: func(size), test_sizes
            )
        return wrapper
    return decorator


if __name__ == "__main__":
    # 测试数据结构和算法优化
    print("数据结构和算法优化模块测试")
    
    # 测试缓存优化的数据容器
    container = CacheOptimizedDataContainer(max_size=1000)
    
    # 分配和存储测试
    indices = []
    for i in range(10):
        idx = container.allocate()
        indices.append(idx)
        
        # 生成随机数据
        position = np.random.randn(3)
        velocity = np.random.randn(3)
        container.store_point(idx, position, velocity, i * 0.1, i * 0.05)
    
    print(f"已分配槽位: {indices}")
    print(f"容器大小: {container.size}")
    
    # 批量操作测试
    distances = container.batch_operations(indices, 'distance')
    print(f"批量距离计算结果: {distances}")
    
    # 测试快速测地线计算器
    profile = OptimizationProfile(use_simd=True)
    calculator = FastGeodesicCalculator(profile)
    
    # 测试预计算
    r_values = np.array([1.0, 2.0, 3.0, 5.0, 10.0])
    theta_values = np.array([0.0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi])
    
    start_time = time.time()
    christoffel = calculator.calculate_christoffel_symbols_batch(r_values, theta_values)
    batch_time = time.time() - start_time
    
    print(f"批量克里斯托费尔符号计算耗时: {batch_time:.6f}秒")
    print(f"结果形状: {christoffel.shape}")
    
    # 测试时空树
    tree = SpaceTimeTree(max_points=5)
    
    # 插入随机点
    for i in range(20):
        point = np.random.randn(3) * 5
        tree.insert_point(point, f"point_{i}")
    
    # 范围查询测试
    query_center = np.array([0, 0, 0])
    query_radius = 2.0
    results = tree.query_range(query_center, query_radius)
    
    print(f"范围查询结果: 找到 {len(results)} 个点")
    
    # 性能基准测试
    def test_array_operations(size):
        arr = np.random.randn(size, 3)
        for _ in range(10):
            np.linalg.norm(arr, axis=1)
    
    benchmark_result = benchmark_data_structure("array_operations")(
        test_array_operations, [1000, 5000, 10000]
    )
    
    print("基准测试结果:")
    for key, value in benchmark_result.items():
        print(f"  {key}: {value}")
    
    print("数据结构和算法优化模块测试完成")