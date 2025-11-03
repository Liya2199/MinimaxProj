#ifndef ADAPTIVE_STEP_CONTROLLER_H
#define ADAPTIVE_STEP_CONTROLLER_H

#include <vector>
#include <cmath>
#include <algorithm>
#include <stdexcept>
#include <iostream>

namespace blackhole {
namespace geodesic {

/**
 * @brief 自适应步长控制器
 * 
 * 基于Numerical Recipes的rkqs方法实现，包含：
 * - 安全因子控制
 * - 误差缩放策略
 * - 步长调整规则
 * - 收敛性检查
 */
class AdaptiveStepController {
public:
    // rkqs控制参数 - 基于研究文档表2
    static constexpr double SAFETY = 0.9;      // 安全因子
    static constexpr double PGROW = -0.2;      // 步长增大指数 (1/5)
    static constexpr double PSHRNK = -0.25;    // 步长减小指数 (1/4)
    static constexpr double ERRCON = 1.89e-4;  // 步长增大阈值相关常数
    
    // 默认参数
    double eps = 1e-8;          // 相对误差容差
    double hmin = 1e-12;        // 最小步长
    double hmax = 1.0;          // 最大步长
    
    // 统计信息
    size_t step_count = 0;
    size_t rejected_steps = 0;
    size_t event_triggers = 0;
    
    AdaptiveStepController() = default;
    
    explicit AdaptiveStepController(double relative_eps) 
        : eps(relative_eps) {}
    
    /**
     * @brief 缩放策略枚举
     */
    enum class ScaleStrategy {
        RELATIVE,      // 相对误差: yscal = |y|
        MIXED,         // 混合误差: yscal = |y| + |y'|*h + TINY
        INCREMENTAL    // 增量控制: yscal = h*|y'|
    };
    
    /**
     * @brief 计算误差缩放向量 yscal
     * @param y 当前状态向量
     * @param dydx 当前导数
     * @param h 当前步长
     * @param strategy 缩放策略
     * @return 缩放后的误差容差向量
     */
    std::vector<double> computeErrorScale(const std::vector<double>& y,
                                         const std::vector<double>& dydx,
                                         double h,
                                         ScaleStrategy strategy = ScaleStrategy::MIXED) const {
        size_t n = y.size();
        std::vector<double> yscal(n);
        static constexpr double TINY = 1e-30;
        
        for (size_t i = 0; i < n; ++i) {
            switch (strategy) {
                case ScaleStrategy::RELATIVE:
                    yscal[i] = std::abs(y[i]) + TINY;
                    break;
                case ScaleStrategy::MIXED:
                    yscal[i] = std::abs(y[i]) + std::abs(dydx[i]) * std::abs(h) + TINY;
                    break;
                case ScaleStrategy::INCREMENTAL:
                    yscal[i] = std::abs(h * dydx[i]) + TINY;
                    break;
            }
        }
        
        return yscal;
    }
    
    /**
     * @brief 计算最大相对误差
     * @param yerr 误差向量
     * @param yscal 缩放向量
     * @return 最大相对误差
     */
    double computeMaxError(const std::vector<double>& yerr,
                          const std::vector<double>& yscal) const {
        size_t n = yerr.size();
        double max_rel_error = 0.0;
        
        for (size_t i = 0; i < n; ++i) {
            double rel_error = std::abs(yerr[i]) / yscal[i];
            max_rel_error = std::max(max_rel_error, rel_error);
        }
        
        return max_rel_error;
    }
    
    /**
     * @brief 计算新步长
     * @param max_error 当前最大相对误差
     * @param h_current 当前步长
     * @param step_rejected 是否为被拒绝的步
     * @return 新的步长
     */
    double computeNewStepSize(double max_error, double h_current, bool step_rejected = false) const {
        if (max_error <= 0.0) {
            // 零误差处理，避免除零
            return h_current * 1.1;
        }
        
        double factor;
        if (step_rejected) {
            // 被拒绝的步使用更保守的减小
            factor = std::pow(SAFETY * eps / max_error, PSHRNK);
        } else {
            // 正常步长调整
            factor = std::pow(SAFETY * eps / max_error, PGROW);
        }
        
        double h_new = h_current * factor;
        
        // 步长限制检查
        h_new = std::max(h_new, hmin);
        h_new = std::min(h_new, hmax);
        
        // 防止步长下溢
        if (std::abs(h_new) < hmin) {
            throw std::runtime_error("步长下溢：无法继续积分");
        }
        
        return h_new;
    }
    
