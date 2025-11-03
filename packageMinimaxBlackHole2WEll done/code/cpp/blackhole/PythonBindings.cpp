/**
 * @file PythonBindings.cpp
 * @brief Python绑定C接口实现文件
 * @version 1.0.0
 * @date 2025-10-30
 */

#include "PythonBindings.h"
#include <structmember.h>

namespace BlackHolePhysics {
namespace PythonBindings {

// =============================================================================
// 全局引擎管理器
// =============================================================================

/**
 * @brief 引擎管理器 - 存储引擎指针和引用计数
 */
class EngineManager {
private:
    std::unordered_map<void*, std::shared_ptr<BlackHolePhysicsEngine>> engines;
    std::mutex mutex;
    
public:
    static EngineManager& instance() {
        static EngineManager manager;
        return manager;
    }
    
    void* add_engine(std::shared_ptr<BlackHolePhysicsEngine> engine) {
        std::lock_guard<std::mutex> lock(mutex);
        void* ptr = new BlackHolePhysicsEngine(*engine);
        engines[ptr] = engine;
        return ptr;
    }
    
    std::shared_ptr<BlackHolePhysicsEngine> get_engine(void* ptr) {
        std::lock_guard<std::mutex> lock(mutex);
        auto it = engines.find(ptr);
        if (it != engines.end()) {
            return it->second;
        }
        return nullptr;
    }
    
    bool remove_engine(void* ptr) {
        std::lock_guard<std::mutex> lock(mutex);
        auto it = engines.find(ptr);
        if (it != engines.end()) {
            delete ptr; // 释放C++对象
            engines.erase(it);
            return true;
        }
        return false;
    }
    
    void clear_all() {
        std::lock_guard<std::mutex> lock(mutex);
        for (auto& pair : engines) {
            delete pair.first;
        }
        engines.clear();
    }
};

// =============================================================================
// 引擎管理函数实现
// =============================================================================

extern "C" void* create_engine(double mass) {
    try {
        auto engine = std::make_shared<BlackHolePhysicsEngine>(mass);
        return EngineManager::instance().add_engine(engine);
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" void destroy_engine(void* engine) {
    if (engine) {
        EngineManager::instance().remove_engine(engine);
    }
}

extern "C" int set_config(void* engine, PyObject* config_dict) {
    try {
        if (!PyDict_Check(config_dict)) {
            PyErr_SetString(PyExc_TypeError, "config must be a dictionary");
            return -1;
        }
        
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return -1;
        }
        
        PhysicsConfig config = eng->get_config();
        
        // 从字典中读取配置参数
        PyObject* mass_obj = PyDict_GetItemString(config_dict, "black_hole_mass");
        if (mass_obj && PyNumber_Check(mass_obj)) {
            config.black_hole_mass = PyFloat_AsDouble(mass_obj);
        }
        
        PyObject* tol_obj = PyDict_GetItemString(config_dict, "tolerance");
        if (tol_obj && PyNumber_Check(tol_obj)) {
            config.tolerance = PyFloat_AsDouble(tol_obj);
        }
        
        PyObject* step_obj = PyDict_GetItemString(config_dict, "initial_step");
        if (step_obj && PyNumber_Check(step_obj)) {
            config.initial_step = PyFloat_AsDouble(step_obj);
        }
        
        PyObject* min_step_obj = PyDict_GetItemString(config_dict, "min_step");
        if (min_step_obj && PyNumber_Check(min_step_obj)) {
            config.min_step = PyFloat_AsDouble(min_step_obj);
        }
        
        PyObject* max_step_obj = PyDict_GetItemString(config_dict, "max_step");
        if (max_step_obj && PyNumber_Check(max_step_obj)) {
            config.max_step = PyFloat_AsDouble(max_step_obj);
        }
        
        PyObject* adaptive_obj = PyDict_GetItemString(config_dict, "adaptive_stepping");
        if (adaptive_obj) {
            config.adaptive_stepping = PyObject_IsTrue(adaptive_obj);
        }
        
        PyObject* energy_obj = PyDict_GetItemString(config_dict, "energy_conservation");
        if (energy_obj) {
            config.energy_conservation = PyObject_IsTrue(energy_obj);
        }
        
        eng->set_config(config);
        return 0;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return -1;
    }
}

extern "C" PyObject* get_config(void* engine) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        return config_to_py_dict(eng->get_config());
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" int set_verbose(void* engine, int verbose) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return -1;
        }
        
