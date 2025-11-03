/**
 * @file BlackHolePhysicsEngine.h
 * @brief 黑洞物理引擎核心头文件
 * @version 1.0.0
 * @date 2025-10-30
 */

#ifndef BLACKHOLE_PHYSICS_ENGINE_H
#define BLACKHOLE_PHYSICS_ENGINE_H

#include <iostream>
#include <vector>
#include <array>
#include <memory>
#include <cmath>
#include <limits>
#include <stdexcept>
#include <string>
#include <sstream>

namespace BlackHolePhysics {

// =============================================================================
// 物理常数和单位系统
// =============================================================================

/**
 * @brief 物理常数管理类
 * 
 * 采用G=c=M=1的几何单位制，同时提供单位转换功能
 */
class PhysicalConstants {
public:
    // 基础常数 (几何单位制: G = c = 1)
    static constexpr double G = 1.0;          // 万有引力常数
    static constexpr double c = 1.0;          // 光速
    static constexpr double hbar = 1.0;       // 约化普朗克常数
    static constexpr double kB = 1.0;         // 玻尔兹曼常数
    
    // 黑洞相关参数
    static constexpr double r_s_factor = 2.0; // 施瓦西半径系数: r_s = 2GM/c^2
    static constexpr double photon_sphere_factor = 1.5; // 光子球半径系数
    
    // 数值精度控制
    static constexpr double machine_epsilon = std::numeric_limits<double>::epsilon();
    static constexpr double default_tolerance = 1e-12;
    static constexpr double min_step_size = 1e-15;
    static constexpr double max_step_size = 1e3;
    
    // 单位转换因子 (几何单位 → SI单位)
    static double mass_to_kg(double mass_geometric) {
        return mass_geometric * mass_length / (G * c * c); // 实际转换
    }
    
    static double length_to_m(double length_geometric) {
        return length_geometric * mass_length; // 实际转换
    }
    
    static double time_to_s(double time_geometric) {
        return time_geometric * mass_time; // 实际转换
    }
    
    static double kg_to_mass(double mass_kg) {
        return mass_kg / mass_length * (G * c * c); // 反向转换
    }
    
    static double m_to_length(double length_m) {
        return length_m / mass_length; // 反向转换
    }
    
    static double s_to_time(double time_s) {
        return time_s / mass_time; // 反向转换
    }
    
private:
    // 质量相关的长度和时间尺度 (对应1太阳质量的物理值)
    static constexpr double solar_mass = 1.98847e30;    // kg
    static constexpr double mass_length = 1.477e3;      // 米，对应1太阳质量的施瓦西半径
    static constexpr double mass_time = 4.925e-6;       // 秒，对应1太阳质量的时间尺度
};

// =============================================================================
// 数学工具和向量类
// =============================================================================

/**
 * @brief 4维矢量模板类，用于广义相对论计算
 */
template<typename T>
class Vector4 {
public:
    std::array<T, 4> components;
    
    // 构造函数
    Vector4() : components{0, 0, 0, 0} {}
    Vector4(T t, T r, T theta, T phi) : components{t, r, theta, phi} {}
    Vector4(std::array<T, 4> comps) : components(comps) {}
    
    // 访问操作符
    T& operator[](size_t i) { return components[i]; }
    const T& operator[](size_t i) const { return components[i]; }
    
    // 算术运算
    Vector4 operator+(const Vector4& other) const {
        Vector4 result;
        for (size_t i = 0; i < 4; ++i) {
            result[i] = components[i] + other[i];
        }
        return result;
    }
    
    Vector4 operator-(const Vector4& other) const {
        Vector4 result;
        for (size_t i = 0; i < 4; ++i) {
            result[i] = components[i] - other[i];
        }
        return result;
    }
    
    Vector4 operator*(T scalar) const {
        Vector4 result;
        for (size_t i = 0; i < 4; ++i) {
            result[i] = components[i] * scalar;
        }
        return result;
    }
    
    Vector4 operator/(T scalar) const {
        Vector4 result;
        for (size_t i = 0; i < 4; ++i) {
            result[i] = components[i] / scalar;
        }
        return result;
    }
    
    // 点积
    T dot(const Vector4& other) const {
        T sum = 0;
        for (size_t i = 0; i < 4; ++i) {
            sum += components[i] * other[i];
        }
        return sum;
    }
    
