#ifndef BOUNDARY_DETECTOR_H
#define BOUNDARY_DETECTOR_H

#include "geodesic_system.h"
#include <vector>
#include <cmath>
#include <algorithm>
#include <memory>
#include <functional>
#include <stdexcept>

namespace blackhole {
namespace geodesic {

/**
 * @brief 边界条件检测器
 * 
 * 专门处理测地线积分过程中的边界检测：
 * - 事件视界穿越检测
 * - 坐标奇点检测
 * - 物理奇点检测
 * - 辐射边界条件
 * - 收敛性检查
 */
class BoundaryDetector {
public:
    enum class BoundaryType {
        EVENT_HORIZON,      // 事件视界
        COORDINATE_SINGULARITY, // 坐标奇点
        PHYSICAL_SINGULARITY,   // 物理奇点
        ESCAPE_BOUNDARY,    // 逃逸边界
        ABSORBING_BOUNDARY, // 吸收边界
        MAX_STEPS_REACHED,  // 最大步数限制
        NUMERICAL_FAILURE,  // 数值失效
        CONVERGED           // 收敛
    };
    
    struct BoundaryEvent {
        BoundaryType type;
        double parameter;        // 发生时的参数值
        std::vector<double> position; // 发生时的位置
        std::vector<double> velocity; // 发生时的速度
        std::string description; // 事件描述
        
        bool operator<(const BoundaryEvent& other) const {
            return parameter < other.parameter;
        }
    };
    
    struct DetectionSettings {
        double horizon_radius;       // 事件视界半径
        double singularity_threshold; // 奇点阈值
        double escape_radius;        // 逃逸半径
        double max_distance;         // 最大追踪距离
        size_t max_steps;            // 最大步数
        
        // 数值稳定性检查
        double max_step_size;        // 最大允许步长
        double min_step_size;        // 最小允许步长
        double max_value_change;     // 最大允许值变化
        double convergence_tolerance; // 收敛容差
        
        // 事件检测开关
        bool detect_horizon = true;
        bool detect_singularity = true;
        bool detect_escape = true;
        bool detect_absorption = false;
        bool detect_convergence = true;
        
        DetectionSettings() {
            // 默认参数
            horizon_radius = 2.0;
            singularity_threshold = 1e-6;
            escape_radius = 100.0;
            max_distance = 1000.0;
            max_steps = 100000;
            max_step_size = 1.0;
            min_step_size = 1e-12;
            max_value_change = 1e6;
            convergence_tolerance = 1e-10;
        }
    };
    
    BoundaryDetector() = default;
    
    explicit BoundaryDetector(const DetectionSettings& settings)
        : settings_(settings) {}
    
    /**
     * @brief 检测边界事件
     * @param system 测地线系统
     * @param x 当前参数
     * @param y 当前状态
     * @param y_old 之前状态
     * @param step_count 当前步数
     * @return 检测到的边界事件（如果有）
     */
    std::optional<BoundaryEvent> detectBoundary(const GeodesicSystem& system,
                                               double x,
                                               const std::vector<double>& y,
                                               const std::vector<double>& y_old,
                                               size_t step_count) const {
        
        if (y.size() < system.metricDimension()) {
            return createFailureEvent(x, y, "状态向量维度不足");
        }
        
        std::vector<double> coords = system.extractCoordinates(y);
        std::vector<double> tangent = system.extractTangent(y);
        
        // 检测事件视界
        if (settings_.detect_horizon && system.isInEventHorizon(coords)) {
            return createEvent(BoundaryType::EVENT_HORIZON, x, coords, tangent,
                             "穿越事件视界");
        }
        
        // 检测物理奇点
        if (settings_.detect_singularity && system.isSingularity(coords)) {
            return createEvent(BoundaryType::PHYSICAL_SINGULARITY, x, coords, tangent,
                             "到达物理奇点");
        }
        
        // 检测坐标奇点
        if (detectCoordinateSingularity(coords)) {
            return createEvent(BoundaryType::COORDINATE_SINGULARITY, x, coords, tangent,
                             "坐标奇点");
        }
        
        // 检测逃逸边界
        if (settings_.detect_escape && coords.size() >= 2) {
            double r = coords[1];
            if (r >= settings_.escape_radius) {
                return createEvent(BoundaryType::ESCAPE_BOUNDARY, x, coords, tangent,
                                 "逃逸到无穷远");
            }
        }
        
        // 检测吸收边界
        if (settings_.detect_absorption) {
            if (checkAbsorbingBoundary(coords)) {
                return createEvent(BoundaryType::ABSORBING_BOUNDARY, x, coords, tangent,
                                 "被吸收边界吸收");
            }
        }
        
        // 检测最大步数限制
        if (step_count >= settings_.max_steps) {
            return createEvent(BoundaryType::MAX_STEPS_REACHED, x, coords, tangent,
                             "达到最大步数限制");
        }
        
        // 检测数值失效
        if (checkNumericalFailure(y, y_old)) {
            return createEvent(BoundaryType::NUMERICAL_FAILURE, x, coords, tangent,
                             "数值失效（溢出或非有限值）");
        }
        
        // 检测收敛
        if (settings_.detect_convergence && checkConvergence(y, y_old)) {
            return createEvent(BoundaryType::CONVERGED, x, coords, tangent,
                             "达到收敛条件");
        }
        
        return std::nullopt;
    }
    
