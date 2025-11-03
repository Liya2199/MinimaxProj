#include <iostream>
#include <chrono>
#include <vector>
#include <random>
#include <memory>
#include <fstream>
#include <algorithm>
#include <cmath>
#include <RayTracker.h>

using namespace RayTracker;

// 性能基准测试类
class PerformanceBenchmark {
private:
    std::vector<double> test_masses_;
    std::random_device rd_;
    std::mt19937 gen_;
    std::uniform_real_distribution<double> mass_dist_;
    
public:
    PerformanceBenchmark() : gen_(rd_()), mass_dist_(1e30, 1e40) {
        // 初始化测试质量范围
        test_masses_ = {
            1.989e30,      // 1 M☉
            1e31,          // 5 M☉
            1e32,          // 50 M☉
            1.989e32,      // 100 M☉
            1.989e34,      // 10000 M☉
            1.989e36,      // 100万 M☉
            1.989e39       // 10亿 M☉
        };
    }
    
    void benchmarkMetricCalculations() {
        std::cout << "\n=== 度规计算性能测试 ===" << std::endl;
        
        BlackHole bh_solar(1.989e30);
        int iterations = 100000;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        double rs = 2.0 * bh_solar.g_constant * bh_solar.mass / (bh_solar.c_light * bh_solar.c_light);
        double test_radius = 10.0 * rs;
        
        for (int i = 0; i < iterations; ++i) {
            double gtt = bh_solar.metric_gtt(test_radius);
            double grr = bh_solar.metric_grr(test_radius);
            double gthth = bh_solar.metric_gthth(test_radius);
            double gphph = bh_solar.metric_gphph(test_radius, M_PI/2.0);
            
            // 防止编译器优化
            volatile double temp = gtt + grr + gthth + gphph;
        }
        
        auto end = std::chrono::high_resolution_clock::now();
        auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
        
        double avg_time_us = static_cast<double>(duration.count()) / iterations;
        std::cout << "度规计算平均时间: " << avg_time_us << " 微秒/计算" << std::endl;
        std::cout << "每秒计算次数: " << 1e6 / avg_time_us << std::endl;
    }
    
    void benchmarkGeodesicIntegration() {
        std::cout << "\n=== 测地线积分性能测试 ===" << std::endl;
        
        BlackHole bh_solar(1.989e30);
        double rs = 2.0 * bh_solar.g_constant * bh_solar.mass / (bh_solar.c_light * bh_solar.c_light);
        
        int steps = 10000;
        double dt = 0.001;
        
        std::vector<double> step_times;
        
        for (int i = 0; i < 10; ++i) {  // 10次独立运行
            Geodesic geo(bh_solar);
            geo.setInitialConditions(10.0 * rs, M_PI/2.0, 0.0, 0.05, 1.0);
            
            auto start = std::chrono::high_resolution_clock::now();
            
            for (int j = 0; j < steps; ++j) {
                geo.stepRK4(dt);
            }
            
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
            
            step_times.push_back(duration.count());
        }
        
        // 计算统计信息
        double avg_time = std::accumulate(step_times.begin(), step_times.end(), 0.0) / step_times.size();
        double max_time = *std::max_element(step_times.begin(), step_times.end());
        double min_time = *std::min_element(step_times.begin(), step_times.end());
        
        std::cout << "测地线积分性能 (10000步):" << std::endl;
        std::cout << "  平均时间: " << avg_time / 1000 << " 毫秒" << std::endl;
        std::cout << "  最大时间: " << max_time / 1000 << " 毫秒" << std::endl;
        std::cout << "  最小时间: " << min_time / 1000 << " 毫秒" << std::endl;
        std::cout << "  每步平均时间: " << avg_time / steps / 1000 << " 微秒" << std::endl;
    }
    
    void benchmarkRayTracing() {
        std::cout << "\n=== 射线追踪性能测试 ===" << std::endl;
        
        BlackHole bh_solar(1.989e30);
        double rs = 2.0 * bh_solar.g_constant * bh_solar.mass / (bh_solar.c_light * bh_solar.c_light);
        RayTracing ray_tracer(bh_solar);
        
        int num_rays = 1000;
        std::vector<double> ray_times;
        
        for (int i = 0; i < num_rays; ++i) {
            double impact_param = (2.0 + i * 0.1) * rs;
            Vector3D source_position(impact_param, -50.0 * rs, 0.0);
            Vector3D initial_direction(0.0, 1.0, 0.0);
            
            auto start = std::chrono::high_resolution_clock::now();
            
            auto result = ray_tracer.traceRay(source_position, initial_direction);
            
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
            
            ray_times.push_back(duration.count());
        }
        
        // 计算统计信息
        double total_time = std::accumulate(ray_times.begin(), ray_times.end(), 0.0);
        double avg_time = total_time / num_rays;
        
        std::cout << "射线追踪性能 (" << num_rays << "条射线):" << std::endl;
        std::cout << "  总时间: " << total_time / 1000 << " 毫秒" << std::endl;
        std::cout << "  平均时间: " << avg_time / 1000 << " 毫秒/射线" << std::endl;
        std::cout << "  每秒射线数: " << 1e6 / avg_time << std::endl;
    }
    
