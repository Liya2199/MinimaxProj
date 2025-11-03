#ifndef NULL_GEODESIC_HANDLER_H
#define NULL_GEODESIC_HANDLER_H

#include "geodesic_system.h"
#include <vector>
#include <cmath>
#include <algorithm>
#include <stdexcept>
#include <iostream>

namespace blackhole {
namespace geodesic {

/**
 * @brief 零测地线（光线）特化处理器
 * 
 * 专门处理光线轨迹的数值挑战：
 * - 零测地线的归一化约束 g_{μν}u^μu^ν = 0
 * - 事件视界穿越检测
 * - 坐标奇点规避
 * - 光线追踪的边界条件
 */
class NullGeodesicHandler {
public:
    enum class NullGeodesicType {
        INCOMING,    // 向内光线（指向黑洞）
        OUTGOING,    // 向外光线（远离黑洞）
        CAPTURED,    // 被捕获光线（穿过视界）
        ESCAPED      // 逃逸光线（远离黑洞）
    };
    
    enum class BoundaryCondition {
        ABSORBING,      // 吸收边界
        REFLECTING,     // 反射边界
        PERIODIC,       // 周期边界
        OPEN            // 开放边界
    };
    
    struct NullGeodesicParams {
        double impact_parameter;      // 碰撞参数
        double max_distance;          // 最大追踪距离
        double horizon_radius;        // 事件视界半径
        double escape_radius;         // 逃逸半径
        BoundaryCondition boundary;   // 边界条件
        bool use_kerr_schild = false; // 是否使用Kerr-Schild坐标
    };
    
    NullGeodesicHandler() = default;
    
    explicit NullGeodesicHandler(const NullGeodesicParams& params)
        : params_(params) {}
    
    /**
     * @brief 验证零测地线约束
     * @param system 测地线系统
     * @param coords 坐标
     * @param tangent 切向量
     * @return 约束违反程度（应该为0）
     */
    double validateNullConstraint(const GeodesicSystem& system,
                                 const std::vector<double>& coords,
                                 const std::vector<double>& tangent) const {
        std::vector<std::vector<double>> g;
        system.computeMetric(coords, g);
        
        double norm = 0.0;
        size_t dim = coords.size();
        for (size_t mu = 0; mu < dim; ++mu) {
            for (size_t nu = 0; nu < dim; ++nu) {
                norm += g[mu][nu] * tangent[mu] * tangent[nu];
            }
        }
        return std::abs(norm);
    }
    
    /**
     * @brief 归一化零测地线切向量
     * @param system 测地线系统
     * @param coords 坐标
     * @param tangent 输入切向量
     * @param normalized_tangent 输出的归一化切向量
     * @return 是否成功
     */
    bool normalizeNullTangent(const GeodesicSystem& system,
                             const std::vector<double>& coords,
                             const std::vector<double>& tangent,
                             std::vector<double>& normalized_tangent) const {
        
        // 验证零约束
        double constraint_violation = validateNullConstraint(system, coords, tangent);
        
        if (constraint_violation > 1e-6) {
            std::cerr << "警告：零测地线约束违反程度：" << constraint_violation << std::endl;
        }
        
        // 对于光线，通常不需要显式归一化，因为g_{μν}u^μu^ν = 0已确定比例
        normalized_tangent = tangent;
        
        // 确保切向量指向正确的方向
        size_t dim = coords.size();
        if (dim >= 2) {
            double r = coords[1];
            if (r > 0) {
                // 检查径向分量
                double radial_component = tangent[1];
                if (radial_component > 0) {
                    // 向外光线
                    return true;
                } else if (radial_component < 0) {
                    // 向内光线
                    return true;
                }
            }
        }
        
        return true;
    }
    
    /**
     * @brief 检测光线类型和状态
     * @param coords 当前坐标
     * @param tangent 当前切向量
     * @param prev_coords 之前坐标（用于速度方向判断）
     * @return 光线类型
     */
    NullGeodesicType classifyNullGeodesic(const std::vector<double>& coords,
                                         const std::vector<double>& tangent,
                                         const std::vector<double>& prev_coords = {}) const {
        
        if (coords.size() < 2) {
            return NullGeodesicType::ESCAPED;
        }
        
        double r = coords[1];
        
        // 检查是否在事件视界内
        if (r <= params_.horizon_radius) {
            return NullGeodesicType::CAPTURED;
        }
        
        // 检查是否逃逸到无穷远
        if (r >= params_.escape_radius) {
            return NullGeodesicType::ESCAPED;
        }
        
        // 分析运动方向
        if (!prev_coords.empty() && prev_coords.size() >= 2) {
            double r_prev = prev_coords[1];
            double dr = r - r_prev;
            
            // 检查径向运动方向
            if (std::abs(tangent[1]) > 1e-10) {
                if (dr > 0 && tangent[1] > 0) {
                    return NullGeodesicType::OUTGOING;
                } else if (dr < 0 && tangent[1] < 0) {
                    return NullGeodesicType::INCOMING;
                }
            }
        }
        
        // 默认分类基于碰撞参数
        if (params_.impact_parameter < std::sqrt(27.0) * params_.horizon_radius) {
            return NullGeodesicType::CAPTURED;
        } else {
            return NullGeodesicType::ESCAPED;
        }
    }
    
