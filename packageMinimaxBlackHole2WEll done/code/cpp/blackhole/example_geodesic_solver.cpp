#include "geodesic_solver.h"
#include "geodesic_system.h"
#include <iostream>
#include <vector>
#include <cmath>
#include <memory>

using namespace blackhole::geodesic;

/**
 * @brief 演示程序：使用C++测地线求解器计算Schwarzschild黑洞的测地线
 * 
 * 这个程序展示了如何使用我们实现的Cash-Karp RK求解器来计算：
 * 1. 零测地线（光线轨迹）
 * 2. 类时测地线（粒子轨迹）
 * 3. 事件视界和光球效应
 */
void demonstrateNullGeodesic() {
    std::cout << "\n=== 零测地线（光线）轨迹计算 ===" << std::endl;
    
    // 创建Schwarzschild测地线系统
    double mass = 1.0; // 单位质量
    auto system = std::make_shared<SchwarzschildGeodesicSystem>(
        mass, SchwarzschildGeodesicSystem::CoordinateType::SCHWARZSCHILD);
    
    // 配置求解器
    GeodesicSolver::SolverConfig config;
    config.initial_step = 0.001;
    config.tolerance = 1e-6;
    config.max_parameter = 100.0;
    config.verbose = true;
    
    // 配置零测地线参数
    config.null_geodesic_params.horizon_radius = 2.0 * mass;
    config.null_geodesic_params.escape_radius = 50.0 * mass;
    config.null_geodesic_params.boundary = NullGeodesicHandler::BoundaryCondition::ABSORBING;
    config.null_geodesic_params.impact_parameter = 4.0 * mass; // 接近临界碰撞参数
    
    // 配置边界检测
    config.boundary_settings.horizon_radius = 2.0 * mass;
    config.boundary_settings.escape_radius = 50.0 * mass;
    config.boundary_settings.max_distance = 100.0;
    
    // 创建求解器
    GeodesicSolver solver(system, config);
    
    // 设置光线初始条件：径向方向，冲击参数为4M
    std::vector<double> initial_position = {0.0, 20.0 * mass, M_PI/2, 0.0}; // t=0, r=20M, θ=π/2, φ=0
    std::vector<double> initial_velocity = {1.0, 0.0, 0.0, 0.01}; // 初始dt/dλ=1, 径向速度=0, 小角度速度
    
    std::cout << "计算冲击参数为 " << config.null_geodesic_params.impact_parameter 
              << " 的光线轨迹..." << std::endl;
    
    auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
    
    // 输出统计信息
    std::cout << "\n积分统计：" << std::endl;
    std::cout << "总步数: " << stats.total_steps << std::endl;
    std::cout << "拒绝步数: " << stats.rejected_steps << std::endl;
    std::cout << "成功率: " << stats.getSuccessRate() * 100 << "%" << std::endl;
    std::cout << "零约束违反次数: " << stats.null_constraint_violations << std::endl;
    std::cout << "边界事件数: " << stats.boundary_events << std::endl;
    
    // 保存轨迹
    if (!trajectory.empty()) {
        std::string filename = "null_geodesic_trajectory.dat";
        if (solver.saveTrajectory(trajectory, filename)) {
            std::cout << "轨迹已保存到: " << filename << std::endl;
        }
    }
    
    // 分析结果
    if (!stats.events.empty()) {
        std::cout << "\n边界事件:" << std::endl;
        for (const auto& event : stats.events) {
            std::cout << "- " << event.description 
                     << " at 参数=" << event.parameter << std::endl;
        }
    }
}

