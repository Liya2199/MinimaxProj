#ifndef GEODESIC_SYSTEM_H
#define GEODESIC_SYSTEM_H

#include <vector>
#include <cmath>
#include <memory>
#include <functional>
#include <array>
#include <stdexcept>

namespace blackhole {
namespace geodesic {

/**
 * @brief 测地线系统基类
 * 
 * 定义了测地线求解器的通用接口，包括：
 * - 状态向量的管理（坐标和切向量）
 * - 右端函数 derivs(x, y, dydx) 的计算
 * - 守恒量计算
 * - 物理奇点和边界检测
 */
class GeodesicSystem {
public:
    using State = std::vector<double>;
    using Derivative = std::vector<double>;
    
    enum class GeodesicType {
        TIMELIKE,   // 类时测地线 (massive particle)
        SPACELIKE,  // 类空测地线
        NULL_       // 零测地线 (light ray)
    };
    
    GeodesicSystem() = default;
    virtual ~GeodesicSystem() = default;
    
    /**
     * @brief 计算测地线方程的右端项
     * @param x 仿射参数或坐标时
     * @param y 状态向量 [x^μ, u^μ] (坐标 + 切向量)
     * @param dydx 输出：导数向量
     */
    virtual void derivs(double x, const State& y, Derivative& dydx) const = 0;
    
    /**
     * @brief 获取状态维度
     * @return 维度数（度规维度*2，因为包含坐标和切向量）
     */
    virtual size_t dimension() const = 0;
    
    /**
     * @brief 获取度规维度
     * @return 时空维度
     */
    virtual size_t metricDimension() const = 0;
    
    /**
     * @brief 验证状态向量
     * @param y 状态向量
     * @return 是否有效
     */
    virtual bool validateState(const State& y) const {
        if (y.size() != dimension()) return false;
        
        // 检查数值有效性
        for (double val : y) {
            if (!std::isfinite(val)) return false;
        }
        return true;
    }
    
    /**
     * @brief 提取坐标分量
     * @param y 状态向量
     * @return 坐标向量 [x^μ]
     */
    virtual std::vector<double> extractCoordinates(const State& y) const {
        size_t dim = metricDimension();
        if (y.size() < dim) throw std::invalid_argument("状态向量维度不足");
        
        std::vector<double> coords(dim);
        for (size_t i = 0; i < dim; ++i) {
            coords[i] = y[i];
        }
        return coords;
    }
    
    /**
     * @brief 提取切向量分量
     * @param y 状态向量
     * @return 切向量 [u^μ]
     */
    virtual std::vector<double> extractTangent(const State& y) const {
        size_t dim = metricDimension();
        if (y.size() < 2 * dim) throw std::invalid_argument("状态向量维度不足");
        
        std::vector<double> tangent(dim);
        for (size_t i = 0; i < dim; ++i) {
            tangent[i] = y[dim + i];
        }
        return tangent;
    }
    
    /**
     * @brief 构建完整状态向量
     * @param coords 坐标
     * @param tangent 切向量
     * @return 完整状态向量
     */
    virtual State buildState(const std::vector<double>& coords,
                            const std::vector<double>& tangent) const {
        if (coords.size() != tangent.size() || 
            coords.size() != metricDimension()) {
            throw std::invalid_argument("坐标和切向量维度不匹配");
        }
        
        State y(2 * metricDimension());
        for (size_t i = 0; i < metricDimension(); ++i) {
            y[i] = coords[i];
            y[metricDimension() + i] = tangent[i];
        }
        return y;
    }
    
    /**
     * @brief 计算度规张量
     * @param coords 坐标点
     * @param g 输出：度规张量 g_{μν}
     */
    virtual void computeMetric(const std::vector<double>& coords,
                              std::vector<std::vector<double>>& g) const = 0;
    
    /**
     * @brief 计算逆度规张量
     * @param coords 坐标点
     * @param g_inv 输出：逆度规张量 g^{μν}
     */
    virtual void computeInverseMetric(const std::vector<double>& coords,
                                    std::vector<std::vector<double>>& g_inv) const = 0;
    
    /**
     * @brief 计算Christoffel符号
     * @param coords 坐标点
     * @param gamma 输出：Christoffel符号 Γ^μ_{αβ}
     */
    virtual void computeChristoffel(const std::vector<double>& coords,
                                   std::vector<std::vector<std::vector<double>>>& gamma) const = 0;
    
    /**
     * @brief 计算守恒量（能量、角动量等）
     * @param y 状态向量
     * @return 守恒量映射
     */
    virtual std::vector<double> computeConservedQuantities(const State& y) const {
        // 默认实现：返回空守恒量
        return {};
    }
    
    /**
     * @brief 检测物理奇点
     * @param coords 坐标
     * @return 是否为奇点
     */
    virtual bool isSingularity(const std::vector<double>& coords) const = 0;
    