    // 范数
    T norm() const {
        return std::sqrt(dot(*this));
    }
    
    // 归一化
    Vector4 normalized() const {
        T n = norm();
        if (n > machine_epsilon) {
            return (*this) / n;
        }
        return *this;
    }
    
    // 转换为字符串
    std::string to_string() const {
        std::ostringstream oss;
        oss << "[";
        for (size_t i = 0; i < 4; ++i) {
            oss << components[i];
            if (i < 3) oss << ", ";
        }
        oss << "]";
        return oss.str();
    }
};

// =============================================================================
// 异常处理类
// =============================================================================

/**
 * @brief 物理计算异常基类
 */
class PhysicsException : public std::runtime_error {
public:
    PhysicsException(const std::string& msg) 
        : std::runtime_error("Physics Error: " + msg) {}
};

/**
 * @brief 数值稳定性异常
 */
class NumericalInstabilityException : public PhysicsException {
public:
    NumericalInstabilityException(const std::string& msg) 
        : PhysicsException("Numerical Instability - " + msg) {}
};

/**
 * @brief 单位转换异常
 */
class UnitConversionException : public PhysicsException {
public:
    UnitConversionException(const std::string& msg) 
        : PhysicsException("Unit Conversion Error - " + msg) {}
};

/**
 * @brief 边界条件异常
 */
class BoundaryConditionException : public PhysicsException {
public:
    BoundaryConditionException(const std::string& msg) 
        : PhysicsException("Boundary Condition Error - " + msg) {}
};

// =============================================================================
// 度规系统
// =============================================================================

/**
 * @brief 施瓦西度规类
 */
class SchwarzschildMetric {
private:
    double mass;  // 黑洞质量 (几何单位)
    
public:
    explicit SchwarzschildMetric(double M) : mass(M) {
        if (mass <= 0) {
            throw UnitConversionException("Black hole mass must be positive");
        }
    }
    
    // 度规张量分量 g_μν
    double g_tt(double r) const;
    double g_rr(double r) const;
    double g_theta_theta(double r, double theta) const;
    double g_phi_phi(double r, double theta) const;
    
    // 逆度规张量分量 g^μν
    double g_up_tt(double r) const;
    double g_up_rr(double r) const;
    double g_up_theta_theta(double r, double theta) const;
    double g_up_phi_phi(double r, double theta) const;
    
    // 度规行列式
    double determinant(double r, double theta) const;
    
    // 度规张量矩阵 (4x4)
    std::array<std::array<double, 4>, 4> get_metric_matrix(double r, double theta) const;
    std::array<std::array<double, 4>, 4> get_inverse_metric_matrix(double r, double theta) const;
    
    // 获取施瓦西半径
    double get_schwarzschild_radius() const {
        return r_s_factor * mass;
    }
    
    // 获取光子球半径
    double get_photon_sphere_radius() const {
        return photon_sphere_factor * mass;
    }
    
    // 检查点是否在事件视界内
    bool is_inside_horizon(double r) const {
        return r < get_schwarzschild_radius();
    }
    
    // 检查点是否在光子球内
    bool is_inside_photon_sphere(double r) const {
        return r < get_photon_sphere_radius();
    }
};

// =============================================================================
// 物理状态和管理类
// =============================================================================

/**
 * @brief 测地线状态类
 */
struct GeodesicState {
    Vector4<double> position;    // 位置坐标 (t, r, θ, φ)
    Vector4<double> velocity;    // 坐标速度 (dt/dλ, dr/dλ, dθ/dλ, dφ/dλ)
    double affine_parameter;     // 仿射参数 λ
    
    GeodesicState() = default;
    GeodesicState(Vector4<double> pos, Vector4<double> vel, double lambda = 0.0)
        : position(pos), velocity(vel), affine_parameter(lambda) {}
    
    std::string to_string() const {
        std::ostringstream oss;
        oss << "Position: " << position.to_string() << "\n";
        oss << "Velocity: " << velocity.to_string() << "\n";
        oss << "Affine parameter: " << affine_parameter;
        return oss.str();
    }
};

/**
 * @brief 物理参数配置类
 */
class PhysicsConfig {
public:
    double black_hole_mass;     // 黑洞质量
    double tolerance;           // 数值精度容差
    double initial_step;        // 初始步长
    double min_step;            // 最小步长
    double max_step;            // 最大步长
    bool adaptive_stepping;     // 是否启用自适应步长
    bool energy_conservation;   // 是否启用能量守恒检查
    
