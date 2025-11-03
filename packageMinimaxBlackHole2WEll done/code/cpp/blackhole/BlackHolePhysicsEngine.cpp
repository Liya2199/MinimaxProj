/**
 * @file BlackHolePhysicsEngine.cpp
 * @brief 黑洞物理引擎实现文件
 * @version 1.0.0
 * @date 2025-10-30
 */

#include "BlackHolePhysicsEngine.h"

namespace BlackHolePhysics {

// =============================================================================
// 施瓦西度规实现
// =============================================================================

double SchwarzschildMetric::g_tt(double r) const {
    NumericalStabilityChecker::check_value(r, "r");
    double rs = get_schwarzschild_radius();
    
    if (r <= rs * (1.0 + machine_epsilon)) {
        throw BoundaryConditionException("Radial coordinate at or inside horizon: " + std::to_string(r));
    }
    
    return -(1.0 - rs / r);
}

double SchwarzschildMetric::g_rr(double r) const {
    NumericalStabilityChecker::check_value(r, "r");
    double rs = get_schwarzschild_radius();
    
    if (r <= rs * (1.0 + machine_epsilon)) {
        throw BoundaryConditionException("Radial coordinate at or inside horizon: " + std::to_string(r));
    }
    
    return 1.0 / (1.0 - rs / r);
}

double SchwarzschildMetric::g_theta_theta(double r, double theta) const {
    NumericalStabilityChecker::check_value(r, "r");
    NumericalStabilityChecker::check_value(theta, "theta");
    
    return r * r;
}

double SchwarzschildMetric::g_phi_phi(double r, double theta) const {
    NumericalStabilityChecker::check_value(r, "r");
    NumericalStabilityChecker::check_value(theta, "theta");
    
    return r * r * std::sin(theta) * std::sin(theta);
}

double SchwarzschildMetric::g_up_tt(double r) const {
    NumericalStabilityChecker::check_value(r, "r");
    double rs = get_schwarzschild_radius();
    
    return -1.0 / (1.0 - rs / r);
}

double SchwarzschildMetric::g_up_rr(double r) const {
    NumericalStabilityChecker::check_value(r, "r");
    double rs = get_schwarzschild_radius();
    
    return 1.0 - rs / r;
}

double SchwarzschildMetric::g_up_theta_theta(double r, double theta) const {
    NumericalStabilityChecker::check_value(r, "r");
    NumericalStabilityChecker::check_value(theta, "theta");
    
    return 1.0 / (r * r);
}

double SchwarzschildMetric::g_up_phi_phi(double r, double theta) const {
    NumericalStabilityChecker::check_value(r, "r");
    NumericalStabilityChecker::check_value(theta, "theta");
    
    return 1.0 / (r * r * std::sin(theta) * std::sin(theta));
}

double SchwarzschildMetric::determinant(double r, double theta) const {
    NumericalStabilityChecker::check_position(r, theta);
    
    double g_tt = this->g_tt(r);
    double g_rr = this->g_rr(r);
    double g_theta = this->g_theta_theta(r, theta);
    double g_phi = this->g_phi_phi(r, theta);
    
    return g_tt * g_rr * g_theta * g_phi;
}

std::array<std::array<double, 4>, 4> SchwarzschildMetric::get_metric_matrix(double r, double theta) const {
    std::array<std::array<double, 4>, 4> g{};
    
    // 对角矩阵
    g[0][0] = g_tt(r);        // g_tt
    g[1][1] = g_rr(r);        // g_rr
    g[2][2] = g_theta_theta(r, theta);  // g_θθ
    g[3][3] = g_phi_phi(r, theta);      // g_φφ
    
    // 非对角元素为0 (在施瓦西坐标中)
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            if (i != j) {
                g[i][j] = 0.0;
            }
        }
    }
    
    return g;
}

std::array<std::array<double, 4>, 4> SchwarzschildMetric::get_inverse_metric_matrix(double r, double theta) const {
    std::array<std::array<double, 4>, 4> g_up{};
    
    // 对角矩阵
    g_up[0][0] = g_up_tt(r);        // g^tt
    g_up[1][1] = g_up_rr(r);        // g^rr
    g_up[2][2] = g_up_theta_theta(r, theta);  // g^θθ
    g_up[3][3] = g_up_phi_phi(r, theta);      // g^φφ
    
    // 非对角元素为0
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            if (i != j) {
                g_up[i][j] = 0.0;
            }
        }
    }
    
    return g_up;
}

// =============================================================================
// 物理引擎实现
// =============================================================================