void demonstrateTimelikeGeodesic() {
    std::cout << "\n=== 类时测地线（粒子）轨迹计算 ===" << std::endl;
    
    // 创建Schwarzschild测地线系统
    double mass = 1.0;
    auto system = std::make_shared<SchwarzschildGeodesicSystem>(
        mass, SchwarzschildGeodesicSystem::CoordinateType::SCHWARZSCHILD);
    
    // 配置求解器
    GeodesicSolver::SolverConfig config;
    config.initial_step = 0.01;
    config.tolerance = 1e-8;
    config.max_parameter = 500.0;
    config.verbose = true;
    config.check_conservation = true;
    
    // 配置边界检测
    config.boundary_settings.horizon_radius = 2.0 * mass;
    config.boundary_settings.escape_radius = 30.0 * mass;
    
    GeodesicSolver solver(system, config);
    
    // 设置圆形轨道初始条件：r=10M，符合圆形轨道条件
    std::vector<double> initial_position = {0.0, 10.0 * mass, M_PI/2, 0.0};
    
    // 对于Schwarzschild时空，圆形轨道的切向速度为：v = sqrt(M/r)
    double v_circular = std::sqrt(mass / (10.0 * mass)); // = sqrt(0.1)
    std::vector<double> initial_velocity = {1.0 / std::sqrt(1 - 2*mass/(10.0*mass)), 
                                          0.0, 0.0, v_circular / (10.0 * mass)};
    
    std::cout << "计算半径 r=10M 的圆形轨道..." << std::endl;
    std::cout << "理论圆形轨道速度: " << v_circular << std::endl;
    
    auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
    
    // 输出统计
    std::cout << "\n积分统计:" << std::endl;
    std::cout << "总步数: " << stats.total_steps << std::endl;
    std::cout << "成功率: " << stats.getSuccessRate() * 100 << "%" << std::endl;
    std::cout << "运行时间: " << stats.total_time << "秒" << std::endl;
    
    // 检查能量守恒
    if (!trajectory.empty() && config.check_conservation) {
        std::cout << "\n能量守恒分析:" << std::endl;
        std::vector<double> energy_values;
        
        for (size_t i = 0; i < trajectory.size(); i += 100) { // 每100个点检查一次
            const auto& point = trajectory[i];
            if (!point.conserved.empty()) {
                energy_values.push_back(point.conserved[0]); // 能量
            }
        }
        
        if (!energy_values.empty()) {
            double energy_mean = 0.0;
            for (double E : energy_values) {
                energy_mean += E;
            }
            energy_mean /= energy_values.size();
            
            double energy_std = 0.0;
            for (double E : energy_values) {
                energy_std += (E - energy_mean) * (E - energy_mean);
            }
            energy_std = std::sqrt(energy_std / energy_values.size());
            
            std::cout << "平均能量: " << energy_mean << std::endl;
            std::cout << "能量标准差: " << energy_std << std::endl;
            std::cout << "能量漂移: " << (energy_std / std::abs(energy_mean)) * 100 << "%" << std::endl;
        }
    }
    
    // 保存轨迹
    if (!trajectory.empty()) {
        std::string filename = "timelike_geodesic_trajectory.dat";
        if (solver.saveTrajectory(trajectory, filename)) {
            std::cout << "轨迹已保存到: " << filename << std::endl;
        }
    }
}

void demonstratePhotonSphere() {
    std::cout << "\n=== 光球效应演示 ===" << std::endl;
    
    double mass = 1.0;
    auto system = std::make_shared<SchwarzschildGeodesicSystem>(mass);
    
    // 测试不同碰撞参数的光线
    std::vector<double> impact_parameters = {3.5, 3.0, 2.5, 2.0}; // 临界值 ~3*sqrt(3)*M ≈ 5.196M
    
    std::cout << "临界碰撞参数: " << 3.0 * std::sqrt(3.0) * mass << "M" << std::endl;
    
    for (double b : impact_parameters) {
        std::cout << "\n--- 冲击参数 b = " << b << "M ---" << std::endl;
        
        GeodesicSolver::SolverConfig config;
        config.initial_step = 0.001;
        config.tolerance = 1e-6;
        config.max_parameter = 200.0;
        config.verbose = false;
        
        config.null_geodesic_params.impact_parameter = b * mass;
        config.null_geodesic_params.horizon_radius = 2.0 * mass;
        config.null_geodesic_params.escape_radius = 100.0 * mass;
        
        GeodesicSolver solver(system, config);
        
        // 从左侧远处入射的光线
        std::vector<double> initial_position = {0.0, -50.0 * mass, M_PI/2, 0.0};
        std::vector<double> initial_velocity = {1.0, 1.0, 0.0, 0.0};
        
        auto [trajectory, stats] = solver.solve(initial_position, initial_velocity);
        
        // 分析结果
        std::string result;
        if (!stats.events.empty()) {
            for (const auto& event : stats.events) {
                if (event.type == BoundaryDetector::BoundaryType::CAPTURED) {
                    result = "被黑洞捕获";
                    break;
                } else if (event.type == BoundaryDetector::BoundaryType::ESCAPE_BOUNDARY) {
                    result = "逃逸到无穷远";
                    break;
                } else if (event.type == BoundaryDetector::BoundaryType::EVENT_HORIZON) {
                    result = "穿越事件视界";
                    break;
                }
            }
        } else {
            result = "未检测到边界事件";
        }
        
        std::cout << "结果: " << result << std::endl;
        std::cout << "轨迹点数: " << trajectory.size() << std::endl;
        std::cout << "总步数: " << stats.total_steps << std::endl;
        
        // 保存轨迹
        std::string filename = "photon_sphere_b" + std::to_string(static_cast<int>(b*10)) + ".dat";
        solver.saveTrajectory(trajectory, filename);
    }
}

int main() {
    std::cout << "C++ 测地线方程求解器演示程序" << std::endl;
    std::cout << "实现功能：" << std::endl;
    std::cout << "1. Cash-Karp 4(5) Runge-Kutta 算法" << std::endl;
    std::cout << "2. 自适应步长控制" << std::endl;
    std::cout << "3. 零测地线特化处理" << std::endl;
    std::cout << "4. 边界条件检测" << std::endl;
    std::cout << "5. Schwarzschild 度规支持" << std::endl;
    
    try {
        // 演示零测地线
        demonstrateNullGeodesic();
        
        // 演示类时测地线
        demonstrateTimelikeGeodesic();
        
        // 演示光球效应
        demonstratePhotonSphere();
        
        std::cout << "\n演示程序完成！" << std::endl;
        std::cout << "请查看生成的轨迹文件以分析结果。" << std::endl;
        
    } catch (const std::exception& e) {
        std::cerr << "错误: " << e.what() << std::endl;
        return 1;
    }
    
    return 0;
}
