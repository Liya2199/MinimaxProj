/**
 * @file test_main.cpp
 * @brief 黑洞物理引擎测试主程序
 * @version 1.0.0
 * @date 2025-10-30
 */

#include <iostream>
#include <vector>
#include <cmath>
#include <chrono>
#include <iomanip>
#include "BlackHolePhysicsEngine.h"

using namespace BlackHolePhysics;
using namespace std;

// 测试结果统计
struct TestResults {
    int total_tests = 0;
    int passed_tests = 0;
    int failed_tests = 0;
    vector<string> failed_test_names;
    
    void add_result(const string& test_name, bool passed) {
        total_tests++;
        if (passed) {
            passed_tests++;
            cout << "  ✓ " << test_name << " PASSED" << endl;
        } else {
            failed_tests++;
            failed_test_names.push_back(test_name);
            cout << "  ✗ " << test_name << " FAILED" << endl;
        }
    }
};

// 测试辅助函数
template<typename T>
bool approximately_equal(T a, T b, T tolerance = 1e-10) {
    return std::abs(a - b) <= tolerance;
}

bool test_engine_creation() {
    cout << "测试引擎创建..." << endl;
    
    try {
        // 测试正常创建
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        cout << "  ✓ 引擎创建成功 (质量 = 1.0)" << endl;
        
        // 测试负质量（应该抛出异常）
        try {
            auto invalid_engine = std::make_unique<BlackHolePhysicsEngine>(-1.0);
            return false; // 不应该到达这里
        } catch (const PhysicsException& e) {
            cout << "  ✓ 负质量检测正常工作" << endl;
        }
        
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 引擎创建失败: " << e.what() << endl;
        return false;
    }
}