BlackHolePhysicsEngine::BlackHolePhysicsEngine(double black_hole_mass)
    : debug_info(std::make_unique<DebugInfo>()) {
    
    try {
        // 验证参数
        if (black_hole_mass <= 0) {
            throw UnitConversionException("Black hole mass must be positive");
        }
        
        // 创建设度和配置
        metric = std::make_unique<SchwarzschildMetric>(black_hole_mass);
        config = std::make_unique<PhysicsConfig>(black_hole_mass);
        
        if (debug_info->verbose) {
            std::cout << "Black Hole Physics Engine initialized with mass: " 
                     << black_hole_mass << std::endl;
        }
        
    } catch (const std::exception& e) {
        throw PhysicsException("Failed to initialize engine: " + std::string(e.what()));
    }
}

BlackHolePhysicsEngine::~BlackHolePhysicsEngine() = default;

void BlackHolePhysicsEngine::set_config(const PhysicsConfig& new_config) {
    try {
        new_config.validate();
        *config = new_config;
        
        // 更新度规
        metric = std::make_unique<SchwarzschildMetric>(new_config.black_hole_mass);
        
        if (debug_info->verbose) {
            std::cout << "Configuration updated" << std::endl;
        }
        
    } catch (const std::exception& e) {
        throw PhysicsException("Failed to set configuration: " + std::string(e.what()));
    }
}

// =============================================================================
// 数值积分方法
// =============================================================================

namespace Integrator {

/**
 * @brief Runge-Kutta 4 阶积分器
 */
class RK4Integrator {
private:
    const SchwarzschildMetric* metric;
    const PhysicsConfig* config;
    
public:
    RK4Integrator(const SchwarzschildMetric* m, const PhysicsConfig* c) 
        : metric(m), config(c) {}
    
    /**
     * @brief 计算测地线方程的右端项
     */
    Vector4<double> compute_geodesic_rhs(const State& state) const {
        const Vec4& pos = state.position;
        const Vec4& vel = state.velocity;
        
        double t = pos[0];
        double r = pos[1];
        double theta = pos[2];
        double phi = pos[3];
        
        // 检查数值稳定性
        NumericalStabilityChecker::check_position(r, theta);
        
        // 施瓦西度规的非零克里斯托费尔符号
        double rs = metric->get_schwarzschild_radius();
        
        // 计算Christoffel符号 (简化版本)
        double gamma_t_tr = mass / (r * (r - 2.0 * mass));
        double gamma_r_tt = mass * (r - 2.0 * mass) / (r * r * r);
        double gamma_r_rr = -mass / (r * (r - 2.0 * mass));
        double gamma_r_thetatheta = -(r - 2.0 * mass);
        double gamma_r_phiphi = -(r - 2.0 * mass) * std::sin(theta) * std::sin(theta);
        double gamma_theta_rtheta = 1.0 / r;
        double gamma_theta_phiphi = -std::sin(theta) * std::cos(theta);
        double gamma_phi_rphi = 1.0 / r;
        double gamma_phi_thetaphi = 1.0 / std::tan(theta);
        
        // 计算二阶导数 d²x^μ/dλ²
        Vec4 acceleration(0.0, 0.0, 0.0, 0.0);
        
        // t 分量
        acceleration[0] = -2.0 * gamma_t_tr * vel[0] * vel[1];
        
        // r 分量
        acceleration[1] = -gamma_r_tt * vel[0] * vel[0] 
                        - gamma_r_rr * vel[1] * vel[1]
                        - gamma_r_thetatheta * vel[2] * vel[2]
                        - gamma_r_phiphi * vel[3] * vel[3];
        
        // θ 分量
        acceleration[2] = -2.0 * gamma_theta_rtheta * vel[1] * vel[2]
                        - gamma_theta_phiphi * vel[3] * vel[3];
        
        // φ 分量
        acceleration[3] = -2.0 * gamma_phi_rphi * vel[1] * vel[3]
                        - 2.0 * gamma_phi_thetaphi * vel[2] * vel[3];
        
        return acceleration;
    }
    
