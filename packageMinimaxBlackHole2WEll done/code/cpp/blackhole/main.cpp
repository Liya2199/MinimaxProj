#include "schwarzschild.hpp"
#include <iostream>
#include <iomanip>
#include <vector>
#include <memory>

using namespace schwarzschild;

void demonstrate_basic_usage() {
    std::cout << "=== Schwarzschild度规计算模块基本使用演示 ===\n\n";
    
    // 创建一个典型的Schwarzschild黑洞（太阳质量）
    double solar_mass = 1.0;  // 太阳质量 (几何单位制)
    double radius = 10.0;     // 10倍Schwarzschild半径
    double theta = M_PI / 2.0; // 赤道面
    
    try {
        SchwarzschildCalculator calculator(solar_mass, radius, theta);
        
        std::cout << "计算参数:\n";
        std::cout << "质量 M = " << solar_mass << "\n";
        std::cout << "径向坐标 r = " << radius << "\n";
        std::cout << "极角 θ = " << theta << " rad\n";
        std::cout << "Schwarzschild半径 rs = " << calculator.get_metric().schwarzschild_radius() << "\n";
        
        // 执行完整计算
        calculator.compute_all();
        
        // 检查数值稳定性
        calculator.check_numerical_stability();
        
        // 打印结果
        calculator.print_results();
        
    } catch (const std::exception& e) {
        std::cerr << "错误: " << e.what() << std::endl;
    }
}

void demonstrate_christoffel_symbols() {
    std::cout << "\n=== Christoffel符号详细分析 ===\n\n";
    
    MetricTensor metric(1.0, 5.0, M_PI / 2.0);
    ChristoffelSymbols christoffel(metric);
    
    std::cout << "输入参数:\n";
    std::cout << "M = 1.0, r = 5.0, θ = π/2\n";
    
    std::cout << "\n理论值对比验证:\n";
    std::cout << "Γ^t_tr = M/(r(r-2M)) = " << 1.0/(5.0*(5.0-2.0)) << "\n";
    std::cout << "计算值: " << christoffel.get_symbol(0, 0, 1) << "\n";
    
    std::cout << "\nΓ^r_tt = M(r-2M)/r^3 = " << 1.0*(5.0-2.0)/(125.0) << "\n";
    std::cout << "计算值: " << christoffel.get_symbol(1, 0, 0) << "\n";
    
    std::cout << "\n所有非零分量:\n";
    auto nonzero = christoffel.get_nonzero_components();
    const char* indices = "trθφ";
    
    for (const auto& comp : nonzero) {
        int mu = std::get<0>(comp);
        int nu = std::get<1>(comp);
        int rho = std::get<2>(comp);
        double value = std::get<3>(comp);
        
        std::cout << "Γ^" << indices[mu] << "_" << indices[nu] << indices[rho] 
                  << " = " << std::scientific << std::setprecision(8) << value << "\n";
    }
}

void demonstrate_metric_properties() {
    std::cout << "\n=== 度规张量性质验证 ===\n\n";
    
    std::vector<double> radii = {3.0, 5.0, 10.0, 20.0};
    double mass = 1.0;
    double theta = M_PI / 2.0;
    
    std::cout << std::fixed << std::setprecision(6);
    std::cout << "r\t\tdet(g)\t\t\t||g·g⁻¹ - I||\n";
    std::cout << "-----\t\t--------\t\t--------\n";
    
    for (double r : radii) {
        try {
            MetricTensor metric(mass, r, theta);
            auto g = metric.get_components();
            auto g_inv = metric.get_inverse();
            
            // 计算 g · g⁻¹ - I
            auto product = MatrixOperations::multiply_4x4(g, g_inv);
            double error = 0.0;
            for (int i = 0; i < 4; ++i) {
                for (int j = 0; j < 4; ++j) {
                    double expected = (i == j) ? 1.0 : 0.0;
                    error += std::abs(product[i][j] - expected);
                }
            }
            
            std::cout << r << "\t\t" << metric.determinant() << "\t\t" << error << "\n";
            
        } catch (const std::exception& e) {
            std::cout << r << "\t\t异常: " << e.what() << "\n";
        }
    }
}

