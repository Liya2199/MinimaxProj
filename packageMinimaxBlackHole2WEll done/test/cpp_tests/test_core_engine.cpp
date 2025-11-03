#include "catch.hpp"
#include <cmath>
#include <vector>
#include <limits>
#include <RayTracker.h>

using namespace RayTracker;

TEST_CASE("BlackHole类基础功能测试", "[BlackHole]") {
    
    SECTION("构造和基础属性测试") {
        // 测试默认构造
        BlackHole default_bh;
        REQUIRE(default_bh.mass == 0.0);
        REQUIRE(default_bh.g_constant == 6.67430e-11);
        REQUIRE(default_bh.c_light == 299792458.0);
        
        // 测试自定义构造
        BlackHole bh_sun(1.989e30); // 太阳质量
        REQUIRE(bh_sun.mass == Approx(1.989e30));
        REQUIRE(bh_sun.mass > 0.0);
    }
    
    SECTION("史瓦西度规测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        
        // 测试度规分量
        double r = 10.0 * rs; // 在事件视界外
        
        double gtt = bh_sun.metric_gtt(r);
        double grr = bh_sun.metric_grr(r);
        double gthth = bh_sun.metric_gthth(r);
        double gphph = bh_sun.metric_gphph(r, M_PI/2.0);
        
        // 验证度规的符号性
        REQUIRE(gtt < 0.0);  // 时间分量应该是负的
        REQUIRE(grr > 0.0);  // 径向分量应该是正的
        REQUIRE(gthth > 0.0); // 极角分量应该是正的
        REQUIRE(gphph > 0.0); // 方位角分量应该是正的
        
        // 在事件视界处验证发散行为
        double r_event = rs;
        double gtt_event = bh_sun.metric_gtt(r_event);
        REQUIRE(gtt_event == -std::numeric_limits<double>::infinity());
        
        double grr_event = bh_sun.metric_grr(r_event);
        REQUIRE(grr_event == std::numeric_limits<double>::infinity());
    }
    
    SECTION("克里斯托费尔符号测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        double r = 5.0 * rs;
        
        // 测试克里斯托费尔符号
        double Gamma_rtt = bh_sun.christoffel_rtt(r);
        double Gamma_rrr = bh_sun.christoffel_rrr(r);
        double Gamma_rthth = bh_sun.christoffel_rthth(r);
        double Gamma_rphph = bh_sun.christoffel_rphph(r, M_PI/2.0);
        
        // 验证符号的正确性（基于广义相对论公式）
        REQUIRE(std::abs(Gamma_rtt) > 0.0);
        REQUIRE(Gamma_rrr < 0.0);  // Γ^r_{rr} 应该是负的
        REQUIRE(Gamma_rthth < 0.0); // Γ^r_{θθ} 应该是负的
        
        // 验证数值计算的合理性
        REQUIRE(!std::isnan(Gamma_rtt));
        REQUIRE(!std::isnan(Gamma_rrr));
        REQUIRE(!std::isnan(Gamma_rthth));
        REQUIRE(!std::isnan(Gamma_rphph));
        
        REQUIRE(!std::isinf(Gamma_rtt));
        REQUIRE(!std::isinf(Gamma_rrr));
        REQUIRE(!std::isinf(Gamma_rthth));
        REQUIRE(!std::isinf(Gamma_rphph));
    }
}

