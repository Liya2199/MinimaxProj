// 基础示例：单个黑洞、简单光线
// 展示光线在单个黑洞引力场中的基本行为
#include "ray_tracker/include/RayTracker.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>
#include <fstream>
#include <cmath>

using namespace RayTracker;
using namespace std;

// 回调函数：打印光线轨迹点
void print_ray_point(const RayPoint& point, int& counter) {
    if (counter % 50 == 0) { // 每50个点打印一次
        cout << "步骤 " << counter << ": λ=" << point.lambda 
             << ", 位置=(" << fixed << setprecision(2) 
             << point.position.x() << "," << point.position.y() << "," << point.position.z() << ")" << endl;
    }
    counter++;
}

// 示例1.1: 最简单的光线弯曲
void example_1_1_simple_bending() {
    cout << "=== 示例1.1: 简单光线弯曲 ===" << endl;
    
    // 创建一个太阳质量的黑洞
    BlackHole black_hole(1.989e30); // 太阳质量
    
    RayTracker tracker(black_hole);
    
    // 设置计算参数
    IntegrationParams params;
    params.step_size = 1e-2;
    params.max_steps = 5000;
    params.escape_radius = 100.0;
    tracker.set_integration_params(params);
    
    // 初始条件：距离黑洞较远的光线
    Vec3 initial_pos(-20.0, 0, 0);  // 从左侧20单位处开始
    Vec3 initial_dir(1, 0, 0);      // 向右传播
    
    cout << "初始位置: (" << initial_pos.x() << ", " << initial_pos.y() << ", " << initial_pos.z() << ")" << endl;
    cout << "初始方向: (" << initial_dir.x() << ", " << initial_dir.y() << ", " << initial_dir.z() << ")" << endl;
    
    int point_counter = 0;
    auto trajectory = tracker.trace_ray(initial_pos, initial_dir,
                                      [&](const RayPoint& p) { print_ray_point(p, point_counter); },
                                      [&](RayType type, const RayTrajectory& traj) {
                                          cout << "光线类型: " << (int)type << endl;
                                          cout << "总距离: " << traj.total_distance << endl;
                                      });
    
    // 导出数据
    Utils::create_directory("output/basic");
    tracker.export_to_vtk("output/basic/simple_bending.vtk", trajectory);
    tracker.export_to_csv("output/basic/simple_bending.csv", trajectory);
    
    cout << "数据已保存到 output/basic/simple_bending" << endl;
    cout << endl;
}

// 示例1.2: 不同距离的光线
void example_1_2_impact_parameter() {
    cout << "=== 示例1.2: 入射参数效应 ===" << endl;
    
    BlackHole black_hole(1.989e30);
    RayTracker tracker(black_hole);
    
    // 创建不同入射距离的平行光线
    vector<pair<Vec3, Vec3>> rays;
    vector<double> impact_params = {5.0, 10.0, 15.0, 20.0, 25.0, 30.0};
    
    for (double b : impact_params) {
        rays.emplace_back(
            Vec3(b, -30.0, 0),  // 从下方30单位开始，水平距离为b
            Vec3(0, 1, 0)       // 向上传播
        );
    }
    
    cout << "计算 " << rays.size() << " 条不同入射参数的光线..." << endl;
    
    auto trajectories = tracker.trace_rays_batch(rays, nullptr,
                                               [&](RayType type, const RayTrajectory& traj) {
                                                   cout << "入射参数 " << traj.impact_parameter 
                                                        << ": 偏转角=" << traj.max_deflection_angle << "°" << endl;
                                               });
    
    // 分析偏转角与入射参数的关系
    ofstream analysis("output/basic/impact_parameter_analysis.csv");
    analysis << "入射参数,偏转角(度),轨迹类型,最近距离,总距离\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        analysis << impact_params[i] << ","
                 << trajectories[i].max_deflection_angle << ","
                 << (int)trajectories[i].type << ","
                 << trajectories[i].closest_approach << ","
                 << trajectories[i].total_distance << "\n";
    }
    analysis.close();
    
    // 分别导出每条轨迹
    for (size_t i = 0; i < trajectories.size(); ++i) {
        string filename = "output/basic/ray_b" + to_string(i) + ".vtk";
        tracker.export_to_vtk(filename, trajectories[i]);
    }
    
    cout << "分析结果保存到 output/basic/impact_parameter_analysis.csv" << endl;
    cout << endl;
}