void demonstrate_kretschmann_scalar() {
    std::cout << "\n=== Kretschmann不变量分析 ===\n\n";
    
    std::vector<double> radii = {3.0, 4.0, 5.0, 10.0, 20.0, 100.0};
    double mass = 1.0;
    
    std::cout << "r\t\tK = 12*rs²/r⁶\t\t渐近行为\n";
    std::cout << "-----\t\t---------\t\t--------\n";
    
    for (double r : radii) {
        if (r <= 2.0 * mass) continue; // 跳过事件视界内
        
        MetricTensor metric(mass, r, M_PI / 2.0);
        SchwarzschildCalculator calc(mass, r, M_PI / 2.0);
        double K = calc.compute_kretschmann_scalar();
        
        // 理论值: K = 12 * (2M)² / r⁶
        double rs = 2.0 * mass;
        double K_theory = 12.0 * rs * rs / std::pow(r, 6);
        
        std::cout << r << "\t\t" << K << "\t\t" 
                  << (K_theory / K) << "\n";
    }
}

void demonstrate_high_precision() {
    std::cout << "\n=== 高精度计算演示 ===\n\n";
    
    try {
        HighPrecisionSchwarzschild hp_calc(1.0, 5.0, M_PI / 2.0);
        
        std::cout << "高精度度规张量分量:\n";
        auto g_hp = hp_calc.compute_metric_high_precision();
        
        for (int i = 0; i < 4; ++i) {
            for (int j = 0; j < 4; ++j) {
                std::cout << std::setw(15) << std::setprecision(12) 
                          << static_cast<double>(g_hp[i][j]);
            }
            std::cout << "\n";
        }
        
        std::cout << "\n高精度Kretschmann标量:\n";
        auto K_hp = hp_calc.compute_kretschmann_high_precision();
        std::cout << std::setprecision(12) << static_cast<double>(K_hp) << "\n";
        
        // 与double精度比较
        MetricTensor metric_double(1.0, 5.0, M_PI / 2.0);
        SchwarzschildCalculator calc_double(1.0, 5.0, M_PI / 2.0);
        double K_double = calc_double.compute_kretschmann_scalar();
        
        std::cout << "\n精度比较:\n";
        std::cout << "Double精度: " << K_double << "\n";
        std::cout << "Long double精度: " << static_cast<double>(K_hp) << "\n";
        std::cout << "相对误差: " << std::abs((static_cast<double>(K_hp) - K_double) / K_double) << "\n";
        
    } catch (const std::exception& e) {
        std::cerr << "高精度计算错误: " << e.what() << std::endl;
    }
}

void demonstrate_numerical_stability() {
    std::cout << "\n=== 数值稳定性分析 ===\n\n";
    
    double mass = 1.0;
    
    // 测试不同半径下的稳定性
    std::vector<double> test_radii = {
        2.001,  // 非常接近事件视界
        2.1,    // 略大于事件视界
        3.0,    // 一般强场
        5.0,    // 中等场强
        10.0,   // 弱场
        100.0   // 极弱场
    };
    
    std::cout << "r\t\tg_tt\t\tg_rr\t\t条件数估计\n";
    std::cout << "-----\t\t-----\t\t-----\t\t--------\n";
    
    for (double r : test_radii) {
        try {
            MetricTensor metric(mass, r, M_PI / 2.0);
            
            if (!metric.is_valid()) {
                std::cout << r << "\t\t无效\t\t无效\t\tN/A\n";
                continue;
            }
            
            double g_tt = metric.g_tt();
            double g_rr = metric.g_rr();
            
            // 简单的条件数估计（基于最大特征值）
            double condition_number = std::max(std::abs(g_tt), std::abs(g_rr)) / 
                                    std::min(std::abs(g_tt), std::abs(g_rr));
            
            std::cout << std::fixed << std::setprecision(3)
                      << r << "\t\t" << g_tt << "\t\t" 
                      << g_rr << "\t\t" << condition_number << "\n";
            
        } catch (const std::exception& e) {
            std::cout << r << "\t\t异常: " << e.what() << "\n";
        }
    }
}

