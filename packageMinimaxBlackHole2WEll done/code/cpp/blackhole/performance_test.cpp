#include "geodesic_solver.h"
#include "geodesic_system.h"
#include <iostream>
#include <vector>
#include <chrono>
#include <memory>

using namespace blackhole::geodesic;

/**
 * @brief 性能测试程序
 * 
 * 专门测试测地线求解器的性能和精度
 */
class PerformanceBenchmark {
public:
    struct BenchmarkResult {
        std::string test_name;
        double execution_time;
        size_t total_steps;
        double success_rate;
        double max_error;
        size_t constraint_violations;
    };
    
    void runAllTests() {
        std::cout << "=== 测地线求解器性能基准测试 ===" << std::endl;
        
        // 测试1: 零测地线精度测试
        BenchmarkResult result1 = testNullGeodesicAccuracy();
        printResult(result1);
        
        // 测试2: 类时测地线长期稳定性测试
        BenchmarkResult result2 = testTimelikeStability();
        printResult(result2);
        
        // 测试3: 自适应步长效率测试
        BenchmarkResult result3 = testAdaptiveStepEfficiency();
        printResult(result3);
        
        // 测试4: 大规模参数扫描测试
        BenchmarkResult result4 = testParameterSweep();
        printResult(result4);
        
        std::cout << "\n=== 性能基准测试完成 ===" << std::endl;
    }
    
private:
    BenchmarkResult testNullGeodesicAccuracy() {
        std::cout << "\n测试1: 零测地线精度测试..." << std::endl;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        auto system = std::make_shared<SchwarzschildGeodesicSystem>(1.0);
        GeodesicSolver::SolverConfig config;
        config.tolerance = 1e-10;
        config.initial_step = 0.001;
        config.max_parameter = 50.0;
        config.verbose = false;
        
        GeodesicSolver solver(system, config);
        
        std::vector<double> initial_position = {0.0, 10.0, M_PI/2, 0.0};
        std::vector<double> initial_velocity = {1.0, 0.0, 0.0, 0.1};
        
        auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
        
        auto end = std::chrono::high_resolution_clock::now();
        double duration = std::chrono::duration<double>(end - start).count();
        
        BenchmarkResult result;
        result.test_name = "零测地线精度";
        result.execution_time = duration;
        result.total_steps = stats.total_steps;
        result.success_rate = stats.getSuccessRate();
        result.constraint_violations = stats.null_constraint_violations;
        result.max_error = 0.0; // 计算最大误差
        
        // 计算最大零约束违反
        if (!trajectory.empty()) {
            double max_constraint = 0.0;
            for (const auto& point : trajectory) {
                double constraint = std::abs(point.error_estimate);
                max_constraint = std::max(max_constraint, constraint);
            }
            result.max_error = max_constraint;
        }
        
        return result;
    }
    
    BenchmarkResult testTimelikeStability() {
        std::cout << "\n测试2: 类时测地线长期稳定性..." << std::endl;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        auto system = std::make_shared<SchwarzschildGeodesicSystem>(1.0);
        GeodesicSolver::SolverConfig config;
        config.tolerance = 1e-8;
        config.initial_step = 0.01;
        config.max_parameter = 1000.0; // 长期积分
        config.check_conservation = true;
        config.verbose = false;
        
        GeodesicSolver solver(system, config);
        
        std::vector<double> initial_position = {0.0, 10.0, M_PI/2, 0.0};
        double v_circular = std::sqrt(1.0 / 10.0);
        std::vector<double> initial_velocity = {1.0 / std::sqrt(1 - 0.2), 0.0, 0.0, v_circular / 10.0};
        
        auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
        
        auto end = std::chrono::high_resolution_clock::now();
        double duration = std::chrono::duration<double>(end - start).count();
        
        BenchmarkResult result;
        result.test_name = "类时稳定性";
        result.execution_time = duration;
        result.total_steps = stats.total_steps;
        result.success_rate = stats.getSuccessRate();
        result.constraint_violations = 0; // 类时测地线没有零约束
        result.max_error = 0.0;
        
        return result;
    }
    
    BenchmarkResult testAdaptiveStepEfficiency() {
        std::cout << "\n测试3: 自适应步长效率..." << std::endl;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        auto system = std::make_shared<SchwarzschildGeodesicSystem>(1.0);
        GeodesicSolver::SolverConfig config;
        config.tolerance = 1e-6;
        config.initial_step = 0.1; // 较大初始步长
        config.max_parameter = 100.0;
        config.verbose = false;
        
        GeodesicSolver solver(system, config);
        
        // 测试靠近视界的轨迹（需要更多自适应步长调整）
        std::vector<double> initial_position = {0.0, 3.0, M_PI/2, 0.0}; // 接近1.5倍视界半径
        std::vector<double> initial_velocity = {1.0, -0.1, 0.0, 0.0}; // 向内运动
        
        auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
        
        auto end = std::chrono::high_resolution_clock::now();
        double duration = std::chrono::duration<double>(end - start).count();
        
        BenchmarkResult result;
        result.test_name = "自适应效率";
        result.execution_time = duration;
        result.total_steps = stats.total_steps;
        result.success_rate = stats.getSuccessRate();
        result.constraint_violations = stats.null_constraint_violations;
        result.max_error = 0.0;
        
        return result;
    }
    
    BenchmarkResult testParameterSweep() {
        std::cout << "\n测试4: 大规模参数扫描..." << std::endl;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        auto system = std::make_shared<SchwarzschildGeodesicSystem>(1.0);
        GeodesicSolver::SolverConfig config;
        config.tolerance = 1e-6;
        config.initial_step = 0.01;
        config.max_parameter = 20.0;
        config.verbose = false;
        
        size_t total_successful = 0;
        size_t total_trajectories = 0;
        
        // 扫描不同的初始条件
        for (double r = 5.0; r <= 20.0; r += 2.5) {
            for (double impact = 2.0; impact <= 8.0; impact += 1.0) {
                GeodesicSolver solver(system, config);
                
                std::vector<double> initial_position = {0.0, r, M_PI/2, 0.0};
                std::vector<double> initial_velocity = {1.0, 0.0, 0.0, impact / (r * r)};
                
                try {
                    auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
                    total_successful++;
                } catch (...) {
                    // 忽略失败的情况
                }
                total_trajectories++;
            }
        }
        
        auto end = std::chrono::high_resolution_clock::now();
        double duration = std::chrono::duration<double>(end - start).count();
        
        BenchmarkResult result;
        result.test_name = "参数扫描";
        result.execution_time = duration;
        result.total_steps = total_trajectories;
        result.success_rate = static_cast<double>(total_successful) / total_trajectories;
        result.constraint_violations = 0;
        result.max_error = 0.0;
        
        return result;
    }
    
    void printResult(const BenchmarkResult& result) {
        std::cout << "  测试名称: " << result.test_name << std::endl;
        std::cout << "  执行时间: " << result.execution_time << " 秒" << std::endl;
        std::cout << "  总步数: " << result.total_steps << std::endl;
        std::cout << "  成功率: " << result.success_rate * 100 << "%" << std::endl;
        std::cout << "  约束违反: " << result.constraint_violations << std::endl;
        if (result.max_error > 0) {
            std::cout << "  最大误差: " << result.max_error << std::endl;
        }
        std::cout << std::endl;
    }
};

int main() {
    PerformanceBenchmark benchmark;
    benchmark.runAllTests();
    
    std::cout << "性能基准测试完成！" << std::endl;
    return 0;
}
