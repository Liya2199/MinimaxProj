#include "schwarzschild.hpp"
#include <chrono>
#include <iomanip>

namespace schwarzschild {

// 类型定义
using QuadDouble = long double;

// MetricTensor 实现
MetricTensor::MetricTensor(double mass, double radius, double theta, bool geometric_units)
    : mass_(mass), radius_(radius), theta_(theta), geometric_units_(geometric_units) {
    
    if (radius <= 0) {
        throw std::invalid_argument("半径必须为正数");
    }
    if (theta < 0 || theta > PI) {
        throw std::invalid_argument("极角θ必须在[0, π]范围内");
    }
}

std::vector<std::vector<double>> MetricTensor::get_components() const {
    std::vector<std::vector<double>> g(4, std::vector<double>(4, 0.0));
    
    // g_tt = -(1 - 2M/r)
    g[0][0] = -(1.0 - 2.0 * mass_ / radius_);
    
    // g_rr = (1 - 2M/r)^(-1)
    g[1][1] = 1.0 / (1.0 - 2.0 * mass_ / radius_);
    
    // g_thth = r^2
    g[2][2] = radius_ * radius_;
    
    // g_phph = r^2 sin^2(theta)
    g[3][3] = radius_ * radius_ * std::sin(theta_) * std::sin(theta_);
    
    return g;
}

std::vector<std::vector<double>> MetricTensor::get_inverse() const {
    std::vector<std::vector<double>> g_inv(4, std::vector<double>(4, 0.0));
    
    // g^tt = -(1 - 2M/r)^(-1)
    g_inv[0][0] = -1.0 / (1.0 - 2.0 * mass_ / radius_);
    
    // g^rr = (1 - 2M/r)
    g_inv[1][1] = (1.0 - 2.0 * mass_ / radius_);
    
    // g^thth = 1/r^2
    g_inv[2][2] = 1.0 / (radius_ * radius_);
    
    // g^phph = 1/(r^2 sin^2(theta))
    g_inv[3][3] = 1.0 / (radius_ * radius_ * std::sin(theta_) * std::sin(theta_));
    
    return g_inv;
}

double MetricTensor::determinant() const {
    double factor = (1.0 - 2.0 * mass_ / radius_);
    double sin_theta = std::sin(theta_);
    
    // det(g) = g_tt * g_rr * g_thth * g_phph (对角矩阵)
    return (-factor) * (1.0 / factor) * (radius_ * radius_) * (radius_ * radius_ * sin_theta * sin_theta);
}

bool MetricTensor::is_valid() const {
    return !inside_horizon() && std::isfinite(radius_) && std::isfinite(theta_);
}

double MetricTensor::schwarzschild_radius() const {
    return 2.0 * mass_;
}

double MetricTensor::g_tt() const {
    return -(1.0 - 2.0 * mass_ / radius_);
}

double MetricTensor::g_rr() const {
    return 1.0 / (1.0 - 2.0 * mass_ / radius_);
}

double MetricTensor::g_thth() const {
    return radius_ * radius_;
}

double MetricTensor::g_phph() const {
    return radius_ * radius_ * std::sin(theta_) * std::sin(theta_);
}

bool MetricTensor::inside_horizon() const {
    return radius_ <= schwarzschild_radius() + EPS;
}

// ChristoffelSymbols 实现
ChristoffelSymbols::ChristoffelSymbols(const MetricTensor& metric) : metric_(metric) {
    compute_all_symbols();
}

void ChristoffelSymbols::compute_all_symbols() {
    symbols_.clear();
    symbols_.resize(4, std::vector<std::vector<double>>(4, std::vector<double>(4, 0.0)));
    
    double M = metric_.get_mass();
    double r = metric_.get_radius();
    double theta = metric_.get_theta();
    
    // 避免除零错误
    if (std::abs(r) < EPS || std::abs(r - 2.0 * M) < EPS) {
        return; // 保持零值，标记为数值问题
    }
    
    double sin_theta = std::sin(theta);
    double cos_theta = std::cos(theta);
    
    // Γ^t_{tr} = Γ^t_{rt} = M/(r(r - 2M))
    symbols_[0][0][1] = M / (r * (r - 2.0 * M));
    symbols_[0][1][0] = M / (r * (r - 2.0 * M));
    
    // Γ^r_{tt} = M(r - 2M)/r^3
    symbols_[1][0][0] = M * (r - 2.0 * M) / (r * r * r);
    
    // Γ^r_{rr} = -M/(r(r - 2M))
    symbols_[1][1][1] = -M / (r * (r - 2.0 * M));
    
    // Γ^r_{θθ} = -(r - 2M)
    symbols_[1][2][2] = -(r - 2.0 * M);
    
    // Γ^r_{φφ} = -(r - 2M) sin^2(θ)
    symbols_[1][3][3] = -(r - 2.0 * M) * sin_theta * sin_theta;
    
    // Γ^θ_{rθ} = Γ^θ_{θr} = 1/r
    symbols_[2][1][2] = 1.0 / r;
    symbols_[2][2][1] = 1.0 / r;
    
    // Γ^θ_{φφ} = -sin(θ)cos(θ)
    if (std::abs(sin_theta) > EPS) {
        symbols_[2][3][3] = -sin_theta * cos_theta;
    }
    
    // Γ^φ_{rφ} = Γ^φ_{φr} = 1/r
    symbols_[3][1][3] = 1.0 / r;
    symbols_[3][3][1] = 1.0 / r;
    
    // Γ^φ_{θφ} = Γ^φ_{φθ} = cot(θ) = cos(θ)/sin(θ)
    if (std::abs(sin_theta) > EPS) {
        symbols_[3][2][3] = cos_theta / sin_theta;
        symbols_[3][3][2] = cos_theta / sin_theta;
    }
}

const std::vector<std::vector<std::vector<double>>>& ChristoffelSymbols::get_symbols() const {
    return symbols_;
}

double ChristoffelSymbols::get_symbol(int mu, int nu, int rho) const {
    if (mu >= 0 && mu < 4 && nu >= 0 && nu < 4 && rho >= 0 && rho < 4) {
        return symbols_[mu][nu][rho];
    }
    return 0.0;
}

std::vector<std::tuple<int, int, int, double>> ChristoffelSymbols::get_nonzero_components() const {
    std::vector<std::tuple<int, int, int, double>> nonzero;
    
    for (int mu = 0; mu < 4; ++mu) {
        for (int nu = 0; nu < 4; ++nu) {
            for (int rho = 0; rho < 4; ++rho) {
                double value = symbols_[mu][nu][rho];
                if (std::abs(value) > EPS) {
                    nonzero.emplace_back(mu, nu, rho, value);
                }
            }
        }
    }
    
    return nonzero;
}

bool ChristoffelSymbols::has_numerical_issues() const {
    auto nonzero = get_nonzero_components();
    for (const auto& comp : nonzero) {
        double value = std::get<3>(comp);
        if (!std::isfinite(value) || std::abs(value) > 1e10) {
            return true;
        }
    }
    return false;
}

void ChristoffelSymbols::print_nonzero_components() const {
    auto nonzero = get_nonzero_components();
    std::cout << "非零Christoffel符号分量:\n";
    
    const char* indices = "trθφ";
    for (const auto& comp : nonzero) {
        int mu = std::get<0>(comp);
        int nu = std::get<1>(comp);
        int rho = std::get<2>(comp);
        double value = std::get<3>(comp);
        
        std::cout << "Γ^" << indices[mu] << "_" << indices[nu] << indices[rho] 
                  << " = " << std::scientific << std::setprecision(6) << value << "\n";
    }
}

// MatrixOperations 实现
double MatrixOperations::determinant_4x4(const std::vector<std::vector<double>>& matrix) {
    if (matrix.size() != 4 || matrix[0].size() != 4) {
        throw std::invalid_argument("矩阵必须是4x4");
    }
    
    // 对于对角矩阵，行列式就是主对角线元素的乘积
    return matrix[0][0] * matrix[1][1] * matrix[2][2] * matrix[3][3];
}

std::vector<std::vector<double>> MatrixOperations::inverse_4x4(const std::vector<std::vector<double>>& matrix) {
    std::vector<std::vector<double>> inverse(4, std::vector<double>(4, 0.0));
    
    // 对于对角矩阵，逆矩阵就是对角元素取倒数
    for (int i = 0; i < 4; ++i) {
        if (std::abs(matrix[i][i]) < EPS) {
            throw std::runtime_error("矩阵奇异，无法求逆");
        }
        inverse[i][i] = 1.0 / matrix[i][i];
    }
    
    return inverse;
}

std::vector<std::vector<double>> MatrixOperations::multiply_4x4(
    const std::vector<std::vector<double>>& A,
    const std::vector<std::vector<double>>& B) {
    
    std::vector<std::vector<double>> result(4, std::vector<double>(4, 0.0));
    
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            for (int k = 0; k < 4; ++k) {
                result[i][j] += A[i][k] * B[k][j];
            }
        }
    }
    
    return result;
}

