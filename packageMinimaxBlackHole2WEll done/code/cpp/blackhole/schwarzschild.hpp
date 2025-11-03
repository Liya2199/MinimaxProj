#ifndef SCHWARZSCHILD_HPP
#define SCHWARZSCHILD_HPP

#include <iostream>
#include <vector>
#include <cmath>
#include <limits>
#include <stdexcept>
#include <algorithm>
#include <memory>

namespace schwarzschild {

// 物理常数（几何单位制下 c = G = 1）
constexpr double PI = 3.14159265358979323846;
constexpr double EPS = 1e-12;

// Schwarzschild度规张量类
class MetricTensor {
private:
    double mass_;      // 质量 M
    double radius_;    // 径向坐标 r
    double theta_;     // 极角 θ
    bool geometric_units_; // 是否使用几何单位制

public:
    // 构造函数
    MetricTensor(double mass, double radius, double theta, bool geometric_units = true);
    
    // 获取度规张量分量
    // 返回4x4矩阵，按(t, r, θ, φ)顺序
    std::vector<std::vector<double>> get_components() const;
    
    // 获取逆变度规张量分量
    std::vector<std::vector<double>> get_inverse() const;
    
    // 计算度规张量行列式
    double determinant() const;
    
    // 检查度规的有效性
    bool is_valid() const;
    
    // 获取Schwarzschild半径
    double schwarzschild_radius() const;
    
    // 获取度规分量
    double g_tt() const;
    double g_rr() const;
    double g_thth() const;
    double g_phph() const;
    
    // 检查是否在事件视界内
    bool inside_horizon() const;
    
    // 获取物理量
    double get_mass() const { return mass_; }
    double get_radius() const { return radius_; }
    double get_theta() const { return theta_; }
    double get_phi() const { return 0.0; } // 球对称，φ不影响度规
};

// Christoffel符号计算类
class ChristoffelSymbols {
private:
    const MetricTensor& metric_;
    std::vector<std::vector<std::vector<double>>> symbols_; // Γ^μ_{νρ}

public:
    explicit ChristoffelSymbols(const MetricTensor& metric);
    
    // 内部计算方法
    void compute_all_symbols();
    
    // 获取Christoffel符号 Γ^μ_{νρ}
    // 返回[upper_index][lower_index1][lower_index2]的3D数组
    const std::vector<std::vector<std::vector<double>>>& get_symbols() const;
    
    // 获取指定的Christoffel符号分量
    double get_symbol(int mu, int nu, int rho) const;
    
    // 计算所有非零Christoffel符号分量
    std::vector<std::tuple<int, int, int, double>> get_nonzero_components() const;
    
    // 数值稳定性检查
    bool has_numerical_issues() const;
    
    // 输出非零分量用于验证
    void print_nonzero_components() const;
};

// 矩阵运算工具类
class MatrixOperations {
public:
    // 计算4x4矩阵的行列式
    static double determinant_4x4(const std::vector<std::vector<double>>& matrix);
    
    // 计算4x4矩阵的逆矩阵
    static std::vector<std::vector<double>> inverse_4x4(const std::vector<std::vector<double>>& matrix);
    
    // 计算矩阵乘法（4x4）
    static std::vector<std::vector<double>> multiply_4x4(
        const std::vector<std::vector<double>>& A,
        const std::vector<std::vector<double>>& B);
    
    // 计算矩阵-向量乘法
    static std::vector<double> multiply_matrix_vector(
        const std::vector<std::vector<double>>& matrix,
        const std::vector<double>& vector);
    
    // 计算矩阵范数（用于数值检查）
    static double frobenius_norm(const std::vector<std::vector<double>>& matrix);
};

// Schwarzschild计算器主类
class SchwarzschildCalculator {
private:
    MetricTensor metric_;
    std::unique_ptr<ChristoffelSymbols> christoffel_;
    double precision_threshold_;

public:
    SchwarzschildCalculator(double mass, double radius, double theta, bool geometric_units = true);
    
    // 完整计算
    void compute_all();
    
    // 获取度规张量
    const MetricTensor& get_metric() const { return metric_; }
    
    // 获取Christoffel符号
    const ChristoffelSymbols& get_christoffel() const { return *christoffel_; }
    
    // 计算Riemann张量分量（简化实现）
    std::vector<double> compute_riemann_components() const;
    
    // 计算Kretschmann不变量
    double compute_kretschmann_scalar() const;
    
    // 数值精度检查
    void check_numerical_stability();
    
    // 性能测试
    void benchmark_computation(int iterations = 1000);
    
    // 设置精度阈值
    void set_precision_threshold(double threshold) { precision_threshold_ = threshold; }
    double get_precision_threshold() const { return precision_threshold_; }
    
    // 打印计算结果
    void print_results() const;
};

// 单元测试类
class UnitTests {
public:
    // 测试度规张量计算
    static bool test_metric_tensor();
    
    // 测试Christoffel符号计算
    static bool test_christoffel_symbols();
    
    // 测试逆矩阵计算
    static bool test_inverse_matrix();
    
    // 测试数值稳定性
    static bool test_numerical_stability();
    
    // 运行所有测试
    static bool run_all_tests();
    
    // 性能基准测试
    static void performance_benchmark();
};

// 工具函数
namespace utils {
    // 检查数值是否为有效值
    bool is_valid_number(double value);
    
    // 检查是否接近零
    bool is_near_zero(double value, double tolerance = EPS);
    
    // 计算相对误差
    double relative_error(double exact, double computed);
    
    // 输出矩阵
    void print_matrix(const std::vector<std::vector<double>>& matrix, 
                     const std::string& name = "Matrix");
    
    // 输出4x4张量的分量
    void print_tensor_components(const std::vector<std::vector<std::vector<double>>>& tensor,
                                const std::string& name = "Tensor");
}

// 计算结果结构体
struct ComputationResult {
    bool success;
    std::string error_message;
    double metric_det;
    double kretschmann_scalar;
    std::vector<double> non_zero_christoffel;
    bool numerical_issues;
    double computation_time;
    
    ComputationResult() : success(true), metric_det(0.0), kretschmann_scalar(0.0),
                         numerical_issues(false), computation_time(0.0) {}
};

// 高精度Schwarzschild计算器
class HighPrecisionSchwarzschild {
private:
    using QuadDouble = long double;  // 使用long double提高精度
    
    QuadDouble mass_;
    QuadDouble radius_;
    QuadDouble theta_;
    bool geometric_units_;
    QuadDouble precision_threshold_;

public:
    HighPrecisionSchwarzschild(double mass, double radius, double theta, 
                              bool geometric_units = true, double precision = 1e-15);
    
    // 高精度度规计算
    std::vector<std::vector<QuadDouble>> compute_metric_high_precision() const;
    
    // 高精度Christoffel符号
    std::vector<std::vector<std::vector<QuadDouble>>> compute_christoffel_high_precision() const;
    
    // 高精度Kretschmann标量
    QuadDouble compute_kretschmann_high_precision() const;
    
    // 数值误差分析
    void analyze_numerical_errors() const;
};

} // namespace schwarzschild

#endif // SCHWARZSCHILD_HPP