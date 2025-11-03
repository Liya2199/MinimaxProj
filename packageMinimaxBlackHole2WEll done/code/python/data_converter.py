"""
数据结构转换模块
实现C++数据结构和Python对象之间的转换
"""

import ctypes
import numpy as np
from typing import Any, Dict, List, Union, Optional, Tuple, Callable
from dataclasses import dataclass, asdict
import logging
import math

# 日志记录
logger = logging.getLogger(__name__)


@dataclass
class Vector3D:
    """3D向量数据结构"""
    x: float
    y: float
    z: float
    
    def __post_init__(self):
        """后处理验证"""
        if not all(isinstance(getattr(self, attr), (int, float)) for attr in ['x', 'y', 'z']):
            raise TypeError("Vector3D的分量必须是数字类型")
    
    def to_array(self) -> List[float]:
        """转换为数组"""
        return [self.x, self.y, self.z]
    
    @classmethod
    def from_array(cls, arr: List[float]):
        """从数组创建"""
        if len(arr) != 3:
            raise ValueError("数组长度必须为3")
        return cls(arr[0], arr[1], arr[2])
    
    def magnitude(self) -> float:
        """计算向量模长"""
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def normalize(self):
        """标准化向量"""
        mag = self.magnitude()
        if mag > 0:
            self.x /= mag
            self.y /= mag
            self.z /= mag
        return self


@dataclass
class Ray:
    """光线数据结构"""
    position: Vector3D
    direction: Vector3D
    wavelength: float = 1.0  # 波长
    intensity: float = 1.0   # 强度
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'position': self.position.to_array(),
            'direction': self.direction.to_array(),
            'wavelength': self.wavelength,
            'intensity': self.intensity
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """从字典创建"""
        return cls(
            Vector3D.from_array(data['position']),
            Vector3D.from_array(data['direction']),
            data.get('wavelength', 1.0),
            data.get('intensity', 1.0)
        )


@dataclass
class GeodesicPoint:
    """测地线点"""
    position: Vector3D
    time: float
    affine_parameter: float
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'position': self.position.to_array(),
            'time': self.time,
            'affine_parameter': self.affine_parameter
        }


@dataclass
class GeodesicResult:
    """测地线计算结果"""
    points: List[GeodesicPoint]
    total_time: float
    status: str  # SUCCESS, ERROR, TIMEOUT等
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'points': [point.to_dict() for point in self.points],
            'total_time': self.total_time,
            'status': self.status
        }