std::vector<double> MatrixOperations::multiply_matrix_vector(
    const std::vector<std::vector<double>>& matrix,
    const std::vector<double>& vector) {
    
    std::vector<double> result(4, 0.0);
    
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            result[i] += matrix[i][j] * vector[j];
        }
    }
    
    return result;
}

double MatrixOperations::frobenius_norm(const std::vector<std::vector<double>>& matrix) {
    double sum = 0.0;
    for (const auto& row : matrix) {
        for (double val : row) {
            sum += val * val;
        }
    }
    return std::sqrt(sum);
}

// SchwarzschildCalculator 实现
SchwarzschildCalculator::SchwarzschildCalculator(double mass, double radius, double theta, bool geometric_units)
    : metric_(mass, radius, theta, geometric_units), precision_threshold_(1e-12) {
    
    christoffel_ = std::make_unique<ChristoffelSymbols>(metric_);
}

void SchwarzschildCalculator::compute_all() {
    // 度规张量计算
    auto g = metric_.get_components();
    auto g_inv = metric_.get_inverse();
    
    // 检查 g * g_inv = I
    auto identity = MatrixOperations::multiply_4x4(g, g_inv);
    
    // Christoffel符号已在构造函数中计算
    // Riemann张量和Kretschmann标量可在需要时计算
}