    /**
     * @brief 单步积分
     */
    State step(const State& state, double h) const {
        NumericalStabilityChecker::check_step_size(h, "RK4 step");
        
        // RK4 步骤
        State k1 = state;
        k1.velocity = compute_geodesic_rhs(state);
        
        State k2_state = state;
        k2_state.position = state.position + (state.velocity * (h * 0.5));
        k2_state.velocity = state.velocity + (k1.velocity * (h * 0.5));
        Vec4 k2_acc = compute_geodesic_rhs(k2_state);
        
        State k3_state = state;
        k3_state.position = state.position + (state.velocity * (h * 0.5));
        k3_state.velocity = state.velocity + (k2_acc * (h * 0.5));
        Vec4 k3_acc = compute_geodesic_rhs(k3_state);
        
        State k4_state = state;
        k4_state.position = state.position + (state.velocity * h);
        k4_state.velocity = state.velocity + (k3_acc * h);
        Vec4 k4_acc = compute_geodesic_rhs(k4_state);
        
        // 组合结果
        State result = state;
        result.position = state.position + (state.velocity * (h / 6.0)) + 
                         (k1.velocity * (h / 6.0)) + (k2_acc * (h / 3.0)) + 
                         (k3_acc * (h / 3.0)) + (k4_acc * (h / 6.0));
        result.velocity = state.velocity + (k1.velocity * (h / 6.0)) + 
                        (k2_acc * (h / 3.0)) + (k3_acc * (h / 3.0)) + 
                        (k4_acc * (h / 6.0));
        result.affine_parameter = state.affine_parameter + h;
        
        return result;
    }
};

/**
 * @brief 自适应步长控制器
 */
class AdaptiveStepController {
private:
    const PhysicsConfig* config;
    
public:
    explicit AdaptiveStepController(const PhysicsConfig* c) : config(c) {}
    
    /**
     * @brief 计算新步长
     */
    double compute_new_step(double current_step, double error_estimate, 
                          const std::string& method_name) const {
        double safety_factor = 0.9;
        double grow_factor = 0.2;   // 步长增大因子
        double shrink_factor = 0.25; // 步长减小因子
        
        if (error_estimate <= config->tolerance) {
            // 误差很小，可以增大步长
            double step_mult = safety_factor * std::pow(config->tolerance / error_estimate, grow_factor);
            step_mult = std::min(step_mult, 5.0); // 限制最大增长
            return std::min(current_step * step_mult, config->max_step);
        } else {
            // 误差太大，需要减小步长
            double step_mult = safety_factor * std::pow(config->tolerance / error_estimate, shrink_factor);
            step_mult = std::max(step_mult, 0.1); // 限制最小增长
            return std::max(current_step * step_mult, config->min_step);
        }
    }
};

} // namespace Integrator

// =============================================================================
// 测地线计算实现
// =============================================================================

GeodesicState BlackHolePhysicsEngine::compute_geodesic(const GeodesicState& initial_state, 
                                                      double final_affine_parameter) const {
    try {
        // 验证初始条件
        NumericalStabilityChecker::check_position(initial_state.position[1], initial_state.position[2]);
        
        if (config->adaptive_stepping) {
            // 自适应步长积分
            Integrator::RK4Integrator integrator(metric.get(), config.get());
            Integrator::AdaptiveStepController controller(config.get());
            
            State current_state = initial_state;
            double current_step = config->initial_step;
            
            // 调试信息
            if (debug_info->verbose) {
                std::cout << "Starting adaptive integration..." << std::endl;
            }
            
            while (current_state.affine_parameter < final_affine_parameter) {
                // 检查剩余距离
                double remaining = final_affine_parameter - current_state.affine_parameter;
                if (current_step > remaining) {
                    current_step = remaining;
                }
                
                // 单步积分
                State next_state = integrator.step(current_state, current_step);
                
                // 能量守恒检查
                if (config->energy_conservation) {
                    double energy = compute_conserved_energy(current_state);
                    debug_info->energy_values.push_back(energy);
                    
                    if (std::abs(energy - debug_info->energy_values[0]) > 0.01) {
                        debug_info->add_warning("Energy conservation drift detected: " + 
                                               std::to_string(std::abs(energy - debug_info->energy_values[0])));
                    }
                }
                
                current_state = next_state;
                debug_info->step_sizes.push_back(current_step);
                
                // 检查数值稳定性
                NumericalStabilityChecker::check_position(current_state.position[1], 
                                                        current_state.position[2]);
            }
            
            return current_state;
            
        } else {
            // 固定步长积分
            Integrator::RK4Integrator integrator(metric.get(), config.get());
            
            State current_state = initial_state;
            double num_steps = std::ceil((final_affine_parameter - initial_state.affine_parameter) / 
                                       config->initial_step);
            double step_size = (final_affine_parameter - initial_state.affine_parameter) / num_steps;
            
            for (size_t i = 0; i < num_steps; ++i) {
                current_state = integrator.step(current_state, step_size);
            }
            
            return current_state;
        }
        
    } catch (const std::exception& e) {
        throw PhysicsException("Geodesic computation failed: " + std::string(e.what()));
    }
}

