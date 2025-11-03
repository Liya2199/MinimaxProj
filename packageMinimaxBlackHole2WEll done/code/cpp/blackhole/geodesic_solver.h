#ifndef GEODESIC_SOLVER_H
#define GEODESIC_SOLVER_H

#include "cash_karp_rk.h"
#include "adaptive_step_controller.h"
#include "geodesic_system.h"
#include "null_geodesic_handler.h"
#include "boundary_detector.h"
#include <vector>
#include <memory>
#include <functional>
#include <optional>
#include <iostream>
#include <fstream>
#include <chrono>

namespace blackhole {
namespace geodesic {

/**
 * @brief 测地线求解器主类
 * 
 * 整合所有组件提供完整的测地线求解功能：
 * - Cash-Karp 4(5) Runge-Kutta积分
 * - 自适应步长控制
 * - 零测地线特化处理
 * - 边界条件检测
 * - 事件监听和统计
 */
class GeodesicSolver {
public:
    struct SolverConfig {
        // 积分参数
        double initial_step = 0.01;           // 初始步长
        double min_step = 1e-12;              // 最小步长
        double max_step = 1.0;                // 最大步长
        double tolerance = 1e-8;              // 误差容差
        
        // 步长控制策略
        AdaptiveStepController::ScaleStrategy scale_strategy = 
            AdaptiveStepController::ScaleStrategy::MIXED;
        
        // 最大积分参数范围
        double max_parameter = 1000.0;        // 最大仿射参数
        
        // 零测地线设置
        NullGeodesicHandler::NullGeodesicParams null_geodesic_params;
        
        // 边界检测设置
        BoundaryDetector::DetectionSettings boundary_settings;
        
        // 输出控制
        bool save_trajectory = true;          // 是否保存轨迹
        bool save_conserved_quantities = true; // 是否保存守恒量
        size_t output_interval = 100;         // 输出间隔
        std::string output_file = "geodesic_trajectory.dat";
        
        // 统计和控制
        bool verbose = true;                  // 详细输出
        bool check_conservation = true;       // 检查守恒量
    };
    
    struct TrajectoryPoint {
        double parameter;                     // 仿射参数
        std::vector<double> position;         // 位置坐标
        std::vector<double> velocity;         // 切向量
        std::vector<double> conserved;        // 守恒量
        double step_size;                     // 使用的步长
        double error_estimate;                // 误差估计
        
        TrajectoryPoint() = default;
        TrajectoryPoint(double param, const std::vector<double>& pos, 
                       const std::vector<double>& vel)
            : parameter(param), position(pos), velocity(vel) {}
    };
    
    struct IntegrationStatistics {
        size_t total_steps = 0;
        size_t rejected_steps = 0;
        size_t boundary_events = 0;
        size_t null_constraint_violations = 0;
        double total_time = 0.0;
        std::vector<BoundaryDetector::BoundaryEvent> events;
        
        double getSuccessRate() const {
            return total_steps > 0 ? 
                static_cast<double>(total_steps - rejected_steps) / total_steps : 0.0;
        }
    };
    
    GeodesicSolver() = default;
    
    explicit GeodesicSolver(std::shared_ptr<GeodesicSystem> system)
        : system_(std::move(system)) {}
    
    GeodesicSolver(std::shared_ptr<GeodesicSystem> system, const SolverConfig& config)
        : system_(std::move(system)), config_(config) {
        initializeComponents();
    }
    