TEST_CASE("Geodesic类几何测试", "[Geodesic]") {
    
    SECTION("测地线构造和初始化测试") {
        BlackHole bh_sun(1.989e30);
        Geodesic geo(bh_sun);
        
        // 初始条件测试
        REQUIRE(geo.getT() == 0.0);
        REQUIRE(geo.getR() > 0.0);
        REQUIRE(geo.getTheta() > 0.0);
        REQUIRE(geo.getTheta() < M_PI);
        REQUIRE(geo.getPhi() >= 0.0);
        
        // 初始化参数测试
        geo.setInitialConditions(10.0, M_PI/2.0, 0.0, 0.0, 1.0);
        REQUIRE(geo.getR() == 10.0);
        REQUIRE(geo.getTheta() == M_PI/2.0);
        REQUIRE(geo.getPhi() == 0.0);
    }
    
    SECTION("测地线积分测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        Geodesic geo(bh_sun);
        
        // 设置初始条件：远离黑洞的测试粒子
        double r0 = 10.0 * rs;
        geo.setInitialConditions(r0, M_PI/2.0, 0.0, 0.1, 1.0);
        
        // 测试积分稳定性
        int steps = 1000;
        double dt = 0.01;
        
        std::vector<double> r_values, t_values;
        for (int i = 0; i < steps; ++i) {
            geo.stepRK4(dt);
            r_values.push_back(geo.getR());
            t_values.push_back(geo.getT());
        }
        
        // 验证数值稳定性
        for (size_t i = 1; i < r_values.size(); ++i) {
            REQUIRE(!std::isnan(r_values[i]));
            REQUIRE(!std::isinf(r_values[i]));
            REQUIRE(r_values[i] > rs); // 不应该进入事件视界
        }
        
        // 验证时间单调递增
        for (size_t i = 1; i < t_values.size(); ++i) {
            REQUIRE(t_values[i] >= t_values[i-1]);
        }
    }
    
    SECTION("径向自由落体测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        Geodesic geo(bh_sun);
        
        // 设置径向自由落体初始条件
        double r0 = 5.0 * rs;
        geo.setInitialConditions(r0, M_PI/2.0, 0.0, 0.0, 1.0);
        
        // 模拟径向自由落体
        int steps = 100;
        double dt = 0.001;
        
        std::vector<double> r_values;
        for (int i = 0; i < steps; ++i) {
            geo.stepRK4(dt);
            r_values.push_back(geo.getR());
            
            // 如果到达事件视界就停止
            if (geo.getR() <= rs * 1.01) {
                break;
            }
        }
        
        // 验证径向距离单调递减
        for (size_t i = 1; i < r_values.size(); ++i) {
            REQUIRE(r_values[i] <= r_values[i-1]);
        }
    }
}

TEST_CASE("RayTracing类射线追踪测试", "[RayTracing]") {
    
    SECTION("射线构造和基础测试") {
        BlackHole bh_sun(1.989e30);
        RayTracing ray_tracer(bh_sun);
        
        REQUIRE(ray_tracer.getMaxSteps() > 0);
        REQUIRE(ray_tracer.getStepSize() > 0.0);
        REQUIRE(ray_tracer.getEventHorizon() > 0.0);
    }
    
    SECTION("射线追踪基本功能测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        RayTracing ray_tracer(bh_sun);
        
        // 设置射线参数
        double impact_parameter = 2.0 * rs; // 光子球附近
        Vector3D source_position(100.0 * rs, 0.0, 0.0);
        Vector3D initial_direction(1.0, 0.0, 0.0); // 直接指向黑洞
        
        RayTracing::RayResult result = ray_tracer.traceRay(source_position, initial_direction);
        
        // 验证结果合理性
        REQUIRE(result.final_position.norm() > 0.0);
        REQUIRE(result.finished || result.escaped || result.captured);
        REQUIRE(result.steps <= ray_tracer.getMaxSteps());
    }
    
    SECTION("引力透镜效应测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        RayTracing ray_tracer(bh_sun);
        
        // 测试偏折角
        std::vector<double> impact_parameters = {5.0 * rs, 10.0 * rs, 20.0 * rs};
        std::vector<double> deflection_angles;
        
        for (double b : impact_parameters) {
            Vector3D source_position(b, -50.0 * rs, 0.0);
            Vector3D initial_direction(0.0, 1.0, 0.0); // 垂直于半径方向
            
            RayTracing::RayResult result = ray_tracer.traceRay(source_position, initial_direction);
            
            if (result.escaped) {
                // 计算最终方向与初始方向的夹角
                Vector3D final_direction = (result.final_position - result.last_position).normalized();
                double angle = std::acos(initial_direction.dot(final_direction));
                deflection_angles.push_back(angle);
            }
        }
        
        // 验证偏折角随碰撞参数增大而减小
        for (size_t i = 1; i < deflection_angles.size(); ++i) {
            REQUIRE(deflection_angles[i] <= deflection_angles[i-1]);
        }
    }
}