    explicit PhysicsConfig(double mass = 1.0) 
        : black_hole_mass(mass)
        , tolerance(default_tolerance)
        , initial_step(1e-3)
        , min_step(min_step_size)
        , max_step(max_step_size)
        , adaptive_stepping(true)
        , energy_conservation(true) {}
    
    // 验证参数
    void validate() const {
        if (black_hole_mass <= 0) {
            throw UnitConversionException("Black hole mass must be positive");
        }
        if (tolerance <= 0 || tolerance > 1.0) {
            throw NumericalInstabilityException("Invalid tolerance value");
        }
        if (initial_step <= 0) {
            throw NumericalInstabilityException("Initial step must be positive");
        }
        if (min_step < machine_epsilon) {
            throw NumericalInstabilityException("Minimum step too small");
        }
    }
};

// =============================================================================
// 错误处理和调试工具
// =============================================================================

/**
 * @brief 数值稳定性检查器
 */
class NumericalStabilityChecker {
public:
    static void check_value(double value, const std::string& name) {
        if (!std::isfinite(value)) {
            throw NumericalInstabilityException(name + " is not finite: " + std::to_string(value));
        }
        if (std::abs(value) > 1e100) {
            throw NumericalInstabilityException(name + " is too large: " + std::to_string(value));
        }
    }
    
    static void check_step_size(double step, const std::string& name) {
        if (step < min_step_size) {
            throw NumericalInstabilityException(name + " step too small: " + std::to_string(step));
        }
        if (step > max_step_size) {
            throw NumericalInstabilityException(name + " step too large: " + std::to_string(step));
        }
    }
    
    static void check_position(double r, double theta) {
        if (r <= 0) {
            throw BoundaryConditionException("Radial coordinate must be positive");
        }
        if (theta < 0 || theta > M_PI) {
            throw BoundaryConditionException("Polar angle out of range");
        }
    }
};

/**
 * @brief 调试信息类
 */
class DebugInfo {
public:
    bool verbose = false;
    bool save_intermediate = false;
    std::vector<double> step_sizes;
    std::vector<double> energy_values;
    std::vector<std::string> warnings;
    
    void add_warning(const std::string& warning) {
        warnings.push_back(warning);
        if (verbose) {
            std::cout << "[WARNING] " << warning << std::endl;
        }
    }
    
    void clear() {
        step_sizes.clear();
        energy_values.clear();
        warnings.clear();
    }
};

// =============================================================================
// 主要物理引擎类
// =============================================================================

/**
 * @brief 黑洞物理引擎主类
 */
class BlackHolePhysicsEngine {
private:
    std::unique_ptr<SchwarzschildMetric> metric;
    std::unique_ptr<PhysicsConfig> config;
    std::unique_ptr<DebugInfo> debug_info;
    
public:
    explicit BlackHolePhysicsEngine(double black_hole_mass = 1.0);
    ~BlackHolePhysicsEngine();
    
    // 配置管理
    void set_config(const PhysicsConfig& config);
    const PhysicsConfig& get_config() const { return *config; }
    
    // 度规访问
    const SchwarzschildMetric& get_metric() const { return *metric; }
    
    // 调试信息
    DebugInfo& get_debug_info() { return *debug_info; }
    void set_verbose(bool verbose) { debug_info->verbose = verbose; }
    
    // 物理计算接口
    GeodesicState compute_geodesic(const GeodesicState& initial_state, 
                                 double final_affine_parameter) const;
    
    // 光线轨迹计算
    std::vector<Vector4<double>> compute_light_ray(double impact_parameter,
                                                  double initial_radius,
                                                  double final_radius) const;
    
    // 能量守恒验证
    double compute_conserved_energy(const GeodesicState& state) const;
    double compute_conserved_angular_momentum(const GeodesicState& state) const;
    
    // 单位转换
    std::pair<double, std::string> convert_mass_to_solar_units(double mass_geometric) const;
    std::pair<double, std::string> convert_length_to_km(double length_geometric) const;
    std::pair<double, std::string> convert_time_to_seconds(double time_geometric) const;
};

// =============================================================================
// 类型定义
// =============================================================================

using Vec4 = Vector4<double>;
using State = GeodesicState;

} // namespace BlackHolePhysics

#endif // BLACKHOLE_PHYSICS_ENGINE_H