    /**
     * @brief 预测下一个可能的事件
     * @param system 测地线系统
     * @param x 当前参数
     * @param y 当前状态
     * @param h 当前步长
     * @return 预测的事件类型和参数范围
     */
    std::vector<std::pair<BoundaryType, double>> predictNextEvents(
        const GeodesicSystem& system,
        double x,
        const std::vector<double>& y,
        double h) const {
        
        std::vector<std::pair<BoundaryType, double>> predictions;
        
        if (y.size() < system.metricDimension()) return predictions;
        
        std::vector<double> coords = system.extractCoordinates(y);
        std::vector<double> tangent = system.extractTangent(y);
        
        // 预测事件视界穿越
        if (settings_.detect_horizon && coords.size() >= 2) {
            double r = coords[1];
            double dr_dt = tangent[1];
            
            if (dr_dt < 0 && r > settings_.horizon_radius) {
                // 向内运动，可能穿越视界
                double time_to_horizon = (r - settings_.horizon_radius) / std::abs(dr_dt);
                predictions.push_back({BoundaryType::EVENT_HORIZON, x + time_to_horizon * h});
            }
        }
        
        // 预测逃逸
        if (settings_.detect_escape && coords.size() >= 2) {
            double r = coords[1];
            double dr_dt = tangent[1];
            
            if (dr_dt > 0 && r < settings_.escape_radius) {
                double time_to_escape = (settings_.escape_radius - r) / dr_dt;
                predictions.push_back({BoundaryType::ESCAPE_BOUNDARY, x + time_to_escape * h});
            }
        }
        
        return predictions;
    }
    
    /**
     * @brief 调整步长以避免奇点
     * @param coords 当前坐标
     * @param h 当前步长
     * @param suggested_h 建议的新步长
     * @return 是否需要调整
     */
    bool adjustStepToAvoidSingularity(const std::vector<double>& coords,
                                     double h,
                                     double& suggested_h) const {
        
        if (coords.size() < 2) return false;
        
        double r = coords[1];
        bool adjusted = false;
        
        // 靠近事件视界时减小步长
        if (r < 3.0 * settings_.horizon_radius) {
            double factor = (r - settings_.horizon_radius) / (2.0 * settings_.horizon_radius);
            factor = std::max(factor, 0.1);
            suggested_h = std::abs(h) * factor;
            adjusted = true;
        }
        
        // 检查步长限制
        if (std::abs(suggested_h) > settings_.max_step_size) {
            suggested_h = std::copysign(settings_.max_step_size, suggested_h);
            adjusted = true;
        }
        
        if (std::abs(suggested_h) < settings_.min_step_size) {
            suggested_h = std::copysign(settings_.min_step_size, suggested_h);
            adjusted = true;
        }
        
        return adjusted;
    }
    