        eng->set_verbose(verbose != 0);
        return 0;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return -1;
    }
}

// =============================================================================
// 物理计算函数实现
// =============================================================================

extern "C" PyObject* compute_geodesic(void* engine, PyObject* initial_state_dict, 
                                     double final_affine_parameter) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        if (!PyDict_Check(initial_state_dict)) {
            PyErr_SetString(PyExc_TypeError, "initial_state must be a dictionary");
            return nullptr;
        }
        
        // 解析初始状态
        PyObject* pos_obj = PyDict_GetItemString(initial_state_dict, "position");
        PyObject* vel_obj = PyDict_GetItemString(initial_state_dict, "velocity");
        PyObject* aff_obj = PyDict_GetItemString(initial_state_dict, "affine_parameter");
        
        if (!pos_obj || !vel_obj) {
            PyErr_SetString(PyExc_ValueError, "position and velocity are required");
            return nullptr;
        }
        
        Vec4 position = py_list_to_vector4<double>(pos_obj, "position");
        Vec4 velocity = py_list_to_vector4<double>(vel_obj, "velocity");
        double affine_param = 0.0;
        if (aff_obj && PyNumber_Check(aff_obj)) {
            affine_param = PyFloat_AsDouble(aff_obj);
        }
        
        GeodesicState initial_state(position, velocity, affine_param);
        
        // 计算测地线
        GeodesicState final_state = eng->compute_geodesic(initial_state, final_affine_parameter);
        
        return geodesic_state_to_py_dict(final_state);
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" PyObject* compute_light_ray(void* engine, double impact_parameter,
                                      double initial_radius, double final_radius) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto path = eng->compute_light_ray(impact_parameter, initial_radius, final_radius);
        
        // 转换为Python列表
        PyObject* py_list = PyList_New(path.size());
        for (size_t i = 0; i < path.size(); ++i) {
            PyList_SetItem(py_list, i, vector4_to_py_list(path[i]));
        }
        
        return py_list;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" double compute_conserved_energy(void* engine, PyObject* state_dict) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            throw std::invalid_argument("Invalid engine pointer");
        }
        
        if (!PyDict_Check(state_dict)) {
            throw std::invalid_argument("state must be a dictionary");
        }
        
        PyObject* pos_obj = PyDict_GetItemString(state_dict, "position");
        PyObject* vel_obj = PyDict_GetItemString(state_dict, "velocity");
        
        if (!pos_obj || !vel_obj) {
            throw std::invalid_argument("position and velocity are required");
        }
        
        Vec4 position = py_list_to_vector4<double>(pos_obj, "position");
        Vec4 velocity = py_list_to_vector4<double>(vel_obj, "velocity");
        GeodesicState state(position, velocity);
        
        return eng->compute_conserved_energy(state);
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return 0.0;
    }
}

extern "C" double compute_conserved_angular_momentum(void* engine, PyObject* state_dict) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            throw std::invalid_argument("Invalid engine pointer");
        }
        
        if (!PyDict_Check(state_dict)) {
            throw std::invalid_argument("state must be a dictionary");
        }
        
        PyObject* pos_obj = PyDict_GetItemString(state_dict, "position");
        PyObject* vel_obj = PyDict_GetItemString(state_dict, "velocity");
        
        if (!pos_obj || !vel_obj) {
            throw std::invalid_argument("position and velocity are required");
        }
        
        Vec4 position = py_list_to_vector4<double>(pos_obj, "position");
        Vec4 velocity = py_list_to_vector4<double>(vel_obj, "velocity");
        GeodesicState state(position, velocity);
        
        return eng->compute_conserved_angular_momentum(state);
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return 0.0;
    }
}

// =============================================================================
// 度规函数实现
// =============================================================================