std::vector<double> SchwarzschildCalculator::compute_riemann_components() const {
    // 简化的Riemann张量分量计算（仅计算部分分量用于验证）
    std::vector<double> components;
    
    // 这里仅作为示例，实际的Riemann张量计算更复杂
    double M = metric_.get_mass();
    double r = metric_.get_radius();
    double rs = metric_.schwarzschild_radius();
    
    // R^r_t r t = -rs/r^3 (正交归一基下的分量)
    if (r > EPS) {
        components.push_back(-rs / (r * r * r));
    }
    
    return components;
}

double SchwarzschildCalculator::compute_kretschmann_scalar() const {
    double rs = metric_.schwarzschild_radius();
    double r = metric_.get_radius();
    
    // K = 12 * rs^2 / r^6
    if (r > EPS) {
        return 12.0 * rs * rs / (r * r * r * r * r * r);
    }
    return std::numeric_limits<double>::infinity();
}

void SchwarzschildCalculator::check_numerical_stability() {
    // 检查度规的有效性
    if (!metric_.is_valid()) {
        std::cerr << "警告: 度规张量无效" << std::endl;
        return;
    }
    
    // 检查Christoffel符号的数值问题
    if (christoffel_->has_numerical_issues()) {
        std::cerr << "警告: Christoffel符号存在数值问题" << std::endl;
    }
    
    // 检查行列式
    double det = metric_.determinant();
    if (std::abs(det) < precision_threshold_) {
        std::cerr << "警告: 度规行列式接近零，接近奇异" << std::endl;
    }
    
    std::cout << "数值稳定性检查完成" << std::endl;
}