    /**
     * @brief 处理零测地线的数值积分修改
     * @param system 测地线系统
     * @param x 当前参数
     * @param y 状态向量
     * @param h 步长
     * @param dydx 输出导数
     * @return 是否成功
     */
    bool modifyNullGeodesicStep(const GeodesicSystem& system,
                               double x, 
                               std::vector<double>& y,
                               double h,
                               std::vector<double>& dydx) const {
        
        size_t dim = system.metricDimension();
        if (y.size() != 2 * dim) {
            return false;
        }
        
        // 提取坐标和切向量
        std::vector<double> coords(dim), tangent(dim);
        for (size_t i = 0; i < dim; ++i) {
            coords[i] = y[i];
            tangent[i] = y[dim + i];
        }
        
        // 检查事件视界穿越
        if (system.isInEventHorizon(coords)) {
            // 在事件视界内，转换为Kerr-Schild坐标以避免奇点
            std::vector<double> new_coords;
            system.coordinateTransform(coords, new_coords);
            
            if (new_coords != coords) {
                // 坐标变换成功，更新状态
                for (size_t i = 0; i < dim; ++i) {
                    y[i] = new_coords[i];
                }
            }
        }
        
        // 验证并修正零测地线约束
        double constraint = validateNullConstraint(system, coords, tangent);
        if (constraint > 1e-8) {
            // 约束违反，需要修正
            std::vector<double> normalized_tangent;
            if (!normalizeNullTangent(system, coords, tangent, normalized_tangent)) {
                return false;
            }
            
            // 更新切向量（保持约束）
            for (size_t i = 0; i < dim; ++i) {
                y[dim + i] = normalized_tangent[i];
            }
        }
        
        // 检查物理奇点
        if (system.isSingularity(coords)) {
            throw std::runtime_error("光线到达物理奇点");
        }
        
        // 计算正常的导数
        system.derivs(x, y, dydx);
        
        return true;
    }
    
    /**
     * @brief 边界条件处理
     * @param coords 当前坐标
     * @param tangent 当前切向量
     * @return 是否应该终止积分
     */
    bool checkBoundaryConditions(const std::vector<double>& coords,
                                const std::vector<double>& tangent) const {
        
        if (coords.size() < 2) return false;
        
        double r = coords[1];
        
        // 检查边界
        switch (params_.boundary) {
            case BoundaryCondition::ABSORBING:
                if (r >= params_.max_distance || r <= params_.horizon_radius * 0.8) {
                    return true;
                }
                break;
                
            case BoundaryCondition::REFLECTING:
                if (r >= params_.max_distance) {
                    // 反射处理：反转径向分量
                    // TODO: 实现反射逻辑
                    return true;
                }
                break;
                
            case BoundaryCondition::OPEN:
                if (r >= params_.escape_radius) {
                    return true;
                }
                break;
                
            case BoundaryCondition::PERIODIC:
                // 周期边界：在远场区域循环
                if (r >= params_.max_distance * 0.8) {
                    return true;
                }
                break;
        }
        
        return false;
    }
    
    /**
     * @brief 计算光线的有效势
     * @param r 径向坐标
     * @param impact_param 碰撞参数
     * @return 有效势
     */
    double computeEffectivePotential(double r, double impact_param) const {
        double horizon = params_.horizon_radius;
        
        if (r <= horizon) {
            return std::numeric_limits<double>::infinity();
        }
        
        // Schwarzschild光线的有效势
        double b = impact_param;
        double potential = 1.0 - (2.0 * horizon) / r;
        potential *= potential * (1.0 - b * b / (r * r));
        
        return potential;
    }
    
    /**
     * @brief 检测是否在稳定区域内
     * @param coords 当前坐标
     * @param tangent 当前切向量
     * @return 是否稳定
     */
    bool isInStableRegion(const std::vector<double>& coords,
                         const std::vector<double>& tangent) const {
        
        if (coords.size() < 2) return false;
        
        double r = coords[1];
        double h = params_.horizon_radius;
        
        // 稳定区域：r > 3h (光子球附近不稳定)
        if (r <= 1.5 * h) {
            return false; // 不稳定区域
        }
        
        // 检查径向速度
        if (std::abs(tangent[1]) < 1e-10) {
            return false; // 径向速度太小，可能在不稳定轨道
        }
        
        return true;
    }
    
    /**
     * @brief 计算优化的步长因子
     * @param coords 当前坐标
     * @param tangent 当前切向量
     * @param base_step 基础步长
     * @return 优化后的步长因子
     */
    double computeOptimizedStepSize(const std::vector<double>& coords,
                                   const std::vector<double>& tangent,
                                   double base_step) const {
        
        double factor = 1.0;
        
        if (coords.size() >= 2) {
            double r = coords[1];
            double h = params_.horizon_radius;
            
            // 靠近视界时减小步长
            if (r < 3.0 * h) {
                factor *= (r - h) / (2.0 * h);
                factor = std::max(factor, 0.1);
            }
            
            // 在不稳定区域减小步长
            if (r < 2.5 * h && r > 1.5 * h) {
                factor *= 0.5;
            }
        }
        
        // 检查约束违反程度
        // TODO: 基于约束违反程度调整步长
        
        return base_step * factor;
    }
    
    /**
     * @brief 获取处理参数
     */
    const NullGeodesicParams& getParams() const { return params_; }
    
    /**
     * @brief 设置处理参数
     */
    void setParams(const NullGeodesicParams& params) { params_ = params; }
    
private:
    NullGeodesicParams params_;
};

} // namespace geodesic
} // namespace blackhole

#endif // NULL_GEODESIC_HANDLER_H
