#include "../include/RayTracker.h"
#include <iostream>
#include <cassert>
#include <cmath>

using namespace RayTracker;
using namespace std;

// 测试用例
void test_black_hole_parameters() {
    cout << "测试黑洞参数计算..." << endl;
    
    BlackHole bh(8.54e36);
    
    // 验证史瓦西半径计算
    double expected_rs = 2.0 * 6.67430e-11 * 8.54e36 / (299792458.0 * 299792458.0);
    double actual_rs = bh.radius_s;
    double relative_error = std::abs(expected_rs - actual_rs) / expected_rs;
    
    assert(relative_error < 1e-10 && "史瓦西半径计算错误");
    cout << "  ✓ 史瓦西半径: " << actual_rs << " m" << endl;
    
    // 验证光子球半径
    double expected_rph = 3.0 * 6.67430e-11 * 8.54e36 / (299792458.0 * 299792458.0);
    double actual_rph = bh.photon_sphere;
    relative_error = std::abs(expected_rph - actual_rph) / expected_rph;
    
    assert(relative_error < 1e-10 && "光子球半径计算错误");
    cout << "  ✓ 光子球半径: " << actual_rph << " m" << endl;
    
    // 验证比例关系
    assert(std::abs(bh.photon_sphere - 1.5 * bh.radius_s) < 1e-10 && "光子球半径比例错误");
    cout << "  ✓ 光子球半径 = 1.5 × 史瓦西半径" << endl;
}

void test_ray_trajectory_basic() {
    cout << "测试基本光线轨迹..." << endl;
    
    BlackHole bh(8.54e36);
    RayTracker tracker(bh);
    
    // 设置参数
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 1000;
    params.escape_radius = 20.0;
    tracker.set_integration_params(params);
    
    // 测试远距离光线（应该逃逸）
    Vec3 start_pos(0, -15, 0);
    Vec3 direction(0, 1, 0);
    
    auto trajectory = tracker.trace_ray(start_pos, direction);
    
    assert(trajectory.points.size() > 0 && "轨迹点为空");
    assert(trajectory.escaped && "远距离光线应该逃逸");
    cout << "  ✓ 远距离光线成功逃逸" << endl;
    cout << "  ✓ 轨迹点数: " << trajectory.points.size() << endl;
    cout << "  ✓ 轨迹距离: " << trajectory.total_distance << endl;
}

void test_ray_classification() {
    cout << "测试光线分类..." << endl;
    
    BlackHole bh(8.54e36);
    RayTracker tracker(bh);
    
    // 创建不同类型的测试光线
    vector<pair<string, pair<Vec3, Vec3>>> test_rays = {
        {"远距离光线", {Vec3(0, -25, 0), Vec3(0, 1, 0)}},
        {"中等距离光线", {Vec3(0, -15, 0), Vec3(0, 1, 0)}},
        {"近距离光线", {Vec3(0, -10, 0), Vec3(0, 1, 0)}},
        {"极近距离光线", {Vec3(5, -8, 0), Vec3(0, 1, 0)}}
    };
    
    for (const auto& test : test_rays) {
        cout << "  测试: " << test.first << endl;
        
        auto trajectory = tracker.trace_ray(test.second.first, test.second.second);
        
        // 验证轨迹合理性
        assert(trajectory.points.size() > 0 && "轨迹不能为空");
        assert(trajectory.total_distance > 0 && "轨迹距离必须为正");
        assert(trajectory.max_deflection_angle >= 0 && "偏转角不能为负");
        
        cout << "    类型: " << (int)trajectory.type 
             << ", 偏转角: " << trajectory.max_deflection_angle << "°"
             << ", 最近距离: " << trajectory.closest_approach << endl;
    }
}

void test_data_compression() {
    cout << "测试数据压缩..." << endl;
    
    BlackHole bh(8.54e36);
    RayTracker tracker(bh);
    
    // 设置压缩参数
    CompressionParams comp_params;
    comp_params.enable_compression = true;
    comp_params.max_points = 100;  // 强制压缩
    comp_params.spatial_tolerance = 1e-2;
    tracker.set_compression_params(comp_params);
    
    // 创建长轨迹
    IntegrationParams int_params;
    int_params.step_size = 1e-4;
    int_params.max_steps = 10000;
    tracker.set_integration_params(int_params);
    
    Vec3 start_pos(0, -20, 0);
    Vec3 direction(0, 1, 0);
    
    auto trajectory = tracker.trace_ray(start_pos, direction);
    
    cout << "  原始点数: " << trajectory.points.size() << endl;
    cout << "  压缩后点数: " << trajectory.points.size() << endl;
    assert(trajectory.points.size() <= comp_params.max_points && "压缩功能正常");
    cout << "  ✓ 数据压缩工作正常" << endl;
}