bool test_config_management() {
    cout << "测试配置管理..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 获取默认配置
        PhysicsConfig config = engine->get_config();
        
        if (!approximately_equal(config.black_hole_mass, 1.0)) {
            cout << "  ✗ 默认质量配置错误" << endl;
            return false;
        }
        
        // 修改配置
        config.tolerance = 1e-15;
        config.adaptive_stepping = false;
        
        engine->set_config(config);
        PhysicsConfig updated_config = engine->get_config();
        
        if (!approximately_equal(updated_config.tolerance, 1e-15) || 
            updated_config.adaptive_stepping != false) {
            cout << "  ✗ 配置更新失败" << endl;
            return false;
        }
        
        cout << "  ✓ 配置管理正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 配置管理测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_metric_calculations() {
    cout << "测试度规计算..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        const auto& metric = engine->get_metric();
        
        double r = 10.0;
        double theta = M_PI / 2.0;
        
        // 计算度规张量
        auto metric_matrix = metric.get_metric_matrix(r, theta);
        
        // 检查对角性质
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 4; ++j) {
                if (i != j && std::abs(metric_matrix[i][j]) > 1e-15) {
                    cout << "  ✗ 度规张量非对角元素不为零" << endl;
                    return false;
                }
            }
        }
        
        // 计算逆度规张量
        auto inverse_metric = metric.get_inverse_metric_matrix(r, theta);
        
        // 测试行列式
        double det = metric.determinant(r, theta);
        if (!std::isfinite(det) || std::abs(det) < 1e-15) {
            cout << "  ✗ 度规行列式异常" << endl;
            return false;
        }
        
        // 测试关键半径
        double rs = metric.get_schwarzschild_radius();
        double r_photon = metric.get_photon_sphere_radius();
        
        if (!approximately_equal(rs, 2.0) || !approximately_equal(r_photon, 3.0)) {
            cout << "  ✗ 关键半径计算错误" << endl;
            return false;
        }
        
        cout << "  ✓ 度规计算正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 度规计算测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_geodesic_computation() {
    cout << "测试测地线计算..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 设置初始条件
        Vec4 position(0.0, 20.0, M_PI/2.0, 0.0);
        Vec4 velocity(1.0, 0.0, 0.0, 0.05);
        GeodesicState initial_state(position, velocity, 0.0);
        
        // 计算测地线
        GeodesicState final_state = engine->compute_geodesic(initial_state, 10.0);
        
        // 检查结果有效性
        if (!std::isfinite(final_state.position[0]) || 
            !std::isfinite(final_state.position[1])) {
            cout << "  ✗ 测地线计算结果无效" << endl;
            return false;
        }
        
        // 检查仿射参数
        if (!approximately_equal(final_state.affine_parameter, 10.0, 1e-6)) {
            cout << "  ✗ 仿射参数不正确" << endl;
            return false;
        }
        
        cout << "  ✓ 测地线计算正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 测地线计算测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_conserved_quantities() {
    cout << "测试守恒量计算..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 测试点粒子
        Vec4 position(0.0, 10.0, M_PI/2.0, 0.0);
        Vec4 velocity(1.0, 0.0, 0.0, 0.1);
        GeodesicState state(position, velocity);
        
        double energy = engine->compute_conserved_energy(state);
        double angular_momentum = engine->compute_conserved_angular_momentum(state);
        
        if (!std::isfinite(energy) || !std::isfinite(angular_momentum)) {
            cout << "  ✗ 守恒量计算结果无效" << endl;
            return false;
        }
        
        cout << "  ✓ 守恒量计算正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 守恒量计算测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_unit_conversions() {
    cout << "测试单位转换..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 测试质量转换
        auto [mass_value, mass_unit] = engine->convert_mass_to_solar_units(1.0);
        if (!std::isfinite(mass_value) || mass_unit != "solar masses") {
            cout << "  ✗ 质量转换失败" << endl;
            return false;
        }
        
        // 测试长度转换
        auto [length_value, length_unit] = engine->convert_length_to_km(1.0);
        if (!std::isfinite(length_value) || length_unit != "km") {
            cout << "  ✗ 长度转换失败" << endl;
            return false;
        }
        
        // 测试时间转换
        auto [time_value, time_unit] = engine->convert_time_to_seconds(1.0);
        if (!std::isfinite(time_value) || time_unit != "seconds") {
            cout << "  ✗ 时间转换失败" << endl;
            return false;
        }
        
        cout << "  ✓ 单位转换正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 单位转换测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_numerical_stability() {
    cout << "测试数值稳定性..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 测试边界条件
        try {
            // 尝试在事件视界内计算（应该抛出异常）
            const auto& metric = engine->get_metric();
            double rs = metric.get_schwarzschild_radius();
            double invalid_r = rs * 0.9; // 在视界内
            
            auto matrix = metric.get_metric_matrix(invalid_r, M_PI/2.0);
            
            cout << "  ✗ 边界条件检测失败" << endl;
            return false;
            
        } catch (const BoundaryConditionException& e) {
            cout << "  ✓ 边界条件检测正常工作" << endl;
        }
        
        // 测试数值精度
        PhysicsConfig config = engine->get_config();
        config.tolerance = 1e-20; // 极高的精度要求
        
        try {
            engine->set_config(config);
            cout << "  ✓ 数值精度控制正常工作" << endl;
        } catch (const NumericalInstabilityException& e) {
            cout << "  ✓ 数值精度检查正常工作" << endl;
        }
        
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 数值稳定性测试失败: " << e.what() << endl;
        return false;
    }
}

bool test_light_ray_computation() {
    cout << "测试光线轨迹计算..." << endl;
    
    try {
        auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
        
        // 测试正常光线
        auto ray = engine->compute_light_ray(5.0, 20.0, 5.0);
        
        if (ray.size() < 2) {
            cout << "  ✗ 光线轨迹点不足" << endl;
            return false;
        }
        
        // 检查轨迹点有效性
        for (const auto& point : ray) {
            if (!std::isfinite(point[0]) || !std::isfinite(point[1])) {
                cout << "  ✗ 光线轨迹包含无效点" << endl;
                return false;
            }
        }
        
        cout << "  ✓ 光线轨迹计算正常工作" << endl;
        return true;
        
    } catch (const std::exception& e) {
        cout << "  ✗ 光线轨迹计算测试失败: " << e.what() << endl;
        return false;
    }
}