extern "C" PyObject* compute_metric(void* engine, double r, double theta) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto& metric = eng->get_metric();
        
        // 创建numpy数组
        npy_intp dims[2] = {4, 4};
        PyObject* array = PyArray_SimpleNew(2, dims, NPY_DOUBLE);
        double* data = reinterpret_cast<double*>(PyArray_DATA((PyArrayObject*)array));
        
        auto metric_matrix = metric.get_metric_matrix(r, theta);
        
        // 填充数组
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 4; ++j) {
                data[i * 4 + j] = metric_matrix[i][j];
            }
        }
        
        return array;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" PyObject* compute_inverse_metric(void* engine, double r, double theta) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto& metric = eng->get_metric();
        
        // 创建numpy数组
        npy_intp dims[2] = {4, 4};
        PyObject* array = PyArray_SimpleNew(2, dims, NPY_DOUBLE);
        double* data = reinterpret_cast<double*>(PyArray_DATA((PyArrayObject*)array));
        
        auto inverse_metric = metric.get_inverse_metric_matrix(r, theta);
        
        // 填充数组
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 4; ++j) {
                data[i * 4 + j] = inverse_metric[i][j];
            }
        }
        
        return array;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" double get_schwarzschild_radius(void* engine) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            throw std::invalid_argument("Invalid engine pointer");
        }
        
        return eng->get_metric().get_schwarzschild_radius();
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return 0.0;
    }
}

extern "C" double get_photon_sphere_radius(void* engine) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            throw std::invalid_argument("Invalid engine pointer");
        }
        
        return eng->get_metric().get_photon_sphere_radius();
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return 0.0;
    }
}

// =============================================================================
// 单位转换函数实现
// =============================================================================

extern "C" PyObject* convert_mass_to_solar_units(void* engine, double mass_geometric) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto [value, unit] = eng->convert_mass_to_solar_units(mass_geometric);
        
        // 返回元组 (value, unit)
        PyObject* py_value = PyFloat_FromDouble(value);
        PyObject* py_unit = PyUnicode_FromString(unit.c_str());
        PyObject* result = PyTuple_Pack(2, py_value, py_unit);
        
        Py_DECREF(py_value);
        Py_DECREF(py_unit);
        
        return result;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" PyObject* convert_length_to_km(void* engine, double length_geometric) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto [value, unit] = eng->convert_length_to_km(length_geometric);
        
        // 返回元组 (value, unit)
        PyObject* py_value = PyFloat_FromDouble(value);
        PyObject* py_unit = PyUnicode_FromString(unit.c_str());
        PyObject* result = PyTuple_Pack(2, py_value, py_unit);
        
        Py_DECREF(py_value);
        Py_DECREF(py_unit);
        
        return result;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" PyObject* convert_time_to_seconds(void* engine, double time_geometric) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto [value, unit] = eng->convert_time_to_seconds(time_geometric);
        
        // 返回元组 (value, unit)
        PyObject* py_value = PyFloat_FromDouble(value);
        PyObject* py_unit = PyUnicode_FromString(unit.c_str());
        PyObject* result = PyTuple_Pack(2, py_value, py_unit);
        
        Py_DECREF(py_value);
        Py_DECREF(py_unit);
        
        return result;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

// =============================================================================
// 调试和诊断函数实现
// =============================================================================

extern "C" PyObject* get_debug_info(void* engine) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return nullptr;
        }
        
        auto& debug_info = eng->get_debug_info();
        
        PyObject* py_dict = PyDict_New();
        
        // 步长信息
        PyObject* step_sizes = PyList_New(debug_info.step_sizes.size());
        for (size_t i = 0; i < debug_info.step_sizes.size(); ++i) {
            PyList_SetItem(step_sizes, i, PyFloat_FromDouble(debug_info.step_sizes[i]));
        }
        PyDict_SetItemString(py_dict, "step_sizes", step_sizes);
        Py_DECREF(step_sizes);
        
        // 能量信息
        PyObject* energy_values = PyList_New(debug_info.energy_values.size());
        for (size_t i = 0; i < debug_info.energy_values.size(); ++i) {
            PyList_SetItem(energy_values, i, PyFloat_FromDouble(debug_info.energy_values[i]));
        }
        PyDict_SetItemString(py_dict, "energy_values", energy_values);
        Py_DECREF(energy_values);
        
        // 警告信息
        PyObject* warnings = PyList_New(debug_info.warnings.size());
        for (size_t i = 0; i < debug_info.warnings.size(); ++i) {
            PyList_SetItem(warnings, i, PyUnicode_FromString(debug_info.warnings[i].c_str()));
        }
        PyDict_SetItemString(py_dict, "warnings", warnings);
        Py_DECREF(warnings);
        
        // 详细模式
        PyDict_SetItemString(py_dict, "verbose", PyBool_FromLong(debug_info.verbose));
        
        return py_dict;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return nullptr;
    }
}

