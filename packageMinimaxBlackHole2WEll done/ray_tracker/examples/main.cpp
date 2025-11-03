#include "../include/RayTracker.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>

using namespace RayTracker;
using namespace std;

// 回调函数示例
void point_callback(const RayPoint& point) {
    static int counter = 0;
    if (counter % 100 == 0) { // 每100个点打印一次
        cout << "点 " << counter << ": λ=" << point.lambda 
             << ", 位置=(" << point.position.x() << "," 
             << point.position.y() << "," << point.position.z() << ")" << endl;
    }
    counter++;
}

void ray_type_callback(RayType type, const RayTrajectory& trajectory) {
    string type_name;
    switch (type) {
        case RayType::WEAK_DEFLECTION:
            type_name = "弱偏转";
            break;
        case RayType::STRONG_DEFLECTION:
            type_name = "强偏转";
            break;
        case RayType::CAPTURED:
            type_name = "捕获";
            break;
        case RayType::ESCAPED:
            type_name = "逃逸";
            break;
    }
    
    cout << "光线类型: " << type_name << endl;
    cout << "  轨迹点数: " << trajectory.point_count() << endl;
    cout << "  总距离: " << trajectory.total_distance << endl;
    cout << "  最大偏转角: " << trajectory.max_deflection_angle << "°" << endl;
    cout << "  最近接近距离: " << trajectory.closest_approach << endl;
    cout << "  入射参数: " << trajectory.impact_parameter << endl;
    cout << endl;
}

// 示例1: 单条光线跟踪
void example_single_ray() {
    cout << "=== 示例1: 单条光线跟踪 ===" << endl;
    
    // 创建黑洞 (使用文档中的参数)
    BlackHole black_hole(8.54e36); // 质量8.54×10^36 kg
    
    // 创建光线跟踪器
    RayTracker tracker(black_hole);
    
    // 设置积分参数
    IntegrationParams int_params;
    int_params.step_size = 1e-3;
    int_params.max_steps = 10000;
    int_params.escape_radius = 50.0;
    tracker.set_integration_params(int_params);
    
    // 设置压缩参数
    CompressionParams comp_params;
    comp_params.enable_compression = true;
    tracker.set_compression_params(comp_params);
    
    // 初始条件：距离黑洞较远的光线
    Vec3 initial_position(0, -30, 0); // 从下方30单位处开始
    Vec3 initial_direction(0, 1, 0);  // 向上传播
    
    cout << "跟踪光线..." << endl;
    auto start_time = chrono::high_resolution_clock::now();
    
    auto trajectory = tracker.trace_ray(initial_position, initial_direction, 
                                      point_callback, ray_type_callback);
    
    auto end_time = chrono::high_resolution_clock::now();
    auto duration = chrono::duration_cast<chrono::milliseconds>(end_time - start_time);
    
    cout << "计算时间: " << duration.count() << " ms" << endl;
    
    // 导出结果
    Utils::create_directory("output");
    tracker.export_to_vtk("output/single_ray.vtk", trajectory);
    tracker.export_to_csv("output/single_ray.csv", trajectory);
    
    cout << "数据已导出到 output/ 目录" << endl;
    cout << endl;
}

// 示例2: 批量光线跟踪
void example_batch_rays() {
    cout << "=== 示例2: 批量光线跟踪 ===" << endl;
    
    BlackHole black_hole(8.54e36);
    RayTracker tracker(black_hole);
    
    // 创建多条不同入射参数的光线
    vector<pair<Vec3, Vec3>> ray_data;
    
    // 不同距离的平行光线
    for (int i = -5; i <= 5; ++i) {
        double distance = 20.0 + i * 2.0; // 从10到30单位的不同距离
        ray_data.emplace_back(
            Vec3(distance, -30, 0),  // 位置
            Vec3(0, 1, 0)            // 方向 (向上)
        );
    }
    
    cout << "跟踪 " << ray_data.size() << " 条光线..." << endl;
    
    auto start_time = chrono::high_resolution_clock::now();
    auto trajectories = tracker.trace_rays_batch(ray_data, nullptr, ray_type_callback);
    auto end_time = chrono::high_resolution_clock::now();
    auto duration = chrono::duration_cast<chrono::milliseconds>(end_time - start_time);
    
    cout << "总计算时间: " << duration.count() << " ms" << endl;
    cout << "平均每条光线: " << duration.count() / ray_data.size() << " ms" << endl;
    
    // 导出批量结果
    tracker.export_trajectories_to_json("output/batch_rays.json", trajectories);
    
    // 打印统计信息
    tracker.print_statistics(trajectories);
    
    // 分别导出每条轨迹
    for (size_t i = 0; i < trajectories.size(); ++i) {
        string filename = "output/ray_" + to_string(i) + ".vtk";
        tracker.export_to_vtk(filename, trajectories[i]);
    }
    
    cout << "批量数据已导出到 output/ 目录" << endl;
    cout << endl;
}