TEST_CASE("数值稳定性测试", "[NumericalStability]") {
    
    SECTION("Runge-Kutta 4阶积分器测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        Geodesic geo(bh_sun);
        
        // 设置远离黑洞的初始条件
        double r0 = 20.0 * rs;
        geo.setInitialConditions(r0, M_PI/2.0, 0.0, 0.05, 1.0);
        
        // 测试不同步长的稳定性
        std::vector<double> step_sizes = {0.1, 0.01, 0.001, 0.0001};
        
        for (double dt : step_sizes) {
            Geodesic geo_test = geo; // 复制初始状态
            int steps = 1000;
            
            bool stable = true;
            for (int i = 0; i < steps && stable; ++i) {
                geo_test.stepRK4(dt);
                
                // 检查数值稳定性
                if (std::isnan(geo_test.getR()) || std::isinf(geo_test.getR())) {
                    stable = false;
                    break;
                }
                
                if (geo_test.getR() < rs) {
                    stable = false; // 进入事件视界
                    break;
                }
            }
            
            REQUIRE(stable);
        }
    }
    
    SECTION("能量守恒测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        Geodesic geo(bh_sun);
        
        // 设置圆形轨道的初始条件
        double r0 = 8.0 * rs; // 在ISCO之外
        geo.setInitialConditions(r0, M_PI/2.0, 0.0, 
                                std::sqrt(bh_sun.g_constant * bh_sun.mass / (r0 * r0 * r0)), 
                                1.0);
        
        // 模拟长时间演化
        int steps = 10000;
        double dt = 0.001;
        
        // 计算初始能量
        double initial_energy = geo.getConservedEnergy();
        
        // 验证能量守恒
        for (int i = 0; i < steps; ++i) {
            geo.stepRK4(dt);
            double current_energy = geo.getConservedEnergy();
            
            double energy_error = std::abs(current_energy - initial_energy) / std::abs(initial_energy);
            REQUIRE(energy_error < 0.01); // 1%的能量误差
        }
    }
}

TEST_CASE("物理常数和单位测试", "[PhysicalConstants]") {
    
    SECTION("物理常数准确性测试") {
        BlackHole bh;
        
        // 测试引力常数
        REQUIRE(bh.g_constant == Approx(6.67430e-11).epsilon(1e-10));
        
        // 测试光速
        REQUIRE(bh.c_light == Approx(299792458.0).epsilon(1e-6));
    }
    
    SECTION("单位一致性测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        
        // 验证太阳的史瓦西半径约为2.95公里
        double expected_sun_rs = 2950.0; // 米
        REQUIRE(rs == Approx(expected_sun_rs).epsilon(0.01));
        
        // 验证史瓦西半径与质量的线性关系
        BlackHole bh_ten_sun(10.0 * 1.989e30);
        double rs_ten = 2.0 * bh_ten_sun.g_constant * bh_ten_sun.mass / (bh_ten_sun.c_light * bh_ten_sun.c_light);
        
        REQUIRE(rs_ten / rs == Approx(10.0).epsilon(1e-10));
    }
}

TEST_CASE("边界条件和错误处理测试", "[EdgeCases]") {
    
    SECTION("负质量和无效输入测试") {
        // 测试负质量黑洞（应该处理或抛出异常）
        REQUIRE_THROWS_AS(BlackHole(-1.0), std::invalid_argument);
        
        // 测试零质量黑洞
        BlackHole bh_zero(0.0);
        double rs = bh_zero.mass_to_schwarzschild_radius();
        REQUIRE(rs == 0.0);
    }
    
    SECTION("事件视界内初始条件测试") {
        BlackHole bh_sun(1.989e30);
        double rs = 2.0 * bh_sun.g_constant * bh_sun.mass / (bh_sun.c_light * bh_sun.c_light);
        Geodesic geo(bh_sun);
        
        // 在事件视界内设置初始条件
        double r0 = 0.5 * rs; // 在事件视界内
        geo.setInitialConditions(r0, M_PI/2.0, 0.0, 0.0, 1.0);
        
        // 应该立即标记为被捕获
        geo.stepRK4(0.01);
        REQUIRE(geo.isCaptured());
    }
    
    SECTION("数值溢出测试") {
        BlackHole bh_ultra_massive(1e15 * 1.989e30); // 超大质量黑洞
        Geodesic geo(bh_ultra_massive);
        
        // 测试在极大质量下的数值稳定性
        geo.setInitialConditions(1e6 * bh_ultra_massive.mass_to_schwarzschild_radius(), 
                               M_PI/2.0, 0.0, 1e-10, 1.0);
        
        geo.stepRK4(1e-6);
        
        REQUIRE(!std::isnan(geo.getR()));
        REQUIRE(!std::isinf(geo.getR()));
        REQUIRE(geo.getR() > 0.0);
    }
}