    /**
     * @brief 检测事件视界
     * @param coords 坐标
     * @return 是否在事件视界内
     */
    virtual bool isInEventHorizon(const std::vector<double>& coords) const = 0;
    
    /**
     * @brief 获取测地线类型
     * @return 测地线类型
     */
    virtual GeodesicType getGeodesicType() const = 0;
    
    /**
     * @brief 计算光线的本征时间参数化修正
     * @param coords 当前坐标
     * @param tangent 当前切向量
     * @param new_tangent 输出的修正切向量（归一化）
     * @return 是否成功
     */
    virtual bool normalizeNullGeodesic(const std::vector<double>& coords,
                                      const std::vector<double>& tangent,
                                      std::vector<double>& new_tangent) const {
        // 默认实现：光线不需要修正
        new_tangent = tangent;
        return true;
    }
    
    /**
     * @brief 计算坐标变换（用于奇点规避）
     * @param old_coords 旧坐标
     * @param new_coords 新坐标
     * @return 变换雅可比矩阵
     */
    virtual std::vector<std::vector<double>> coordinateTransform(
        const std::vector<double>& old_coords,
        std::vector<double>& new_coords) const {
        // 默认实现：恒等变换
        new_coords = old_coords;
        size_t dim = old_coords.size();
        std::vector<std::vector<double>> jacobian(dim, std::vector<double>(dim, 0.0));
        for (size_t i = 0; i < dim; ++i) {
            jacobian[i][i] = 1.0;
        }
        return jacobian;
    }
};

/**
 * @brief Schwarzschild度规的测地线系统实现
 */
class SchwarzschildGeodesicSystem : public GeodesicSystem {
public:
    enum class CoordinateType {
        SCHWARZSCHILD,  // 标准Schwarzschild坐标
        KERR_SCHILD,    // Kerr-Schild坐标（视界友好）
        ISOTROPIC       // 各向同性坐标
    };
    
private:
    double mass_;              // 黑洞质量
    CoordinateType coord_type_; // 坐标类型
    
public:
    explicit SchwarzschildGeodesicSystem(double mass, 
                                       CoordinateType coord = CoordinateType::SCHWARZSCHILD)
        : mass_(mass), coord_type_(coord) {
        if (mass_ <= 0) throw std::invalid_argument("质量必须为正");
    }
    
    size_t dimension() const override {
        return 8; // 4D时空：4坐标 + 4切向量
    }
    
    size_t metricDimension() const override {
        return 4; // 4D时空
    }
    
    void derivs(double x, const State& y, Derivative& dydx) const override {
        size_t dim = metricDimension();
        if (y.size() != 2 * dim) {
            throw std::invalid_argument("状态向量维度错误");
        }
        
        dydx.resize(2 * dim);
        
        // 前4个分量：dx^μ/dλ = u^μ
        for (size_t i = 0; i < dim; ++i) {
            dydx[i] = y[dim + i];
        }
        
        // 计算Christoffel符号
        std::vector<double> coords(dim);
        for (size_t i = 0; i < dim; ++i) {
            coords[i] = y[i];
        }
        
        std::vector<std::vector<std::vector<double>>> gamma(dim, 
            std::vector<std::vector<double>>(dim, std::vector<double>(dim)));
        computeChristoffel(coords, gamma);
        
        // 后4个分量：du^μ/dλ = -Γ^μ_{αβ} u^α u^β
        for (size_t mu = 0; mu < dim; ++mu) {
            double accel = 0.0;
            for (size_t alpha = 0; alpha < dim; ++alpha) {
                for (size_t beta = 0; beta < dim; ++beta) {
                    accel -= gamma[mu][alpha][beta] * y[dim + alpha] * y[dim + beta];
                }
            }
            dydx[dim + mu] = accel;
        }
    }
    
    void computeMetric(const std::vector<double>& coords,
                      std::vector<std::vector<double>>& g) const override {
        size_t dim = metricDimension();
        g.assign(dim, std::vector<double>(dim, 0.0));
        
        if (coord_type_ == CoordinateType::SCHWARZSCHILD) {
            double r = coords[1]; // 径向坐标 (假设t,r,θ,φ)
            if (r <= 2.0 * mass_) {
                // 视界内使用Kerr-Schild形式
                return computeMetricKerrSchild(coords, g);
            }
            
            double f = 1.0 - 2.0 * mass_ / r;
            
            // 4D Schwarzschild度规
            g[0][0] = -f;        // g_tt
            g[1][1] = 1.0 / f;   // g_rr
            g[2][2] = r * r;     // g_θθ
            g[3][3] = r * r * std::sin(coords[2]) * std::sin(coords[2]); // g_φφ
        }
        // TODO: 实现其他坐标类型
    }
    