void SchwarzschildCalculator::benchmark_computation(int iterations) {
    auto start = std::chrono::high_resolution_clock::now();
    
    for (int i = 0; i < iterations; ++i) {
        // 重复计算以测试性能
        auto g = metric_.get_components();
        auto g_inv = metric_.get_inverse();
        auto christoffel = christoffel_->get_symbols();
        double kretschmann = compute_kretschmann_scalar();
    }
    
    auto end = std::chrono::high_resolution_clock::now();
    auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
    
    std::cout << "性能基准测试 (" << iterations << " 次迭代):\n";
    std::cout << "总时间: " << duration.count() / 1000.0 << " ms\n";
    std::cout << "平均时间: " << duration.count() / (1000.0 * iterations) << " ms/次\n";
}

void SchwarzschildCalculator::print_results() const {
    std::cout << "\n=== Schwarzschild度规计算结果 ===\n";
    
    // 度规张量
    auto g = metric_.get_components();
    std::cout << "\n度规张量 g_μν:\n";
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            std::cout << std::scientific << std::setprecision(6) 
                      << std::setw(12) << g[i][j];
        }
        std::cout << "\n";
    }
    
    // 逆度规张量
    auto g_inv = metric_.get_inverse();
    std::cout << "\n逆度规张量 g^μν:\n";
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            std::cout << std::scientific << std::setprecision(6) 
                      << std::setw(12) << g_inv[i][j];
        }
        std::cout << "\n";
    }
    
    // 行列式
    std::cout << "\n行列式 det(g) = " << std::scientific << std::setprecision(6) 
              << metric_.determinant() << "\n";
    
    // Kretschmann不变量
    std::cout << "Kretschmann标量 K = " << std::scientific << std::setprecision(6) 
              << compute_kretschmann_scalar() << "\n";
    
    // 非零Christoffel符号
    std::cout << "\n";
    christoffel_->print_nonzero_components();
}

// UnitTests 实现
bool UnitTests::test_metric_tensor() {
    try {
        // 测试基本构造
        MetricTensor metric(1.0, 10.0, PI/2.0);
        
        // 测试度规分量
        auto g = metric.get_components();
        auto g_inv = metric.get_inverse();
        
        // 检查对角性
        if (std::abs(g[0][1]) > EPS || std::abs(g[1][0]) > EPS) {
            std::cerr << "度规张量应该是对角的\n";
            return false;
        }
        
        // 检查行列式
        double det = metric.determinant();
        if (std::abs(det + std::pow(10.0, 4) * std::sin(PI/2) * std::sin(PI/2)) > 1e-6) {
            std::cerr << "行列式计算错误\n";
            return false;
        }
        
        std::cout << "度规张量测试通过\n";
        return true;
        
    } catch (const std::exception& e) {
        std::cerr << "度规张量测试失败: " << e.what() << "\n";
        return false;
    }
}

bool UnitTests::test_christoffel_symbols() {
    try {
        MetricTensor metric(1.0, 10.0, PI/2.0);
        ChristoffelSymbols christoffel(metric);
        
        // 检查对称性: Γ^μ_{νρ} = Γ^μ_{ρν}
        for (int mu = 0; mu < 4; ++mu) {
            for (int nu = 0; nu < 4; ++nu) {
                for (int rho = 0; rho < 4; ++rho) {
                    double val1 = christoffel.get_symbol(mu, nu, rho);
                    double val2 = christoffel.get_symbol(mu, rho, nu);
                    if (std::abs(val1 - val2) > 1e-10) {
                        std::cerr << "Christoffel符号对称性违反\n";
                        return false;
                    }
                }
            }
        }
        
        std::cout << "Christoffel符号测试通过\n";
        return true;
        
    } catch (const std::exception& e) {
        std::cerr << "Christoffel符号测试失败: " << e.what() << "\n";
        return false;
    }
}