    /**
     * @brief 求解测地线
     * @param initial_position 初始位置
     * @param initial_velocity 初始切向量
     * @param max_parameter 最大仿射参数
     * @return 轨迹和统计信息
     */
    std::pair<std::vector<TrajectoryPoint>, IntegrationStatistics> solve(
        const std::vector<double>& initial_position,
        const std::vector<double>& initial_velocity,
        double max_parameter = -1.0) {
        
        if (!system_) {
            throw std::runtime_error("未设置测地线系统");
        }
        
        auto start_time = std::chrono::high_resolution_clock::now();
        
        // 验证初始条件
        if (!system_->validateState(system_->buildState(initial_position, initial_velocity))) {
            throw std::invalid_argument("无效的初始条件");
        }
        
        // 初始化状态
        std::vector<double> y = system_->buildState(initial_position, initial_velocity);
        std::vector<double> y_old;
        double x = 0.0; // 仿射参数
        double h = config_.initial_step;
        
        if (max_parameter > 0) {
            config_.max_parameter = max_parameter;
        }
        
        // 初始化轨迹和统计
        std::vector<TrajectoryPoint> trajectory;
        IntegrationStatistics stats;
        
        // 初始输出
        if (config_.save_trajectory) {
            trajectory.emplace_back(x, initial_position, initial_velocity);
        }
        
        if (config_.check_conservation && system_->getGeodesicType() == GeodesicSystem::GeodesicType::NULL_) {
            // 验证零测地线约束
            double constraint = null_handler_->validateNullConstraint(
                *system_, initial_position, initial_velocity);
            if (constraint > 1e-6) {
                if (config_.verbose) {
                    std::cout << "警告：初始零测地线约束违反程度：" << constraint << std::endl;
                }
            }
        }
        
        if (config_.verbose) {
            std::cout << "开始积分测地线..." << std::endl;
            std::cout << "初始位置：[";
            for (size_t i = 0; i < initial_position.size(); ++i) {
                std::cout << initial_position[i] << (i < initial_position.size()-1 ? ", " : "");
            }
            std::cout << "]" << std::endl;
            std::cout << "初始步长：" << h << std::endl;
        }
        
        // 主积分循环
        while (x < config_.max_parameter) {
            // 检查边界条件
            std::optional<BoundaryDetector::BoundaryEvent> boundary_event = 
                boundary_detector_->detectBoundary(*system_, x, y, y_old, stats.total_steps);
            
            if (boundary_event.has_value()) {
                BoundaryDetector::BoundaryEvent event = boundary_event.value();
                stats.events.push_back(event);
                stats.boundary_events++;
                
                if (config_.verbose) {
                    std::cout << "边界事件：" << event.description 
                             << " at 参数=" << event.parameter << std::endl;
                }
                
                // 根据事件类型决定是否继续
                if (event.type == BoundaryDetector::BoundaryType::PHYSICAL_SINGULARITY ||
                    event.type == BoundaryDetector::BoundaryType::NUMERICAL_FAILURE) {
                    break;
                }
                
                // 如果是收敛或逃逸，终止积分
                if (event.type == BoundaryDetector::BoundaryType::CONVERGED ||
                    event.type == BoundaryDetector::BoundaryType::ESCAPE_BOUNDARY) {
                    break;
                }
            }
            
            // 检查零测地线约束（如果是光线）
            if (system_->getGeodesicType() == GeodesicSystem::GeodesicType::NULL_) {
                std::vector<double> coords = system_->extractCoordinates(y);
                std::vector<double> tangent = system_->extractTangent(y);
                
                double constraint = null_handler_->validateNullConstraint(*system_, coords, tangent);
                if (constraint > 1e-6) {
                    stats.null_constraint_violations++;
                    if (config_.verbose && stats.null_constraint_violations % 1000 == 0) {
                        std::cout << "零测地线约束违反次数：" << stats.null_constraint_violations << std::endl;
                    }
                }
            }
            
            // 执行自适应步长积分
            std::vector<double> dydx;
            system_->derivs(x, y, dydx);
            
            std::vector<double> yscal = step_controller_->computeErrorScale(
                y, dydx, h, config_.scale_strategy);
            
            double hdid, hnext, max_error;
            bool step_rejected;
            
            bool success = step_controller_->adaptiveStep(
                [this](double xx, const std::vector<double>& yy, std::vector<double>& ddydx) {
                    system_->derivs(xx, yy, ddydx);
                },
                x, y, h, config_.tolerance, yscal, hdid, hnext, max_error, step_rejected);
            
            if (!success) {
                if (config_.verbose) {
                    std::cout << "步被拒绝，重试..." << std::endl;
                }
                continue;
            }
            
            x += hdid;
            h = hnext;
            
            // 输出当前点
            if (config_.save_trajectory && stats.total_steps % config_.output_interval == 0) {
                TrajectoryPoint point;
                point.parameter = x;
                point.position = system_->extractCoordinates(y);
                point.velocity = system_->extractTangent(y);
                point.step_size = hdid;
                point.error_estimate = max_error;
                
                if (config_.save_conserved_quantities && config_.check_conservation) {
                    point.conserved = system_->computeConservedQuantities(y);
                }
                
                trajectory.push_back(point);
            }
            
            stats.total_steps++;
            y_old = y;
            
            // 进度报告
            if (config_.verbose && stats.total_steps % 1000 == 0) {
                double progress = x / config_.max_parameter * 100.0;
                std::cout << "进度：" << progress << "%, 步数：" << stats.total_steps 
                         << ", 当前步长：" << h << std::endl;
            }
        }
        
        // 计算运行时间
        auto end_time = std::chrono::high_resolution_clock::now();
        stats.total_time = std::chrono::duration<double>(end_time - start_time).count();
        
        // 保存最终统计
        stats.rejected_steps = step_controller_->getStatistics().rejected_steps;
        
        if (config_.verbose) {
            std::cout << "积分完成！" << std::endl;
            std::cout << "总步数：" << stats.total_steps << std::endl;
            std::cout << "拒绝步数：" << stats.rejected_steps << std::endl;
            std::cout << "成功率：" << stats.getSuccessRate() * 100 << "%" << std::endl;
            std::cout << "运行时间：" << stats.total_time << "秒" << std::endl;
        }
        
        return {trajectory, stats};
    }
    