    /**
     * @brief 自适应步长控制执行
     * @param derivs 右端函数
     * @param x 当前自变量
     * @param y 当前状态
     * @param h 步长（输入输出）
     * @param eps 误差容差
     * @param yscal 误差缩放
     * @param hdid 实际使用的步长
     * @param hnext 推荐的下一个步长
     * @param max_error 输出最大相对误差
     * @param step_rejected 步是否被拒绝
     * @return 积分是否成功
     */
    template<typename Func>
    bool adaptiveStep(Func&& derivs,
                     double x, 
                     std::vector<double>& y,
                     double& h,
                     double eps_local,
                     const std::vector<double>& yscal,
                     double& hdid,
                     double& hnext,
                     double& max_error,
                     bool& step_rejected) {
        
        CashKarpRK rk;
        size_t n = y.size();
        
        std::vector<double> yout(n), yerr(n), dydx(n);
        
        // 计算当前导数
        derivs(x, y, dydx);
        
        // 尝试步进
        rk.step(derivs, x, y, h, yout, yerr, &dydx);
        
        // 计算误差
        max_error = computeMaxError(yerr, yscal);
        
        step_rejected = (max_error > eps_local);
        step_count++;
        
        if (step_rejected) {
            rejected_steps++;
            // 计算新的更小步长
            double h_temp = computeNewStepSize(max_error, h, true);
            h = std::min(h_temp, std::abs(h) * 0.1); // 更严格的回退
            return false;
        } else {
            // 步成功accepted
            hdid = h;
            y = yout; // 更新状态
            
            // 计算下一个推荐步长
            hnext = computeNewStepSize(max_error, h, false);
            
            // 防止下一个步长过大
            if (hnext > 4.0 * h) {
                hnext = 4.0 * h;
            }
            
            return true;
        }
    }
    
    /**
     * @brief 收敛性检查
     * @param y 当前状态
     * @param y_old 之前状态
     * @param tol 收敛容差
     * @return 是否收敛
     */
    bool checkConvergence(const std::vector<double>& y,
                         const std::vector<double>& y_old,
                         double tol = 1e-10) const {
        if (y.size() != y_old.size()) return false;
        
        double max_change = 0.0;
        for (size_t i = 0; i < y.size(); ++i) {
            double change = std::abs(y[i] - y_old[i]);
            max_change = std::max(max_change, change);
        }
        
        return max_change < tol;
    }
    
    /**
     * @brief 检查数值稳定性
     * @param y 当前状态
     * @return 是否数值稳定
     */
    bool checkNumericalStability(const std::vector<double>& y) const {
        for (double val : y) {
            if (!std::isfinite(val)) {
                return false;
            }
            if (std::abs(val) > 1e100) {
                return false; // 避免溢出
            }
        }
        return true;
    }
    
    /**
     * @brief 获取统计信息
     */
    struct Statistics {
        size_t total_steps;
        size_t rejected_steps;
        double rejection_rate;
        size_t event_triggers;
    };
    
    Statistics getStatistics() const {
        return {
            step_count,
            rejected_steps,
            step_count > 0 ? static_cast<double>(rejected_steps) / step_count : 0.0,
            event_triggers
        };
    }
    
    /**
     * @brief 重置统计信息
     */
    void resetStatistics() {
        step_count = 0;
        rejected_steps = 0;
        event_triggers = 0;
    }
    
    /**
     * @brief 调整参数
     */
    void setTolerance(double new_eps) { eps = new_eps; }
    void setStepLimits(double new_hmin, double new_hmax) { 
        hmin = new_hmin; 
        hmax = new_hmax; 
    }
};

} // namespace geodesic
} // namespace blackhole

#endif // ADAPTIVE_STEP_CONTROLLER_H