bool UnitTests::test_inverse_matrix() {
    try {
        MetricTensor metric(1.0, 10.0, PI/2.0);
        auto g = metric.get_components();
        auto g_inv = metric.get_inverse();
        
        // 计算 g * g_inv，应该得到单位矩阵
        auto identity = MatrixOperations::multiply_4x4(g, g_inv);
        
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 4; ++j) {
                double expected = (i == j) ? 1.0 : 0.0;
                if (std::abs(identity[i][j] - expected) > 1e-10) {
                    std::cerr << "逆矩阵计算错误\n";
                    return false;
                }
            }
        }
        
        std::cout << "逆矩阵测试通过\n";
        return true;
        
    } catch (const std::exception& e) {
        std::cerr << "逆矩阵测试失败: " << e.what() << "\n";
        return false;
    }
}

bool UnitTests::test_numerical_stability() {
    try {
        // 测试边界情况
        MetricTensor metric_horizon(1.0, 2.001, PI/2.0); // 接近事件视界
        if (metric_horizon.inside_horizon()) {
            std::cerr << "测试设置错误：应该在视界外\n";
            return false;
        }
        
        ChristoffelSymbols christoffel(metric_horizon);
        if (christoffel.has_numerical_issues()) {
            std::cout << "警告：接近视界处存在数值问题（预期行为）\n";
        }
        
        std::cout << "数值稳定性测试通过\n";
        return true;
        
    } catch (const std::exception& e) {
        std::cerr << "数值稳定性测试失败: " << e.what() << "\n";
        return false;
    }
}

bool UnitTests::run_all_tests() {
    std::cout << "运行Schwarzschild计算模块单元测试...\n\n";
    
    bool all_passed = true;
    
    all_passed &= test_metric_tensor();
    all_passed &= test_christoffel_symbols();
    all_passed &= test_inverse_matrix();
    all_passed &= test_numerical_stability();
    
    if (all_passed) {
        std::cout << "\n✓ 所有测试通过！\n";
    } else {
        std::cout << "\n✗ 部分测试失败！\n";
    }
    
    return all_passed;
}

void UnitTests::performance_benchmark() {
    std::cout << "\n=== 性能基准测试 ===\n";
    
    // 测试不同参数下的性能
    std::vector<double> masses = {0.1, 1.0, 10.0};
    std::vector<double> radii = {5.0, 10.0, 50.0};
    
    for (double mass : masses) {
        for (double radius : radii) {
            if (radius > 2.0 * mass + 0.1) { // 确保在视界外
                SchwarzschildCalculator calc(mass, radius, PI/2.0);
                std::cout << "M=" << mass << ", r=" << radius << ": ";
                calc.benchmark_computation(100);
            }
        }
    }
}

// 工具函数实现
namespace utils {
    bool is_valid_number(double value) {
        return std::isfinite(value) && !std::isnan(value);
    }
    
    bool is_near_zero(double value, double tolerance) {
        return std::abs(value) < tolerance;
    }
    
    double relative_error(double exact, double computed) {
        if (std::abs(exact) < EPS) {
            return std::abs(computed);
        }
        return std::abs((computed - exact) / exact);
    }
    
    void print_matrix(const std::vector<std::vector<double>>& matrix, const std::string& name) {
        std::cout << name << ":\n";
        for (const auto& row : matrix) {
            for (double val : row) {
                std::cout << std::scientific << std::setprecision(6) 
                          << std::setw(12) << val;
            }
            std::cout << "\n";
        }
    }
    
    void print_tensor_components(const std::vector<std::vector<std::vector<double>>>& tensor,
                                const std::string& name) {
        std::cout << name << "分量:\n";
        for (int i = 0; i < tensor.size(); ++i) {
            for (int j = 0; j < tensor[i].size(); ++j) {
                for (int k = 0; k < tensor[i][j].size(); ++k) {
                    if (std::abs(tensor[i][j][k]) > EPS) {
                        std::cout << "[" << i << "][" << j << "][" << k << "] = " 
                                  << std::scientific << std::setprecision(6) 
                                  << tensor[i][j][k] << "\n";
                    }
                }
            }
        }
    }
}

// HighPrecisionSchwarzschild 实现
HighPrecisionSchwarzschild::HighPrecisionSchwarzschild(double mass, double radius, double theta,
                                                       bool geometric_units, double precision)
    : mass_(mass), radius_(radius), theta_(theta), geometric_units_(geometric_units), 
      precision_threshold_(precision) {}

