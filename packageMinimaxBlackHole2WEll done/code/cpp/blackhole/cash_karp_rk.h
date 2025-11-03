#ifndef CASH_KARP_RK_H
#define CASH_KARP_RK_H

#include <vector>
#include <cmath>
#include <algorithm>
#include <stdexcept>

namespace blackhole {
namespace geodesic {

/**
 * @brief Cash-Karp 4(5) Runge-Kutta算法的实现
 * 
 * 基于数值方法研究文档，Cash-Karp方法是嵌入型Runge-Kutta方法，
 * 通过同时计算4阶和5阶解来估计误差并控制自适应步长。
 */
class CashKarpRK {
public:
    // Cash-Karp系数常量 - 基于研究文档附录A
    static constexpr double a2 = 0.2;
    static constexpr double a3 = 0.3;
    static constexpr double a4 = 0.6;
    static constexpr double a5 = 1.0;
    static constexpr double a6 = 0.875;
    
    // b系数矩阵
    static constexpr double b21 = 0.2;
    static constexpr double b31 = 3.0/40.0, b32 = 9.0/40.0;
    static constexpr double b41 = 0.3, b42 = -0.9, b43 = 1.2;
    static constexpr double b51 = -11.0/54.0, b52 = 2.5, b53 = -70.0/27.0, b54 = 35.0/27.0;
    static constexpr double b61 = 1631.0/55296.0, b62 = 175.0/512.0;
    static constexpr double b63 = 575.0/13824.0, b64 = 44275.0/110592.0, b65 = 253.0/4096.0;
    
    // c系数 (5阶解)
    static constexpr double c1 = 37.0/378.0;
    static constexpr double c3 = 250.0/621.0;
    static constexpr double c4 = 125.0/594.0;
    static constexpr double c6 = 512.0/1771.0;
    
    // c*系数 (4阶解)
    static constexpr double cstar2 = 0.0;
    static constexpr double cstar5 = -277.0/14336.0;
    static constexpr double cstar6 = 0.25;
    
    // 误差估计系数 (dc = c - c*)
    static constexpr double dc1 = c1 - 2825.0/27648.0;
    static constexpr double dc3 = c3 - 18575.0/48384.0;
    static constexpr double dc4 = c4 - 13525.0/55296.0;
    static constexpr double dc5 = cstar5;
    static constexpr double dc6 = cstar6 - 0.25;
    
    CashKarpRK() = default;
    ~CashKarpRK() = default;
    
    /**
     * @brief 单步积分执行
     * @param derivs 右端函数指针，计算dy/dx = f(x, y)
     * @param x 当前自变量
     * @param y 当前状态向量
     * @param h 当前步长
     * @param yout 输出的5阶解
     * @param yerr 输出的误差估计
     * @param dydx_in 可选的导数输入（如果为nullptr则计算）
     */
    template<typename Func>
    void step(Func&& derivs, double x, const std::vector<double>& y, double h,
              std::vector<double>& yout, std::vector<double>& yerr,
              std::vector<double>* dydx_in = nullptr) {
        
        size_t n = y.size();
        if (yout.size() != n) yout.resize(n);
        if (yerr.size() != n) yerr.resize(n);
        
        // 存储中间阶段结果
        std::vector<double> dydx(n), ak2(n), ak3(n), ak4(n), ak5(n), ak6(n);
        std::vector<double> ytemp(n);
        
        // 计算初始导数（如果未提供）
        if (dydx_in && dydx_in->size() == n) {
            dydx = *dydx_in;
        } else {
            derivs(x, y, dydx);
        }
        
        // k1 = f(x, y)
        std::vector<double> k1 = dydx;
        
        // k2 = f(x + a2*h, y + h*b21*k1)
        for (size_t i = 0; i < n; ++i) {
            ytemp[i] = y[i] + h * b21 * k1[i];
        }
        derivs(x + a2 * h, ytemp, ak2);
        
        // k3 = f(x + a3*h, y + h*(b31*k1 + b32*k2))
        for (size_t i = 0; i < n; ++i) {
            ytemp[i] = y[i] + h * (b31 * k1[i] + b32 * ak2[i]);
        }
        derivs(x + a3 * h, ytemp, ak3);
        
        // k4 = f(x + a4*h, y + h*(b41*k1 + b42*k2 + b43*k3))
        for (size_t i = 0; i < n; ++i) {
            ytemp[i] = y[i] + h * (b41 * k1[i] + b42 * ak2[i] + b43 * ak3[i]);
        }
        derivs(x + a4 * h, ytemp, ak4);
        
        // k5 = f(x + a5*h, y + h*(b51*k1 + b52*k2 + b53*k3 + b54*k4))
        for (size_t i = 0; i < n; ++i) {
            ytemp[i] = y[i] + h * (b51 * k1[i] + b52 * ak2[i] + b53 * ak3[i] + b54 * ak4[i]);
        }
        derivs(x + a5 * h, ytemp, ak5);
        
        // k6 = f(x + a6*h, y + h*(b61*k1 + b62*k2 + b63*k3 + b64*k4 + b65*k5))
        for (size_t i = 0; i < n; ++i) {
            ytemp[i] = y[i] + h * (b61 * k1[i] + b62 * ak2[i] + b63 * ak3[i] + b64 * ak4[i] + b65 * ak5[i]);
        }
        derivs(x + a6 * h, ytemp, ak6);
        
        // 计算5阶解 (yout)
        for (size_t i = 0; i < n; ++i) {
            yout[i] = y[i] + h * (c1 * k1[i] + c3 * ak3[i] + c4 * ak4[i] + c6 * ak6[i]);
        }
        
        // 计算误差估计 (yerr) - 5阶解与4阶解的差
        for (size_t i = 0; i < n; ++i) {
            yerr[i] = h * (dc1 * k1[i] + dc3 * ak3[i] + dc4 * ak4[i] + dc5 * ak5[i] + dc6 * ak6[i]);
        }
    }
};

} // namespace geodesic
} // namespace blackhole

#endif // CASH_KARP_RK_H