class DataConverter:
    """
    数据转换器类
    提供C++和Python数据结构之间的转换功能
    """
    
    def __init__(self):
        """初始化数据转换器"""
        self._vector3d_size = ctypes.sizeof(ctypes.c_double) * 3
        self._ray_size = ctypes.sizeof(ctypes.c_double) * 7  # 3位置 + 3方向 + 1波长
        self._logger = logging.getLogger(__name__)
    
    def python_to_cpp_vector3(self, vector: Union[Vector3D, List[float], np.ndarray]) -> ctypes.Array:
        """
        将Python Vector3D转换为C++数组
        
        Args:
            vector: 输入向量
            
        Returns:
            C++ double数组
        """
        if isinstance(vector, Vector3D):
            data = vector.to_array()
        elif isinstance(vector, (list, tuple)):
            if len(vector) != 3:
                raise ValueError("向量长度必须为3")
            data = [float(x) for x in vector]
        elif isinstance(vector, np.ndarray):
            if vector.shape != (3,):
                raise ValueError("numpy数组形状必须为(3,)")
            data = vector.astype(float).tolist()
        else:
            raise TypeError(f"不支持的向量类型: {type(vector)}")
        
        # 创建C++数组
        cpp_array = (ctypes.c_double * 3)(*data)
        return cpp_array
    
    def cpp_to_python_vector3(self, cpp_array: ctypes.Array) -> Vector3D:
        """
        将C++数组转换为Python Vector3D
        
        Args:
            cpp_array: C++ double数组
            
        Returns:
            Python Vector3D对象
        """
        if len(cpp_array) < 3:
            raise ValueError("C++数组长度至少为3")
        
        return Vector3D(float(cpp_array[0]), float(cpp_array[1]), float(cpp_array[2]))
    
    def python_to_cpp_ray(self, ray: Union[Ray, Dict[str, Any], List[float]]) -> ctypes.Array:
        """
        将Python Ray转换为C++数组
        
        Args:
            ray: 输入光线
            
        Returns:
            C++ double数组
        """
        if isinstance(ray, Ray):
            data = [
                ray.position.x, ray.position.y, ray.position.z,
                ray.direction.x, ray.direction.y, ray.direction.z,
                ray.wavelength
            ]
        elif isinstance(ray, dict):
            pos = ray['position']
            dir_vec = ray['direction']
            wavelength = ray.get('wavelength', 1.0)
            data = [
                float(pos[0]), float(pos[1]), float(pos[2]),
                float(dir_vec[0]), float(dir_vec[1]), float(dir_vec[2]),
                float(wavelength)
            ]
        elif isinstance(ray, (list, tuple)):
            if len(ray) < 7:
                raise ValueError("光线数组长度至少为7（3位置+3方向+1波长）")
            data = [float(x) for x in ray[:7]]
        else:
            raise TypeError(f"不支持的光线类型: {type(ray)}")
        
        # 创建C++数组
        cpp_array = (ctypes.c_double * 7)(*data)
        return cpp_array
    
    def cpp_to_python_ray(self, cpp_array: ctypes.Array) -> Ray:
        """
        将C++数组转换为Python Ray
        
        Args:
            cpp_array: C++ double数组
            
        Returns:
            Python Ray对象
        """
        if len(cpp_array) < 7:
            raise ValueError("C++数组长度至少为7")
        
        position = Vector3D(float(cpp_array[0]), float(cpp_array[1]), float(cpp_array[2]))
        direction = Vector3D(float(cpp_array[3]), float(cpp_array[4]), float(cpp_array[5]))
        wavelength = float(cpp_array[6]) if len(cpp_array) > 6 else 1.0
        
        return Ray(position, direction, wavelength)
    
    def python_list_to_cpp_array(self, data_list: List[Any], element_type: str = 'double') -> ctypes.Array:
        """
        将Python列表转换为C++数组
        
        Args:
            data_list: Python数据列表
            element_type: 元素类型
            
        Returns:
            C++数组
        """
        if element_type == 'double':
            ctype = ctypes.c_double
        elif element_type == 'float':
            ctype = ctypes.c_float
        elif element_type == 'int':
            ctype = ctypes.c_int
        else:
            raise ValueError(f"不支持的元素类型: {element_type}")
        
        # 转换为指定类型
        converted_data = [ctype(x) for x in data_list]
        cpp_array = (ctype * len(converted_data))(*converted_data)
        return cpp_array
    
    def cpp_array_to_python_list(self, cpp_array: ctypes.Array, length: Optional[int] = None) -> List[float]:
        """
        将C++数组转换为Python列表
        
        Args:
            cpp_array: C++数组
            length: 数组长度
            
        Returns:
            Python列表
        """
        actual_length = length if length is not None else len(cpp_array)
        if actual_length > len(cpp_array):
            raise ValueError(f"请求的长度 {actual_length} 超过数组实际长度 {len(cpp_array)}")
        
        return [float(cpp_array[i]) for i in range(actual_length)]
    
    def python_batch_to_cpp(self, rays: List[Union[Ray, Dict, List[float]]]) -> Tuple[ctypes.Array, ctypes.Array]:
        """
        将Python光线批次转换为C++数组
        
        Args:
            rays: 光线列表
            
        Returns:
            位置数组和方向数组的元组
        """
        if not rays:
            raise ValueError("光线列表不能为空")
        
        ray_count = len(rays)
        
        # 分配C++数组
        position_array = (ctypes.c_double * (ray_count * 3))()
        direction_array = (ctypes.c_double * (ray_count * 3))()
        
        # 填充数据
        for i, ray in enumerate(rays):
            if isinstance(ray, Ray):
                pos = ray.position.to_array()
                dir_vec = ray.direction.to_array()
            elif isinstance(ray, dict):
                pos = ray['position']
                dir_vec = ray['direction']
            elif isinstance(ray, (list, tuple)):
                if len(ray) < 6:
                    raise ValueError(f"第{i}条光线数组长度至少为6")
                pos = ray[:3]
                dir_vec = ray[3:6]
            else:
                raise TypeError(f"第{i}条光线类型不支持: {type(ray)}")
            
            # 填充位置数据
            for j in range(3):
                position_array[i * 3 + j] = float(pos[j])
            
            # 填充方向数据
            for j in range(3):
                direction_array[i * 3 + j] = float(dir_vec[j])
        
        return position_array, direction_array
    
    def cpp_batch_to_python(self, result_array: ctypes.Array, ray_count: int, points_per_ray: int) -> List[GeodesicResult]:
        """
        将C++批次结果转换为Python对象
        
        Args:
            result_array: C++结果数组
            ray_count: 光线数量
            points_per_ray: 每条光线点数
            
        Returns:
            测地线结果列表
        """
        results = []
        
        for i in range(ray_count):
            points = []
            
            # 提取每条光线的点
            for j in range(points_per_ray):
                idx = i * points_per_ray + j
                if idx * 4 + 3 < len(result_array):  # 每个点4个值(x,y,z,time)
                    x = result_array[idx * 4 + 0]
                    y = result_array[idx * 4 + 1]
                    z = result_array[idx * 4 + 2]
                    time = result_array[idx * 4 + 3]
                    
                    # 检查是否为有效点（使用哨兵值）
                    if abs(x) < 1e10 and abs(y) < 1e10 and abs(z) < 1e10:
                        point = GeodesicPoint(
                            Vector3D(x, y, z),
                            time,
                            j * 0.01  # 假设参数步长
                        )
                        points.append(point)
                    else:
                        break  # 遇到无效点，停止读取
            
            # 创建结果对象
            if points:
                result = GeodesicResult(
                    points=points,
                    total_time=points[-1].time if points else 0.0,
                    status="SUCCESS"
                )
            else:
                result = GeodesicResult(
                    points=[],
                    total_time=0.0,
                    status="ERROR"
                )
            
            results.append(result)
        
        return results
    
    def numpy_to_cpp(self, array: np.ndarray) -> ctypes.Array:
        """
        将numpy数组转换为C++数组
        
        Args:
            array: numpy数组
            
        Returns:
            C++数组
        """
        if array.dtype == np.float64:
            ctype = ctypes.c_double
        elif array.dtype == np.float32:
            ctype = ctypes.c_float
        elif array.dtype == np.int32:
            ctype = ctypes.c_int
        elif array.dtype == np.int64:
            ctype = ctypes.c_longlong
        else:
            raise ValueError(f"不支持的numpy数据类型: {array.dtype}")
        
        # 创建C++数组并复制数据
        cpp_array = (ctype * array.size)()
        for i, val in enumerate(array.flat):
            cpp_array[i] = ctype(val)
        
        return cpp_array
    
    def cpp_to_numpy(self, cpp_array: ctypes.Array, shape: Tuple[int, ...]) -> np.ndarray:
        """
        将C++数组转换为numpy数组
        
        Args:
            cpp_array: C++数组
            shape: 目标形状
            
        Returns:
            numpy数组
        """
        total_size = np.prod(shape)
        if total_size != len(cpp_array):
            raise ValueError(f"数组大小不匹配: 请求{total_size}，实际{len(cpp_array)}")
        
        # 根据数组类型推断numpy类型
        if hasattr(ctypes, 'c_double') and isinstance(cpp_array[0], ctypes.c_double):
            dtype = np.float64
        elif hasattr(ctypes, 'c_float') and isinstance(cpp_array[0], ctypes.c_float):
            dtype = np.float32
        elif hasattr(ctypes, 'c_int') and isinstance(cpp_array[0], ctypes.c_int):
            dtype = np.int32
        else:
            dtype = np.float64  # 默认类型
        
        # 创建numpy数组并复制数据
        array_data = np.array([float(x) for x in cpp_array], dtype=dtype)
        return array_data.reshape(shape)