// =============================================================================
// 光线轨迹计算实现
// =============================================================================

std::vector<Vector4<double>> BlackHolePhysicsEngine::compute_light_ray(double impact_parameter,
                                                                    double initial_radius,
                                                                    double final_radius) const {
    try {
        // 验证参数
        if (impact_parameter <= 0) {
            throw UnitConversionException("Impact parameter must be positive");
        }
        if (initial_radius <= 0 || final_radius <= 0) {
            throw UnitConversionException("Radii must be positive");
        }
        
        double rs = metric->get_schwarzschild_radius();
        if (initial_radius <= rs * 1.01) {
            throw BoundaryConditionException("Initial radius too close to horizon");
        }
        
        // 光线的初始条件 (沿z轴入射)
        Vec4 initial_position(0.0, initial_radius, M_PI / 2.0, 0.0);
        Vec4 initial_velocity(1.0, 0.0, 0.0, impact_parameter / (initial_radius * initial_radius));
        
        State initial_state(initial_position, initial_velocity, 0.0);
        
        // 计算测地线
        GeodesicState final_state = compute_geodesic(initial_state, 100.0);
        
        // 返回路径点 (简化实现)
        std::vector<Vec4> path;
        path.push_back(initial_position);
        
        // 这里应该添加更详细的轨迹计算...
        // 暂时返回初始和最终点
        path.push_back(final_state.position);
        
        return path;
        
    } catch (const std::exception& e) {
        throw PhysicsException("Light ray computation failed: " + std::string(e.what()));
    }
}

// =============================================================================
// 守恒量计算实现
// =============================================================================

double BlackHolePhysicsEngine::compute_conserved_energy(const GeodesicState& state) const {
    try {
        const Vec4& pos = state.position;
        const Vec4& vel = state.velocity;
        
        double r = pos[1];
        double rs = metric->get_schwarzschild_radius();
        
        // 比能量: E = (1 - r_s/r) * dt/dλ
        double energy = (1.0 - rs / r) * vel[0];
        
        NumericalStabilityChecker::check_value(energy, "energy");
        return energy;
        
    } catch (const std::exception& e) {
        throw PhysicsException("Energy computation failed: " + std::string(e.what()));
    }
}

double BlackHolePhysicsEngine::compute_conserved_angular_momentum(const GeodesicState& state) const {
    try {
        const Vec4& pos = state.position;
        const Vec4& vel = state.velocity;
        
        double r = pos[1];
        double theta = pos[2];
        
        // 比角动量: h = r^2 * sin^2(θ) * dφ/dλ
        double angular_momentum = r * r * std::sin(theta) * std::sin(theta) * vel[3];
        
        NumericalStabilityChecker::check_value(angular_momentum, "angular_momentum");
        return angular_momentum;
        
    } catch (const std::exception& e) {
        throw PhysicsException("Angular momentum computation failed: " + std::string(e.what()));
    }
}

// =============================================================================
// 单位转换实现
// =============================================================================

std::pair<double, std::string> BlackHolePhysicsEngine::convert_mass_to_solar_units(double mass_geometric) const {
    try {
        double solar_mass_kg = PhysicalConstants::solar_mass;
        double mass_kg = PhysicalConstants::mass_to_kg(mass_geometric);
        double solar_units = mass_kg / solar_mass_kg;
        
        return {solar_units, "solar masses"};
        
    } catch (const std::exception& e) {
        throw UnitConversionException("Mass conversion failed: " + std::string(e.what()));
    }
}

std::pair<double, std::string> BlackHolePhysicsEngine::convert_length_to_km(double length_geometric) const {
    try {
        double length_m = PhysicalConstants::length_to_m(length_geometric);
        double length_km = length_m / 1000.0;
        
        return {length_km, "km"};
        
    } catch (const std::exception& e) {
        throw UnitConversionException("Length conversion failed: " + std::string(e.what));
    }
}

std::pair<double, std::string> BlackHolePhysicsEngine::convert_time_to_seconds(double time_geometric) const {
    try {
        double time_s = PhysicalConstants::time_to_s(time_geometric);
        
        return {time_s, "seconds"};
        
    } catch (const std::exception& e) {
        throw UnitConversionException("Time conversion failed: " + std::string(e.what()));
    }
}

} // namespace BlackHolePhysics