    void computeInverseMetric(const std::vector<double>& coords,
                            std::vector<std::vector<double>>& g_inv) const override {
        size_t dim = metricDimension();
        g_inv.assign(dim, std::vector<double>(dim, 0.0));
        
        std::vector<std::vector<double>> g;
        computeMetric(coords, g);
        
        // 简单逆矩阵计算（4x4矩阵）
        // TODO: 实现通用的逆矩阵算法
        if (coord_type_ == CoordinateType::SCHWARZSCHILD) {
            double r = coords[1];
            if (r > 2.0 * mass_) {
                double f = 1.0 - 2.0 * mass_ / r;
                g_inv[0][0] = -1.0 / f;
                g_inv[1][1] = f;
                g_inv[2][2] = 1.0 / (r * r);
                g_inv[3][3] = 1.0 / (r * r * std::sin(coords[2]) * std::sin(coords[2]));
            }
        }
    }
    
    void computeChristoffel(const std::vector<double>& coords,
                           std::vector<std::vector<std::vector<double>>>& gamma) const override {
        size_t dim = metricDimension();
        gamma.assign(dim, std::vector<std::vector<double>>(dim, std::vector<double>(dim, 0.0)));
        
        if (coord_type_ == CoordinateType::SCHWARZSCHILD) {
            double r = coords[1];
            double theta = coords[2];
            double sin_theta = std::sin(theta);
            
            if (r > 2.0 * mass_) {
                // Schwarzschild坐标的Christoffel符号
                double f = 1.0 - 2.0 * mass_ / r;
                double fp = 2.0 * mass_ / (r * r); // f'
                
                // Γ^t_{tr} = Γ^t_{rt} = f'/(2f)
                gamma[0][0][1] = gamma[0][1][0] = fp / (2.0 * f);
                
                // Γ^r_{tt} = f f' / 2
                gamma[1][0][0] = gamma[1][0][0] = 0.5 * f * fp;
                // Γ^r_{rr} = -f'/(2f)
                gamma[1][1][1] = -fp / (2.0 * f);
                // Γ^r_{θθ} = -r f
                gamma[1][2][2] = gamma[1][2][2] = -r * f;
                // Γ^r_{φφ} = -r f sin²θ
                gamma[1][3][3] = gamma[1][3][3] = -r * f * sin_theta * sin_theta;
                
                // Γ^θ_{rθ} = Γ^θ_{θr} = 1/r
                gamma[2][1][2] = gamma[2][2][1] = 1.0 / r;
                // Γ^θ_{φφ} = -sinθ cosθ
                gamma[2][3][3] = -sin_theta * std::cos(theta);
                
                // Γ^φ_{rφ} = Γ^φ_{φr} = 1/r
                gamma[3][1][3] = gamma[3][3][1] = 1.0 / r;
                // Γ^φ_{θφ} = Γ^φ_{φθ} = cotθ
                gamma[3][2][3] = gamma[3][3][2] = std::cos(theta) / sin_theta;
            }
        }
    }
    
    bool isSingularity(const std::vector<double>& coords) const override {
        if (coords.size() < 2) return false;
        double r = coords[1];
        return r < 1e-6 * mass_; // r接近0认为是奇点
    }
    
    bool isInEventHorizon(const std::vector<double>& coords) const override {
        if (coords.size() < 2) return false;
        double r = coords[1];
        return r <= 2.0 * mass_;
    }
    
    GeodesicType getGeodesicType() const override {
        return GeodesicType::TIMELIKE; // 默认类时测地线
    }
    
    std::vector<double> computeConservedQuantities(const State& y) const override {
        // 计算Schwarzschild时空的守恒量
        std::vector<double> conserved(2); // 能量和角动量
        
        if (coord_type_ == CoordinateType::SCHWARZSCHILD) {
            std::vector<double> coords = extractCoordinates(y);
            std::vector<double> tangent = extractTangent(y);
            
            double r = coords[1];
            double f = 1.0 - 2.0 * mass_ / r;
            
            // 能量守恒 (时间分量)
            conserved[0] = -f * tangent[0];
            
            // 角动量守恒 (φ分量)
            conserved[1] = r * r * std::sin(coords[2]) * tangent[3];
        }
        
        return conserved;
    }
    
private:
    void computeMetricKerrSchild(const std::vector<double>& coords,
                                std::vector<std::vector<double>>& g) const {
        // Kerr-Schild坐标下的Schwarzschild度规实现
        // 这里简化处理
        size_t dim = metricDimension();
        g.assign(dim, std::vector<double>(dim, 0.0));
        
        // TODO: 实现完整的Kerr-Schild坐标度规
        // g_{μν} = η_{μν} + 2H l_μ l_ν, 其中 H = M/r, l_μ是光锥方向
    }
};

} // namespace geodesic
} // namespace blackhole

#endif // GEODESIC_SYSTEM_H