    /**
     * @brief 检测是否在安全区域内
     * @param coords 坐标
     * @return 是否安全
     */
    bool isInSafeRegion(const std::vector<double>& coords) const {
        if (coords.empty()) return false;
        
        // 检查各分量是否在合理范围内
        for (double coord : coords) {
            if (!std::isfinite(coord) || std::abs(coord) > settings_.max_value_change) {
                return false;
            }
        }
        
        // 特殊检查径向坐标
        if (coords.size() >= 2) {
            double r = coords[1];
            if (r < settings_.singularity_threshold) return false;
            if (r > settings_.max_distance) return false;
        }
        
        return true;
    }
    
    /**
     * @brief 生成坐标变换建议
     * @param coords 当前坐标
     * @param new_coords 建议的新坐标
     * @param transform_info 变换信息
     * @return 是否需要变换
     */
    bool suggestCoordinateTransform(const std::vector<double>& coords,
                                   std::vector<double>& new_coords,
                                   std::string& transform_info) const {
        
        if (coords.size() < 2) return false;
        
        double r = coords[1];
        
        // 在事件视界附近建议变换到Kerr-Schild坐标
        if (r < 2.5 * settings_.horizon_radius && r > settings_.horizon_radius) {
            transform_info = "建议使用Kerr-Schild坐标避免视界奇点";
            return true;
        }
        
        // 奇点附近建议重参数化
        if (r < 2.0 * settings_.horizon_radius) {
            transform_info = "建议重参数化仿射参数避免奇点";
            new_coords = coords;
            return true;
        }
        
        return false;
    }
    
    /**
     * @brief 获取检测设置
     */
    const DetectionSettings& getSettings() const { return settings_; }
    
    /**
     * @brief 设置检测参数
     */
    void setSettings(const DetectionSettings& settings) { settings_ = settings; }
    
private:
    DetectionSettings settings_;
    
    BoundaryEvent createEvent(BoundaryType type, double parameter,
                             const std::vector<double>& position,
                             const std::vector<double>& velocity,
                             const std::string& description) const {
        BoundaryEvent event;
        event.type = type;
        event.parameter = parameter;
        event.position = position;
        event.velocity = velocity;
        event.description = description;
        return event;
    }
    
    BoundaryEvent createFailureEvent(double parameter,
                                    const std::vector<double>& position,
                                    const std::string& description) const {
        BoundaryEvent event;
        event.type = BoundaryType::NUMERICAL_FAILURE;
        event.parameter = parameter;
        event.position = position;
        event.description = description;
        return event;
    }
    
    bool detectCoordinateSingularity(const std::vector<double>& coords) const {
        // 检测坐标奇点的通用方法
        for (double coord : coords) {
            if (!std::isfinite(coord)) return true;
            if (std::abs(coord) > 1e100) return true; // 数值溢出
        }
        
        // 特殊检查：径向坐标
        if (coords.size() >= 2) {
            double r = coords[1];
            if (r <= 0) return true; // 径向坐标非正
        }
        
        return false;
    }
    
    bool checkAbsorbingBoundary(const std::vector<double>& coords) const {
        // 吸收边界的简化实现
        if (coords.size() >= 2) {
            double r = coords[1];
            return (r >= settings_.escape_radius * 0.9); // 接近逃逸半径时吸收
        }
        return false;
    }
    
    bool checkNumericalFailure(const std::vector<double>& y,
                              const std::vector<double>& y_old) const {
        if (y_old.empty()) return false;
        
        for (size_t i = 0; i < y.size(); ++i) {
            if (!std::isfinite(y[i])) return true;
            
            // 检查变化是否过大
            if (!y_old.empty() && i < y_old.size()) {
                double change = std::abs(y[i] - y_old[i]);
                if (change > settings_.max_value_change) {
                    return true;
                }
            }
        }
        
        return false;
    }
    
    bool checkConvergence(const std::vector<double>& y,
                         const std::vector<double>& y_old) const {
        if (y_old.size() != y.size()) return false;
        
        double max_change = 0.0;
        for (size_t i = 0; i < y.size(); ++i) {
            double change = std::abs(y[i] - y_old[i]);
            max_change = std::max(max_change, change);
        }
        
        return max_change < settings_.convergence_tolerance;
    }
};

} // namespace geodesic
} // namespace blackhole

#endif // BOUNDARY_DETECTOR_H