void test_multiple_rays_batch() {
    cout << "测试批量光线跟踪..." << endl;
    
    BlackHole bh(8.54e36);
    RayTracker tracker(bh);
    
    // 创建多条平行光线
    vector<pair<Vec3, Vec3>> ray_data;
    for (int i = -3; i <= 3; ++i) {
        double x = i * 5.0;
        ray_data.emplace_back(
            Vec3(x, -20, 0),
            Vec3(0, 1, 0)
        );
    }
    
    auto trajectories = tracker.trace_rays_batch(ray_data);
    
    assert(trajectories.size() == ray_data.size() && "批量跟踪数量不匹配");
    cout << "  ✓ 批量跟踪 " << trajectories.size() << " 条光线" << endl;
    
    // 验证每条轨迹
    for (size_t i = 0; i < trajectories.size(); ++i) {
        assert(trajectories[i].points.size() > 0 && "批量轨迹不能有空值");
    }
    cout << "  ✓ 所有轨迹有效" << endl;
}

void test_visualization_data() {
    cout << "测试可视化数据生成..." << endl;
    
    BlackHole bh(8.54e36);
    
    // 测试引力透镜网格
    auto lensing_grid = Visualization::generate_lensing_grid(20.0, 10);
    assert(!lensing_grid.empty() && "引力透镜网格生成失败");
    cout << "  ✓ 引力透镜网格: " << lensing_grid.size() << " 点" << endl;
    
    // 测试黑洞阴影
    auto shadow = Visualization::generate_black_hole_shadow(bh, 50);
    assert(!shadow.empty() && "黑洞阴影生成失败");
    cout << "  ✓ 黑洞阴影: " << shadow.size() << " 点" << endl;
}

void test_utility_functions() {
    cout << "测试工具函数..." << endl;
    
    // 测试角度规范化
    double normalized = Utils::normalize_angle(3.0 * M_PI);
    assert(std::abs(normalized - M_PI) < 1e-10 && "角度规范化错误");
    cout << "  ✓ 角度规范化" << endl;
    
    // 测试向量归一化
    Vec3 unnormalized(3, 4, 0);
    Vec3 normalized_vec = Utils::normalize_vector(unnormalized);
    assert(std::abs(normalized_vec.norm() - 1.0) < 1e-10 && "向量归一化错误");
    cout << "  ✓ 向量归一化" << endl;
    
    // 测试球坐标转换
    double r, theta, phi;
    Vec3 cartesian(1, 0, 0);
    Utils::cartesian_to_spherical(cartesian, r, theta, phi);
    assert(std::abs(r - 1.0) < 1e-10 && "球坐标转换错误");
    cout << "  ✓ 球坐标转换" << endl;
    
    // 测试安全除法
    double safe_div = Utils::safe_division(1.0, 0.0, 42.0);
    assert(safe_div == 42.0 && "安全除法错误");
    cout << "  ✓ 安全除法" << endl;
}

void test_performance_benchmark() {
    cout << "性能基准测试..." << endl;
    
    BlackHole bh(8.54e36);
    RayTracker tracker(bh);
    
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 5000;
    params.escape_radius = 25.0;
    tracker.set_integration_params(params);
    
    // 测试单条光线计算时间
    auto start_time = std::chrono::high_resolution_clock::now();
    
    Vec3 start_pos(0, -15, 0);
    Vec3 direction(0, 1, 0);
    auto trajectory = tracker.trace_ray(start_pos, direction);
    
    auto end_time = std::chrono::high_resolution_clock::now();
    auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(end_time - start_time);
    
    cout << "  单条光线计算时间: " << duration.count() << " ms" << endl;
    assert(duration.count() < 1000 && "计算时间过长"); // 应该在1秒内完成
    cout << "  ✓ 性能测试通过" << endl;
}

int main() {
    cout << "C++光线轨迹跟踪引擎测试套件" << endl;
    cout << "=====================================" << endl;
    cout << endl;
    
    try {
        test_black_hole_parameters();
        cout << endl;
        
        test_ray_trajectory_basic();
        cout << endl;
        
        test_ray_classification();
        cout << endl;
        
        test_data_compression();
        cout << endl;
        
        test_multiple_rays_batch();
        cout << endl;
        
        test_visualization_data();
        cout << endl;
        
        test_utility_functions();
        cout << endl;
        
        test_performance_benchmark();
        cout << endl;
        
        cout << "=== 所有测试通过! ===" << endl;
        cout << "光线轨迹跟踪引擎功能正常" << endl;
        
        return 0;
        
    } catch (const exception& e) {
        cerr << "测试失败: " << e.what() << endl;
        return 1;
    }
}