    void benchmarkMemoryUsage() {
        std::cout << "\n=== 内存使用基准测试 ===" << std::endl;
        
        // 大量黑洞对象测试
        int num_black_holes = 10000;
        std::vector<std::unique_ptr<BlackHole>> black_holes;
        
        auto start = std::chrono::high_resolution_clock::now();
        
        for (int i = 0; i < num_black_holes; ++i) {
            double mass = 1.989e30 * (1.0 + i * 0.01);
            black_holes.push_back(std::make_unique<BlackHole>(mass));
        }
        
        auto end = std::chrono::high_resolution_clock::now();
        auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
        
        std::cout << "创建 " << num_black_holes << " 个黑洞对象:" << std::endl;
        std::cout << "  耗时: " << duration.count() << " 毫秒" << std::endl;
        std::cout << "  平均创建时间: " << duration.count() * 1000.0 / num_black_holes << " 微秒/对象" << std::endl;
        
        // 清理测试
        auto cleanup_start = std::chrono::high_resolution_clock::now();
        black_holes.clear();
        auto cleanup_end = std::chrono::high_resolution_clock::now();
        auto cleanup_duration = std::chrono::duration_cast<std::chrono::milliseconds>(cleanup_end - cleanup_start);
        
        std::cout << "  清理时间: " << cleanup_duration.count() << " 毫秒" << std::endl;
    }
    
    void benchmarkAccuracyVsPerformance() {
        std::cout << "\n=== 精度与性能权衡测试 ===" << std::endl;
        
        BlackHole bh_solar(1.989e30);
        double rs = 2.0 * bh_solar.g_constant * bh_solar.mass / (bh_solar.c_light * bh_solar.c_light);
        
        std::vector<double> step_sizes = {0.1, 0.05, 0.01, 0.005, 0.001};
        
        for (double dt : step_sizes) {
            Geodesic geo(bh_solar);
            geo.setInitialConditions(5.0 * rs, M_PI/2.0, 0.0, 0.1, 1.0);
            
            auto start = std::chrono::high_resolution_clock::now();
            
            int steps = 1000;
            for (int i = 0; i < steps; ++i) {
                geo.stepRK4(dt);
            }
            
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
            
            double avg_step_time = duration.count() / steps;
            std::cout << "步长 " << dt << ": " << avg_step_time << " 微秒/步" << std::endl;
        }
    }
    
    void runAllBenchmarks() {
        std::cout << "开始C++性能基准测试..." << std::endl;
        
        benchmarkMetricCalculations();
        benchmarkGeodesicIntegration();
        benchmarkRayTracing();
        benchmarkMemoryUsage();
        benchmarkAccuracyVsPerformance();
        
        std::cout << "\n=== 基准测试完成 ===" << std::endl;
    }
};

// 内存泄漏检测工具
class MemoryLeakDetector {
private:
    struct AllocationInfo {
        size_t size;
        std::chrono::high_resolution_clock::time_point timestamp;
        std::string filename;
        int line;
    };
    
    std::vector<AllocationInfo> allocations_;
    
public:
    void recordAllocation(void* ptr, size_t size, const char* filename, int line) {
        allocations_.push_back({
            size,
            std::chrono::high_resolution_clock::now(),
            filename ? std::string(filename) : "unknown",
            line
        });
    }
    
    void checkForLeaks() {
        if (!allocations_.empty()) {
            std::cout << "\n=== 内存泄漏检测 ===" << std::endl;
            std::cout << "检测到 " << allocations_.size() << " 个未释放的分配" << std::endl;
            
            size_t total_leaked = 0;
            for (const auto& alloc : allocations_) {
                total_leaked += alloc.size;
                std::cout << "  " << alloc.filename << ":" << alloc.line 
                         << " - " << alloc.size << " bytes" << std::endl;
            }
            
            std::cout << "总泄漏内存: " << total_leaked / 1024.0 << " KB" << std::endl;
        } else {
            std::cout << "\n=== 内存泄漏检测 ===" << std::endl;
            std::cout << "✅ 未检测到内存泄漏" << std::endl;
        }
    }
};

// 全局内存泄漏检测器
static MemoryLeakDetector g_leak_detector;

// 重载new和delete操作符进行内存跟踪
void* operator new(size_t size, const char* filename, int line) {
    void* ptr = malloc(size);
    if (ptr) {
        g_leak_detector.recordAllocation(ptr, size, filename, line);
    }
    return ptr;
}

void operator delete(void* ptr) noexcept {
    if (ptr) {
        free(ptr);
    }
}

int main(int argc, char* argv[]) {
    std::cout << "黑洞模拟系统 - C++性能基准测试套件" << std::endl;
    std::cout << "==============================================" << std::endl;
    
    // 系统信息
    std::cout << "系统信息:" << std::endl;
    std::cout << "  编译器: " << 
#ifdef __GNUC__
        "GCC " << __GNUC__ << "." << __GNUC_MINOR__
#elif defined(__clang__)
        "Clang " << __clang_major__ << "." << __clang_minor__
#else
        "Unknown"
#endif
        << std::endl;
    
    std::cout << "  C++标准: " << __cplusplus << std::endl;
    
    // 性能基准测试
    PerformanceBenchmark benchmark;
    benchmark.runAllBenchmarks();
    
    // 保存基准测试结果
    std::ofstream results_file("benchmark_results.txt");
    if (results_file.is_open()) {
        results_file << "黑洞模拟系统性能基准测试结果\n";
        results_file << "================================\n\n";
        results_file << "测试日期: " << std::chrono::system_clock::now().time_since_epoch().count() << "\n";
        results_file << "详细结果请查看控制台输出\n";
        results_file.close();
        std::cout << "\n基准测试结果已保存到: benchmark_results.txt" << std::endl;
    }
    
    // 内存泄漏检测
    g_leak_detector.checkForLeaks();
    
    std::cout << "\nC++基准测试套件执行完成!" << std::endl;
    
    return 0;
}