// 示例1.3: 黑洞阴影
void example_1_3_black_hole_shadow() {
    cout << "=== 示例1.3: 黑洞阴影 ===" << endl;
    
    BlackHole black_hole(1.989e30);
    RayTracker tracker(black_hole);
    
    // 创建围绕黑洞的环形光线网格
    vector<pair<Vec3, Vec3>> shadow_rays;
    int num_rays = 72; // 每5度一条光线
    double start_radius = 15.0;
    double end_radius = 25.0;
    
    // 从各个方向射向黑洞的光线
    for (int i = 0; i < num_rays; ++i) {
        double angle = 2 * M_PI * i / num_rays;
        double radius = start_radius + (end_radius - start_radius) * (i % 12) / 12.0;
        
        double x = radius * cos(angle);
        double y = radius * sin(angle);
        
        // 指向黑洞中心的径向方向
        Vec3 pos(x, y, 0);
        Vec3 dir(-x, -y, 0);
        dir.normalize();
        
        shadow_rays.emplace_back(pos, dir);
    }
    
    cout << "计算 " << shadow_rays.size() << " 条阴影光线..." << endl;
    
    auto trajectories = tracker.trace_rays_batch(shadow_rays);
    
    // 分析被捕获的光线
    vector<Vec3> captured_points;
    vector<Vec3> escaped_points;
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        if (trajectories[i].type == RayType::CAPTURED) {
            // 找到最后的位置点
            auto points = trajectories[i].get_points();
            if (!points.empty()) {
                captured_points.push_back(points.back().position);
            }
        } else {
            // 逃逸光线的最后位置
            auto points = trajectories[i].get_points();
            if (!points.empty()) {
                escaped_points.push_back(points.back().position);
            }
        }
    }
    
    cout << "被捕获光线: " << captured_points.size() << endl;
    cout << "逃逸光线: " << escaped_points.size() << endl;
    
    // 保存阴影轮廓
    ofstream shadow_file("output/basic/shadow_contour.csv");
    shadow_file << "x,y,z,type\n";
    for (const auto& p : captured_points) {
        shadow_file << p.x() << "," << p.y() << "," << p.z() << ",captured\n";
    }
    for (const auto& p : escaped_points) {
        shadow_file << p.x() << "," << p.y() << "," << p.z() << ",escaped\n";
    }
    shadow_file.close();
    
    cout << "阴影数据保存到 output/basic/shadow_contour.csv" << endl;
    cout << endl;
}

// 示例1.4: 光线轨迹类型演示
void example_1_4_ray_types() {
    cout << "=== 示例1.4: 光线轨迹类型 ===" << endl;
    
    BlackHole black_hole(1.989e30);
    RayTracker tracker(black_hole);
    
    // 创建不同类型的轨迹
    vector<pair<Vec3, Vec3>> test_rays = {
        // 弱偏转：远距离光线
        {Vec3(0, -40, 0), Vec3(0, 1, 0)},
        {Vec3(5, -40, 0), Vec3(0, 1, 0)},
        {Vec3(10, -40, 0), Vec3(0, 1, 0)},
        
        // 强偏转：中等距离光线
        {Vec3(2, -30, 0), Vec3(0, 1, 0)},
        {Vec3(3, -30, 0), Vec3(0, 1, 0)},
        
        // 捕获：近距离光线
        {Vec3(0.5, -20, 0), Vec3(0, 1, 0)},
        {Vec3(1.0, -20, 0), Vec3(0, 1, 0)},
        
        // 逃逸：高角度光线
        {Vec3(10, -20, 0), Vec3(0.5, 1, 0)},
        {Vec3(15, -20, 0), Vec3(0.7, 1, 0)}
    };
    
    cout << "测试不同类型的轨迹..." << endl;
    
    auto trajectories = tracker.trace_rays_batch(test_rays, nullptr,
                                               [&](RayType type, const RayTrajectory& traj) {
                                                   string type_name;
                                                   switch (type) {
                                                       case RayType::WEAK_DEFLECTION: type_name = "弱偏转"; break;
                                                       case RayType::STRONG_DEFLECTION: type_name = "强偏转"; break;
                                                       case RayType::CAPTURED: type_name = "捕获"; break;
                                                       case RayType::ESCAPED: type_name = "逃逸"; break;
                                                   }
                                                   cout << "轨迹类型: " << type_name 
                                                        << ", 偏转角: " << traj.max_deflection_angle << "°" << endl;
                                               });
    
    // 统计各种类型
    int weak_count = 0, strong_count = 0, captured_count = 0, escaped_count = 0;
    for (const auto& traj : trajectories) {
        switch (traj.type) {
            case RayType::WEAK_DEFLECTION: weak_count++; break;
            case RayType::STRONG_DEFLECTION: strong_count++; break;
            case RayType::CAPTURED: captured_count++; break;
            case RayType::ESCAPED: escaped_count++; break;
        }
    }
    
    cout << "\n轨迹统计:" << endl;
    cout << "弱偏转: " << weak_count << endl;
    cout << "强偏转: " << strong_count << endl;
    cout << "捕获: " << captured_count << endl;
    cout << "逃逸: " << escaped_count << endl;
    
    cout << endl;
}

// 主函数
int main() {
    cout << "基础光线弯曲示例程序" << endl;
    cout << "===================" << endl;
    cout << endl;
    
    try {
        example_1_1_simple_bending();
        example_1_2_impact_parameter();
        example_1_3_black_hole_shadow();
        example_1_4_ray_types();
        
        cout << "所有基础示例运行完成！" << endl;
        cout << "请查看 output/basic/ 目录中的输出文件" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}