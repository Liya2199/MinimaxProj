/**
 * @file PythonBindings.h
 * @brief Python绑定C接口头文件
 * @version 1.0.0
 * @date 2025-10-30
 */

#ifndef PYTHON_BINDINGS_H
#define PYTHON_BINDINGS_H

#include "BlackHolePhysicsEngine.h"
#include <Python.h>
#include <numpy/arrayobject.h>

namespace BlackHolePhysics {
namespace PythonBindings {

// =============================================================================
// Python对象转换工具
// =============================================================================

/**
 * @brief Python list/array 到 Vector4 的转换
 */
template<typename T>
Vector4<T> py_list_to_vector4(PyObject* py_list, const std::string& name) {
    if (!PyList_Check(py_list)) {
        throw std::invalid_argument(name + " must be a Python list");
    }
    
    Py_ssize_t size = PyList_Size(py_list);
    if (size != 4) {
        throw std::invalid_argument(name + " must have exactly 4 elements");
    }
    
    Vector4<T> result;
    for (Py_ssize_t i = 0; i < 4; ++i) {
        PyObject* item = PyList_GetItem(py_list, i);
        if (!PyNumber_Check(item)) {
            throw std::invalid_argument(name + " elements must be numbers");
        }
        result[i] = PyFloat_AsDouble(item);
    }
    
    return result;
}

/**
 * @brief Vector4 到 Python list 的转换
 */
template<typename T>
PyObject* vector4_to_py_list(const Vector4<T>& vec) {
    PyObject* py_list = PyList_New(4);
    for (size_t i = 0; i < 4; ++i) {
        PyList_SetItem(py_list, i, PyFloat_FromDouble(vec[i]));
    }
    return py_list;
}

/**
 * @brief GeodesicState 到 Python dict 的转换
 */
PyObject* geodesic_state_to_py_dict(const GeodesicState& state) {
    PyObject* py_dict = PyDict_New();
    
    // 位置
    PyDict_SetItemString(py_dict, "position", vector4_to_py_list(state.position));
    
    // 速度
    PyDict_SetItemString(py_dict, "velocity", vector4_to_py_list(state.velocity));
    
    // 仿射参数
    PyDict_SetItemString(py_dict, "affine_parameter", 
                        PyFloat_FromDouble(state.affine_parameter));
    
    return py_dict;
}

/**
 * @brief PhysicsConfig 到 Python dict 的转换
 */
PyObject* config_to_py_dict(const PhysicsConfig& config) {
    PyObject* py_dict = PyDict_New();
    
    PyDict_SetItemString(py_dict, "black_hole_mass", 
                        PyFloat_FromDouble(config.black_hole_mass));
    PyDict_SetItemString(py_dict, "tolerance", 
                        PyFloat_FromDouble(config.tolerance));
    PyDict_SetItemString(py_dict, "initial_step", 
                        PyFloat_FromDouble(config.initial_step));
    PyDict_SetItemString(py_dict, "min_step", 
                        PyFloat_FromDouble(config.min_step));
    PyDict_SetItemString(py_dict, "max_step", 
                        PyFloat_FromDouble(config.max_step));
    PyDict_SetItemString(py_dict, "adaptive_stepping", 
                        PyBool_FromLong(config.adaptive_stepping));
    PyDict_SetItemString(py_dict, "energy_conservation", 
                        PyBool_FromLong(config.energy_conservation));
    
    return py_dict;
}

// =============================================================================
// 异常处理
// =============================================================================

/**
 * @brief 将C++异常转换为Python异常
 */
void translate_exception(const std::exception& e) {
    if (dynamic_cast<const NumericalInstabilityException*>(&e)) {
        PyErr_SetString(PyExc_RuntimeError, e.what());
    } else if (dynamic_cast<const UnitConversionException*>(&e)) {
        PyErr_SetString(PyExc_ValueError, e.what());
    } else if (dynamic_cast<const BoundaryConditionException*>(&e)) {
        PyErr_SetString(PyExc_ValueError, e.what());
    } else {
        PyErr_SetString(PyExc_RuntimeError, e.what());
    }
}

// =============================================================================
// Python包装器函数声明
// =============================================================================

// 引擎管理函数
extern "C" {
    /**
     * @brief 创建黑洞物理引擎
     * @param mass 黑洞质量 (几何单位)
     * @return 引擎指针
     */
    void* create_engine(double mass);
    
    /**
     * @brief 销毁黑洞物理引擎
     * @param engine 引擎指针
     */
    void destroy_engine(void* engine);
    
    /**
     * @brief 设置物理参数配置
     * @param engine 引擎指针
     * @param config_dict 配置字典
     * @return 成功返回0，失败返回-1
     */
    int set_config(void* engine, PyObject* config_dict);
    
    /**
     * @brief 获取物理参数配置
     * @param engine 引擎指针
     * @return 配置字典
     */
    PyObject* get_config(void* engine);
    
    /**
     * @brief 设置调试模式
     * @param engine 引擎指针
     * @param verbose 是否详细输出
     * @return 成功返回0，失败返回-1
     */
    int set_verbose(void* engine, int verbose);
}

// 物理计算函数
extern "C" {
    /**
     * @brief 计算测地线
     * @param engine 引擎指针
     * @param initial_state_dict 初始状态字典
     * @param final_affine_parameter 最终仿射参数
     * @return 最终状态字典
     */
    PyObject* compute_geodesic(void* engine, PyObject* initial_state_dict, 
                              double final_affine_parameter);
    
    /**
     * @brief 计算光线轨迹
     * @param engine 引擎指针
     * @param impact_parameter 冲击参数
     * @param initial_radius 初始半径
     * @param final_radius 最终半径
     * @return 轨迹点列表
     */
    PyObject* compute_light_ray(void* engine, double impact_parameter,
                               double initial_radius, double final_radius);
    
    /**
     * @brief 计算守恒能量
     * @param engine 引擎指针
     * @param state_dict 状态字典
     * @return 能量值
     */
    double compute_conserved_energy(void* engine, PyObject* state_dict);
    
    /**
     * @brief 计算守恒角动量
     * @param engine 引擎指针
     * @param state_dict 状态字典
     * @return 角动量值
     */
    double compute_conserved_angular_momentum(void* engine, PyObject* state_dict);
}

// 度规函数
extern "C" {
    /**
     * @brief 计算度规张量
     * @param engine 引擎指针
     * @param r 径向坐标
     * @param theta 极角
     * @return 4x4度规张量 (numpy数组)
     */
    PyObject* compute_metric(void* engine, double r, double theta);
    
    /**
     * @brief 计算逆度规张量
     * @param engine 引擎指针
     * @param r 径向坐标
     * @param theta 极角
     * @return 4x4逆度规张量 (numpy数组)
     */
    PyObject* compute_inverse_metric(void* engine, double r, double theta);
    
    /**
     * @brief 获取施瓦西半径
     * @param engine 引擎指针
     * @return 施瓦西半径
     */
    double get_schwarzschild_radius(void* engine);
    
    /**
     * @brief 获取光子球半径
     * @param engine 引擎指针
     * @return 光子球半径
     */
    double get_photon_sphere_radius(void* engine);
}

// 单位转换函数
extern "C" {
    /**
     * @brief 质量单位转换
     * @param engine 引擎指针
     * @param mass_geometric 几何质量
     * @return (转换值, 单位) 元组
     */
    PyObject* convert_mass_to_solar_units(void* engine, double mass_geometric);
    
    /**
     * @brief 长度单位转换
     * @param engine 引擎指针
     * @param length_geometric 几何长度
     * @return (转换值, 单位) 元组
     */
    PyObject* convert_length_to_km(void* engine, double length_geometric);
    
    /**
     * @brief 时间单位转换
     * @param engine 引擎指针
     * @param time_geometric 几何时间
     * @return (转换值, 单位) 元组
     */
    PyObject* convert_time_to_seconds(void* engine, double time_geometric);
}

// 调试和诊断函数
extern "C" {
    /**
     * @brief 获取调试信息
     * @param engine 引擎指针
     * @return 调试信息字典
     */
    PyObject* get_debug_info(void* engine);
    
    /**
     * @brief 清除调试信息
     * @param engine 引擎指针
     * @return 成功返回0，失败返回-1
     */
    int clear_debug_info(void* engine);
    
    /**
     * @brief 验证数值稳定性
     * @param engine 引擎指针
     * @param value 要验证的数值
     * @param name 数值名称
     * @return 成功返回0，失败返回-1
     */
    int validate_numerical_stability(void* engine, double value, const char* name);
}

// =============================================================================
// Python模块定义
// =============================================================================

/**
 * @brief 获取模块中的所有函数定义
 */
PyMethodDef* get_module_methods();

/**
 * @brief 获取模块定义
 */
PyModuleDef* get_module_def();

} // namespace PythonBindings
} // namespace BlackHolePhysics

#endif // PYTHON_BINDINGS_H