    /**
     * @brief 设置测地线系统
     */
    void setSystem(std::shared_ptr<GeodesicSystem> system) {
        system_ = std::move(system);
    }
    
    /**
     * @brief 设置配置
     */
    void setConfig(const SolverConfig& config) {
        config_ = config;
    }
    
    /**
     * @brief 保存轨迹到文件
     */
    bool saveTrajectory(const std::vector<TrajectoryPoint>& trajectory,
                       const std::string& filename = "") const {
        std::string output_file = filename.empty() ? config_.output_file : filename;
        
        std::ofstream out(output_file);
        if (!out.is_open()) {
            std::cerr << "无法打开输出文件：" << output_file << std::endl;
            return false;
        }
        
        // 写入头部信息
        out << "# 测地线轨迹数据\n";
        out << "# 格式：参数 位置分量... 速度分量... 守恒量... 步长 误差\n";
        
        for (const auto& point : trajectory) {
            out << point.parameter;
            
            for (double pos : point.position) {
                out << " " << pos;
            }
            
            for (double vel : point.velocity) {
                out << " " << vel;
            }
            
            for (double cons : point.conserved) {
                out << " " << cons;
            }
            
            out << " " << point.step_size << " " << point.error_estimate << "\n";
        }
        
        out.close();
        return true;
    }
    
    /**
     * @brief 获取组件引用
     */
    std::shared_ptr<GeodesicSystem> getSystem() const { return system_; }
    AdaptiveStepController& getStepController() { return *step_controller_; }
    NullGeodesicHandler& getNullHandler() { return *null_handler_; }
    BoundaryDetector& getBoundaryDetector() { return *boundary_detector_; }
    
private:
    std::shared_ptr<GeodesicSystem> system_;
    SolverConfig config_;
    
    std::unique_ptr<AdaptiveStepController> step_controller_;
    std::unique_ptr<NullGeodesicHandler> null_handler_;
    std::unique_ptr<BoundaryDetector> boundary_detector_;
    
    void initializeComponents() {
        // 初始化步长控制器
        step_controller_ = std::make_unique<AdaptiveStepController>(config_.tolerance);
        step_controller_->setStepLimits(config_.min_step, config_.max_step);
        
        // 初始化零测地线处理器
        null_handler_ = std::make_unique<NullGeodesicHandler>(config_.null_geodesic_params);
        
        // 初始化边界检测器
        boundary_detector_ = std::make_unique<BoundaryDetector>(config_.boundary_settings);
    }
};

} // namespace geodesic
} // namespace blackhole

#endif // GEODESIC_SOLVER_H