extern "C" int clear_debug_info(void* engine) {
    try {
        auto eng = EngineManager::instance().get_engine(engine);
        if (!eng) {
            PyErr_SetString(PyExc_ValueError, "Invalid engine pointer");
            return -1;
        }
        
        eng->get_debug_info().clear();
        return 0;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return -1;
    }
}

extern "C" int validate_numerical_stability(void* engine, double value, const char* name) {
    try {
        NumericalStabilityChecker::check_value(value, name);
        return 0;
        
    } catch (const std::exception& e) {
        translate_exception(e);
        return -1;
    }
}

// =============================================================================
// Python模块定义
// =============================================================================

// 函数定义表
PyMethodDef methods[] = {
    // 引擎管理
    {"create_engine", (PyCFunction)create_engine, METH_O, "Create a black hole physics engine"},
    {"destroy_engine", (PyCFunction)destroy_engine, METH_O, "Destroy a black hole physics engine"},
    {"set_config", (PyCFunction)set_config, METH_VARARGS, "Set engine configuration"},
    {"get_config", (PyCFunction)get_config, METH_O, "Get engine configuration"},
    {"set_verbose", (PyCFunction)set_verbose, METH_VARARGS, "Set verbose mode"},
    
    // 物理计算
    {"compute_geodesic", (PyCFunction)compute_geodesic, METH_VARARGS, "Compute geodesic trajectory"},
    {"compute_light_ray", (PyCFunction)compute_light_ray, METH_VARARGS, "Compute light ray trajectory"},
    {"compute_conserved_energy", (PyCFunction)compute_conserved_energy, METH_VARARGS, "Compute conserved energy"},
    {"compute_conserved_angular_momentum", (PyCFunction)compute_conserved_angular_momentum, METH_VARARGS, "Compute conserved angular momentum"},
    
    // 度规函数
    {"compute_metric", (PyCFunction)compute_metric, METH_VARARGS, "Compute metric tensor"},
    {"compute_inverse_metric", (PyCFunction)compute_inverse_metric, METH_VARARGS, "Compute inverse metric tensor"},
    {"get_schwarzschild_radius", (PyCFunction)get_schwarzschild_radius, METH_O, "Get Schwarzschild radius"},
    {"get_photon_sphere_radius", (PyCFunction)get_photon_sphere_radius, METH_O, "Get photon sphere radius"},
    
    // 单位转换
    {"convert_mass_to_solar_units", (PyCFunction)convert_mass_to_solar_units, METH_VARARGS, "Convert mass to solar units"},
    {"convert_length_to_km", (PyCFunction)convert_length_to_km, METH_VARARGS, "Convert length to kilometers"},
    {"convert_time_to_seconds", (PyCFunction)convert_time_to_seconds, METH_VARARGS, "Convert time to seconds"},
    
    // 调试和诊断
    {"get_debug_info", (PyCFunction)get_debug_info, METH_O, "Get debug information"},
    {"clear_debug_info", (PyCFunction)clear_debug_info, METH_O, "Clear debug information"},
    {"validate_numerical_stability", (PyCFunction)validate_numerical_stability, METH_VARARGS, "Validate numerical stability"},
    
    {nullptr, nullptr, 0, nullptr}
};

// 模块定义
PyModuleDef module_def = {
    PyModuleDef_HEAD_INIT,
    "blackhole_physics",
    "Black Hole Physics Engine Python Bindings",
    -1,
    methods,
    nullptr,
    nullptr,
    nullptr,
    nullptr
};

PyMethodDef* get_module_methods() {
    return methods;
}

PyModuleDef* get_module_def() {
    return &module_def;
}

// 模块初始化函数
PyMODINIT_FUNC PyInit_blackhole_physics() {
    // 导入numpy数组API
    import_array();
    
    return PyModule_Create(get_module_def());
}

} // namespace PythonBindings
} // namespace BlackHolePhysics