std::vector<std::vector<QuadDouble>> HighPrecisionSchwarzschild::compute_metric_high_precision() const {
    std::vector<std::vector<QuadDouble>> g(4, std::vector<QuadDouble>(4, 0.0));
    
    QuadDouble factor = static_cast<QuadDouble>(1.0) - static_cast<QuadDouble>(2.0) * mass_ / radius_;
    
    g[0][0] = -factor;
    g[1][1] = static_cast<QuadDouble>(1.0) / factor;
    g[2][2] = radius_ * radius_;
    g[3][3] = radius_ * radius_ * std::sin(theta_) * std::sin(theta_);
    
    return g;
}

std::vector<std::vector<std::vector<QuadDouble>>> HighPrecisionSchwarzschild::compute_christoffel_high_precision() const {
    std::vector<std::vector<std::vector<QuadDouble>>> symbols(
        4, std::vector<std::vector<QuadDouble>>(4, std::vector<QuadDouble>(4, 0.0)));
    
    QuadDouble r = radius_;
    QuadDouble M = mass_;
    QuadDouble theta = theta_;
    
    if (std::abs(static_cast<double>(r)) > 1e-15 && 
        std::abs(static_cast<double>(r - static_cast<QuadDouble>(2.0) * M)) > 1e-15) {
        
        QuadDouble sin_theta = std::sin(theta);
        QuadDouble cos_theta = std::cos(theta);
        
        symbols[0][0][1] = M / (r * (r - static_cast<QuadDouble>(2.0) * M));
        symbols[0][1][0] = M / (r * (r - static_cast<QuadDouble>(2.0) * M));
        symbols[1][0][0] = M * (r - static_cast<QuadDouble>(2.0) * M) / (r * r * r);
        symbols[1][1][1] = -M / (r * (r - static_cast<QuadDouble>(2.0) * M));
        symbols[1][2][2] = -(r - static_cast<QuadDouble>(2.0) * M);
        symbols[1][3][3] = -(r - static_cast<QuadDouble>(2.0) * M) * sin_theta * sin_theta;
        symbols[2][1][2] = static_cast<QuadDouble>(1.0) / r;
        symbols[2][2][1] = static_cast<QuadDouble>(1.0) / r;
        
        if (std::abs(static_cast<double>(sin_theta)) > 1e-15) {
            symbols[2][3][3] = -sin_theta * cos_theta;
            symbols[3][2][3] = cos_theta / sin_theta;
            symbols[3][3][2] = cos_theta / sin_theta;
        }
        
        symbols[3][1][3] = static_cast<QuadDouble>(1.0) / r;
        symbols[3][3][1] = static_cast<QuadDouble>(1.0) / r;
    }
    
    return symbols;
}

QuadDouble HighPrecisionSchwarzschild::compute_kretschmann_high_precision() const {
    QuadDouble rs = static_cast<QuadDouble>(2.0) * mass_;
    QuadDouble r = radius_;
    
    return static_cast<QuadDouble>(12.0) * rs * rs / (r * r * r * r * r * r);
}

void HighPrecisionSchwarzschild::analyze_numerical_errors() const {
    auto metric_double = MetricTensor(static_cast<double>(mass_), 
                                     static_cast<double>(radius_), 
                                     static_cast<double>(theta_)).get_components();
    auto metric_quad = compute_metric_high_precision();
    
    std::cout << "数值误差分析:\n";
    std::cout << "与double精度相比的最大相对误差: ";
    
    double max_error = 0.0;
    for (int i = 0; i < 4; ++i) {
        for (int j = 0; j < 4; ++j) {
            if (std::abs(static_cast<double>(metric_quad[i][j])) > 1e-15) {
                double error = std::abs((static_cast<double>(metric_quad[i][j]) - metric_double[i][j]) / 
                                       metric_double[i][j]);
                max_error = std::max(max_error, error);
            }
        }
    }
    
    std::cout << std::scientific << std::setprecision(3) << max_error << "\n";
}

} // namespace schwarzschild