void interactive_demo() {
    std::cout << "\n=== 交互式演示 ===\n";
    std::cout << "输入质量、径向坐标和极角（用空格分隔），或输入'quit'退出:\n";
    
    while (true) {
        std::cout << "> ";
        std::string input;
        std::getline(std::cin, input);
        
        if (input == "quit" || input == "exit") {
            break;
        }
        
        try {
            std::istringstream iss(input);
            double mass, radius, theta;
            
            if (!(iss >> mass >> radius >> theta)) {
                std::cerr << "请输入三个数字：质量 径向坐标 极角\n";
                continue;
            }
            
            if (radius <= 2.0 * mass) {
                std::cerr << "错误：径向坐标必须大于Schwarzschild半径 (rs = " 
                          << 2.0 * mass << ")\n";
                continue;
            }
            
            SchwarzschildCalculator calc(mass, radius, theta);
            
            std::cout << "\n计算结果:\n";
            std::cout << "Schwarzschild半径 rs = " << calc.get_metric().schwarzschild_radius() << "\n";
            std::cout << "度规行列式 = " << calc.get_metric().determinant() << "\n";
            std::cout << "Kretschmann标量 = " << calc.compute_kretschmann_scalar() << "\n";
            
            if (calc.get_metric().inside_horizon()) {
                std::cout << "警告：位于事件视界内\n";
            }
            
            std::cout << "\n";
            
        } catch (const std::exception& e) {
            std::cerr << "计算错误: " << e.what() << "\n";
        }
    }
}

int main() {
    std::cout << "╔══════════════════════════════════════════════════════════════╗\n";
    std::cout << "║           Schwarzschild度规计算模块                          ║\n";
    std::cout << "║         C++相对论数值计算框架                               ║\n";
    std::cout << "╚══════════════════════════════════════════════════════════════╝\n\n";
    
    try {
        // 运行单元测试
        std::cout << "第一部分：单元测试\n";
        std::cout << "═══════════════════\n";
        bool tests_passed = UnitTests::run_all_tests();
        
        if (!tests_passed) {
            std::cerr << "警告：部分单元测试失败，但继续演示...\n\n";
        }
        
        // 基本使用演示
        std::cout << "\n第二部分：基本功能演示\n";
        std::cout << "═══════════════════════\n";
        demonstrate_basic_usage();
        
        // Christoffel符号演示
        demonstrate_christoffel_symbols();
        
        // 度规性质验证
        demonstrate_metric_properties();
        
        // Kretschmann不变量分析
        demonstrate_kretschmann_scalar();
        
        // 高精度计算演示
        demonstrate_high_precision();
        
        // 数值稳定性分析
        demonstrate_numerical_stability();
        
        // 性能基准测试
        std::cout << "\n第三部分：性能基准测试\n";
        std::cout << "═══════════════════════\n";
        UnitTests::performance_benchmark();
        
        // 交互式演示（可选）
        std::cout << "\n是否要启动交互式演示？(y/n): ";
        std::string choice;
        std::cin >> choice;
        std::cin.ignore(); // 清除换行符
        
        if (choice == "y" || choice == "Y") {
            interactive_demo();
        }
        
    } catch (const std::exception& e) {
        std::cerr << "程序执行错误: " << e.what() << std::endl;
        return 1;
    }
    
    std::cout << "\n程序执行完成！\n";
    std::cout << "感谢使用Schwarzschild度规计算模块。\n";
    
    return 0;
}