// 示例3: 不同入射角度的光线
void example_different_angles() {
    cout << "=== 示例3: 不同入射角度的光线 ===" << endl;
    
    BlackHole black_hole(8.54e36);
    RayTracker tracker(black_hole);
    
    vector<pair<Vec3, Vec3>> ray_data;
    
    // 不同角度的光线
    vector<double> angles = {0, 15, 30, 45, 60, 75, 90}; // 度数
    
    for (double angle : angles) {
        double radian = angle * M_PI / 180.0;
        ray_data.emplace_back(
            Vec3(25, -30, 0),                    // 相同起始位置
            Vec3(std::sin(radian), std::cos(radian), 0) // 不同角度
        );
    }
    
    cout << "跟踪不同角度的光线..." << endl;
    
    auto trajectories = tracker.trace_rays_batch(ray_data, nullptr, ray_type_callback);
    
    // 分析角度对偏转的影响
    cout << "角度分析:" << endl;
    for (size_t i = 0; i < trajectories.size(); ++i) {
        cout << "角度 " << angles[i] << "°: 偏转角=" 
             << trajectories[i].max_deflection_angle << "°, 类型="
             << (int)trajectories[i].type << endl;
    }
    
    // 导出角度分析结果
    ofstream analysis_file("output/angle_analysis.csv");
    analysis_file << "入射角度(度),最大偏转角(度),轨迹类型,最近距离,轨迹点数\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        analysis_file << angles[i] << ","
                     << trajectories[i].max_deflection_angle << ","
                     << (int)trajectories[i].type << ","
                     << trajectories[i].closest_approach << ","
                     << trajectories[i].point_count() << "\n";
    }
    analysis_file.close();
    
    cout << "角度分析结果已保存到 output/angle_analysis.csv" << endl;
    cout << endl;
}

// 示例4: 性能测试
void example_performance_test() {
    cout << "=== 示例4: 性能测试 ===" << endl;
    
    BlackHole black_hole(8.54e36);
    RayTracker tracker(black_hole);
    
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 5000;
    params.escape_radius = 30.0;
    tracker.set_integration_params(params);
    
    // 测试不同步长的性能
    vector<double> step_sizes = {1e-2, 5e-3, 1e-3, 5e-4, 1e-4};
    
    cout << "步长性能测试:" << endl;
    cout << "步长\t\t点数\t\t时间(ms)\t质量分数" << endl;
    
    for (double step_size : step_sizes) {
        params.step_size = step_size;
        tracker.set_integration_params(params);
        
        vector<pair<Vec3, Vec3>> test_rays = {
            {Vec3(15, -20, 0), Vec3(0, 1, 0)},
            {Vec3(20, -20, 0), Vec3(0, 1, 0)},
            {Vec3(25, -20, 0), Vec3(0, 1, 0)}
        };
        
        auto start_time = chrono::high_resolution_clock::now();
        auto trajectories = tracker.trace_rays_batch(test_rays);
        auto end_time = chrono::high_resolution_clock::now();
        
        auto duration = chrono::duration_cast<chrono::microseconds>(end_time - start_time);
        size_t total_points = 0;
        for (const auto& traj : trajectories) {
            total_points += traj.point_count();
        }
        
        double quality_score = total_points / (duration.count() / 1000.0); // 点数/ms
        
        cout << step_size << "\t\t" << total_points << "\t\t"
             << duration.count() / 1000.0 << "\t\t" << quality_score << endl;
    }
    
    cout << endl;
}

// 示例5: 可视化数据生成
void example_visualization_data() {
    cout << "=== 示例5: 可视化数据生成 ===" << endl;
    
    BlackHole black_hole(8.54e36);
    
    // 生成引力透镜网格
    auto lensing_grid = Visualization::generate_lensing_grid(40.0, 50);
    
    // 生成黑洞阴影
    auto shadow = Visualization::generate_black_hole_shadow(black_hole, 100);
    
    cout << "引力透镜网格点数: " << lensing_grid.size() << endl;
    cout << "黑洞阴影点数: " << shadow.size() << endl;
    
    // 导出可视化数据
    ofstream grid_file("output/lensing_grid.csv");
    grid_file << "x,y,z\n";
    for (const auto& point : lensing_grid) {
        grid_file << point.x() << "," << point.y() << "," << point.z() << "\n";
    }
    grid_file.close();
    
    ofstream shadow_file("output/black_hole_shadow.csv");
    shadow_file << "x,y,z\n";
    for (const auto& point : shadow) {
        shadow_file << point.x() << "," << point.y() << "," << point.z() << "\n";
    }
    shadow_file.close();
    
    cout << "可视化数据已导出到 output/ 目录" << endl;
    cout << endl;
}

int main() {
    cout << "C++光线轨迹跟踪引擎演示程序" << endl;
    cout << "基于docs/video_analysis.md中的参数设计" << endl;
    cout << "=====================================" << endl;
    cout << endl;
    
    // 打印黑洞参数
    BlackHole bh(8.54e36);
    cout << "黑洞参数:" << endl;
    cout << "质量: " << bh.mass << " kg" << endl;
    cout << "史瓦西半径: " << bh.radius_s << " m" << endl;
    cout << "光子球半径: " << bh.photon_sphere << " m" << endl;
    cout << endl;
    
    try {
        // 运行各种示例
        example_single_ray();
        example_batch_rays();
        example_different_angles();
        example_performance_test();
        example_visualization_data();
        
        cout << "所有示例运行完成！" << endl;
        cout << "请查看 output/ 目录中的输出文件" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}