void run_performance_benchmark() {
    cout << "\n=== 性能基准测试 ===" << endl;
    
    auto engine = std::make_unique<BlackHolePhysicsEngine>(1.0);
    
    // 测地线计算性能测试
    const int num_runs = 1000;
    Vec4 position(0.0, 20.0, M_PI/2.0, 0.0);
    Vec4 velocity(1.0, 0.0, 0.0, 0.05);
    GeodesicState initial_state(position, velocity, 0.0);
    
    cout << "运行 " << num_runs << " 次测地线计算..." << endl;
    
    auto start_time = chrono::high_resolution_clock::now();
    
    for (int i = 0; i < num_runs; ++i) {
        engine->compute_geodesic(initial_state, 5.0);
    }
    
    auto end_time = chrono::high_resolution_clock::now();
    auto duration = chrono::duration_cast<chrono::milliseconds>(end_time - start_time);
    
    double avg_time = duration.count() / static_cast<double>(num_runs);
    
    cout << fixed << setprecision(2);
    cout << "  总时间: " << duration.count() << " ms" << endl;
    cout << "  平均时间: " << avg_time << " ms/次" << endl;
    cout << "  计算速度: " << (1000.0 / avg_time) << " 次/秒" << endl;
    
    // 度规计算性能测试
    cout << "\n运行 10000 次度规计算..." << endl;
    
    start_time = chrono::high_resolution_clock::now();
    
    const auto& metric = engine->get_metric();
    for (int i = 0; i < 10000; ++i) {
        metric.get_metric_matrix(10.0 + i * 0.001, M_PI/2.0);
    }
    
    end_time = chrono::high_resolution_clock::now();
    duration = chrono::duration_cast<chrono::milliseconds>(end_time - start_time);
    
    avg_time = duration.count() / 10000.0;
    
    cout << "  总时间: " << duration.count() << " ms" << endl;
    cout << "  平均时间: " << avg_time * 1000.0 << " μs/次" << endl;
    cout << "  计算速度: " << (1000000.0 / avg_time) << " 次/秒" << endl;
}

int main(int argc, char* argv[]) {
    cout << "黑洞物理引擎测试套件" << endl;
    cout << "========================" << endl;
    
    // 检查命令行参数
    bool run_benchmarks = false;
    for (int i = 1; i < argc; ++i) {
        string arg = argv[i];
        if (arg == "--benchmark" || arg == "-b") {
            run_benchmarks = true;
        } else if (arg == "--help" || arg == "-h") {
            cout << "用法: " << argv[0] << " [选项]" << endl;
            cout << "选项:" << endl;
            cout << "  --benchmark, -b  运行性能基准测试" << endl;
            cout << "  --help, -h      显示此帮助信息" << endl;
            return 0;
        }
    }
    
    TestResults results;
    
    // 运行所有测试
    cout << "\n=== 单元测试 ===" << endl;
    
    results.add_result("引擎创建", test_engine_creation());
    results.add_result("配置管理", test_config_management());
    results.add_result("度规计算", test_metric_calculations());
    results.add_result("测地线计算", test_geodesic_computation());
    results.add_result("守恒量计算", test_conserved_quantities());
    results.add_result("单位转换", test_unit_conversions());
    results.add_result("数值稳定性", test_numerical_stability());
    results.add_result("光线轨迹计算", test_light_ray_computation());
    
    // 显示测试结果
    cout << "\n=== 测试结果 ===" << endl;
    cout << "总测试数: " << results.total_tests << endl;
    cout << "通过测试: " << results.passed_tests << endl;
    cout << "失败测试: " << results.failed_tests << endl;
    
    if (results.failed_tests > 0) {
        cout << "\n失败的测试:" << endl;
        for (const auto& name : results.failed_test_names) {
            cout << "  - " << name << endl;
        }
    }
    
    bool all_passed = (results.failed_tests == 0);
    
    if (all_passed) {
        cout << "\n✓ 所有测试通过！" << endl;
    } else {
        cout << "\n✗ 部分测试失败！" << endl;
    }
    
    // 运行性能基准测试
    if (run_benchmarks || all_passed) {
        run_performance_benchmark();
    }
    
    return all_passed ? 0 : 1;
}