# 便捷转换函数
def convert_to_python(data: Any) -> Any:
    """
    将C++数据转换为Python对象
    
    Args:
        data: 输入数据
        
    Returns:
        转换后的Python对象
    """
    converter = DataConverter()
    return converter.cpp_to_python_vector3(data) if isinstance(data, ctypes.Array) else data


def convert_to_cpp(data: Any) -> ctypes.Array:
    """
    将Python对象转换为C++数组
    
    Args:
        data: 输入数据
        
    Returns:
        转换后的C++数组
    """
    converter = DataConverter()
    return converter.python_to_cpp_vector3(data)


# 数据验证函数
def validate_vector3(data: Any) -> bool:
    """验证3D向量数据"""
    if isinstance(data, (list, tuple)):
        return len(data) == 3 and all(isinstance(x, (int, float)) for x in data)
    elif isinstance(data, Vector3D):
        return True
    elif isinstance(data, np.ndarray):
        return data.shape == (3,) and np.issubdtype(data.dtype, np.number)
    return False


def validate_ray(data: Any) -> bool:
    """验证光线数据"""
    if isinstance(data, Ray):
        return True
    elif isinstance(data, dict):
        return (validate_vector3(data.get('position')) and 
                validate_vector3(data.get('direction')))
    elif isinstance(data, (list, tuple)):
        return len(data) >= 6 and all(isinstance(x, (int, float)) for x in data[:6])
    return False