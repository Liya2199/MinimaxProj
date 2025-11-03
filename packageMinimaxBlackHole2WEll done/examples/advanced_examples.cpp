// 进阶示例：双黑洞系统、复杂轨迹
// 展示多体引力系统中的光线传播和复杂动力学效应
#include "ray_tracker/include/RayTracker.h"
#include "ray_tracker/include/MultiBlackHole.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>
#include <fstream>
#include <cmath>
#include <complex>

using namespace RayTracker;
using namespace std;

// 双黑洞系统类
class BinaryBlackHoleSystem {
private:
    vector<BlackHole> black_holes;
    Vec3 center_of_mass;
    double separation;
    double total_mass;
    
public:
    BinaryBlackHoleSystem(double mass1, double mass2, double sep) {
        total_mass = mass1 + mass2;
        separation = sep;
        
        // 计算质心位置
        center_of_mass = Vec3(0, 0, 0);
        
        // 创建两个黑洞
        BlackHole bh1(mass1);
        BlackHole bh2(mass2);
        
        // 根据质心放置黑洞
        double r1 = separation * mass2 / total_mass;  // 质量1到质心的距离
        double r2 = separation * mass1 / total_mass;  // 质量2到质心的距离
        
        bh1.position = Vec3(-r1, 0, 0);
        bh2.position = Vec3(r2, 0, 0);
        
        black_holes.push_back(bh1);
        black_holes.push_back(bh2);
        
        cout << "双黑洞系统参数:" << endl;
        cout << "质量1: " << mass1 << " kg" << endl;
        cout << "质量2: " << mass2 << " kg" << endl;
        cout << "距离: " << separation << " m" << endl;
        cout << "总质量: " << total_mass << " kg" << endl;
    }
    
    const vector<BlackHole>& get_black_holes() const { return black_holes; }
    Vec3 get_center_of_mass() const { return center_of_mass; }
    double get_separation() const { return separation; }
    double get_total_mass() const { return total_mass; }
};

// 计算双黑洞系统中的引力势
Vec3 calculate_gravitational_potential(const vector<BlackHole>& holes, const Vec3& pos) {
    Vec3 potential(0, 0, 0);
    
    for (const auto& hole : holes) {
        Vec3 r = pos - hole.position;
        double r_mag = r.norm();
        if (r_mag > hole.radius_s) { // 避免奇点
            double phi = -hole.mass / r_mag;
            potential += r * (phi / (r_mag * r_mag)); // 梯度
        }
    }
    
    return potential;
}

// 示例2.1: 双黑洞系统基础演示
void example_2_1_binary_system() {
    cout << "=== 示例2.1: 双黑洞系统 ===" << endl;
    
    // 创建双黑洞系统（太阳质量和两倍太阳质量，间距10倍史瓦西半径）
    BlackHole bh1(1.989e30), bh2(3.978e30);
    double r_s = 2 * 6.674e-11 * 1.989e30 / (299792458 * 299792458); // 太阳的史瓦西半径
    bh1.position = Vec3(-5 * r_s, 0, 0);
    bh2.position = Vec3(5 * r_s, 0, 0);
    
    vector<BlackHole> binary_system = {bh1, bh2};
    
    cout << "黑洞1位置: (" << bh1.position.x() << ", " << bh1.position.y() << ", " << bh1.position.z() << ")" << endl;
    cout << "黑洞2位置: (" << bh2.position.x() << ", " << bh2.position.y() << ", " << bh2.position.z() << ")" << endl;
    
    // 创建围绕双黑洞的环形光线
    vector<pair<Vec3, Vec3>> rays;
    int num_rays = 48;
    double ring_radius = 50 * r_s;
    
    for (int i = 0; i < num_rays; ++i) {
        double angle = 2 * M_PI * i / num_rays;
        double x = ring_radius * cos(angle);
        double y = ring_radius * sin(angle);
        
        // 径向指向系统中心
        Vec3 pos(x, y, 0);
        Vec3 dir(-x, -y, 0);
        dir.normalize();
        
        rays.emplace_back(pos, dir);
    }
    
    cout << "计算 " << rays.size() << " 条双黑洞系统光线..." << endl;
    
    // 模拟光线在双黑洞系统中的传播
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 10000;
    params.escape_radius = 100 * r_s;
    
    vector<RayTrajectory> trajectories;
    for (const auto& ray_data : rays) {
        RayTrajectory traj;
        Vec3 pos = ray_data.first;
        Vec3 dir = ray_data.second;
        
        // 简化的双黑洞光线追踪
        for (int step = 0; step < params.max_steps; ++step) {
            // 计算引力势梯度
            Vec3 potential = calculate_gravitational_potential(binary_system, pos);
            
            // 更新方向（简化方程）
            double dt = params.step_size;
            dir = dir - potential * dt;
            dir.normalize();
            
            // 更新位置
            pos = pos + dir * dt;
            
            // 添加轨迹点
            RayPoint point;
            point.position = pos;
            point.lambda = step * dt;
            point.direction = dir;
            traj.add_point(point);
            
            // 检查逃逸条件
            if (pos.norm() > params.escape_radius) {
                traj.type = RayType::ESCAPED;
                break;
            }
            
            // 检查捕获条件
            for (const auto& hole : binary_system) {
                if ((pos - hole.position).norm() < hole.radius_s * 1.5) {
                    traj.type = RayType::CAPTURED;
                    break;
                }
            }
            
            if (traj.type == RayType::CAPTURED) break;
        }
        
        if (traj.type == RayType::WEAK_DEFLECTION) {
            traj.type = RayType::STRONG_DEFLECTION; // 双黑洞系统中偏转通常较强
        }
        
        trajectories.push_back(traj);
    }
    
    // 统计结果
    int escaped_count = 0, captured_count = 0, deflected_count = 0;
    for (const auto& traj : trajectories) {
        switch (traj.type) {
            case RayType::ESCAPED: escaped_count++; break;
            case RayType::CAPTURED: captured_count++; break;
            default: deflected_count++; break;
        }
    }
    
    cout << "结果统计:" << endl;
    cout << "逃逸光线: " << escaped_count << endl;
    cout << "被捕获光线: " << captured_count << endl;
    cout << "偏转光线: " << deflected_count << endl;
    
    // 导出结果
    Utils::create_directory("output/advanced");
    ofstream results("output/advanced/binary_system_results.csv");
    results << "光线ID,轨迹类型,轨迹点数,最终距离\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        results << i << "," << (int)trajectories[i].type << "," 
                << trajectories[i].point_count() << "," << trajectories[i].get_points().back().position.norm() << "\n";
    }
    results.close();
    
    cout << "结果保存到 output/advanced/binary_system_results.csv" << endl;
    cout << endl;
}

// 示例2.2: 复杂螺旋轨迹
void example_2_2_spiral_trajectories() {
    cout << "=== 示例2.2: 螺旋轨迹演示 ===" << endl;
    
    BlackHole black_hole(1.989e30);
    
    // 创建高角动量的螺旋轨迹
    vector<pair<Vec3, Vec3>> spiral_rays;
    
    // 不同角动量的螺旋轨迹
    vector<double> angular_momenta = {0.8, 0.9, 1.0, 1.1, 1.2};
    
    for (double L : angular_momenta) {
        double r = 20.0;
        double v_tangential = sqrt(L / r); // 切向速度
        
        // 初始位置和速度
        Vec3 pos(r, 0, 0);
        Vec3 vel(0, v_tangential, 0);
        
        // 转换为方向向量
        Vec3 dir = vel;
        dir.normalize();
        
        spiral_rays.emplace_back(pos, dir);
    }
    
    cout << "计算 " << spiral_rays.size() << " 条螺旋轨迹..." << endl;
    
    // 模拟螺旋轨迹
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 20000;
    
    vector<RayTrajectory> trajectories;
    for (size_t i = 0; i < spiral_rays.size(); ++i) {
        RayTrajectory traj;
        Vec3 pos = spiral_rays[i].first;
        Vec3 dir = spiral_rays[i].second;
        
        double angular_momentum = angular_momenta[i];
        double r_initial = pos.norm();
        
        for (int step = 0; step < params.max_steps; ++step) {
            RayPoint point;
            point.position = pos;
            point.direction = dir;
            point.lambda = step * params.step_size;
            traj.add_point(point);
            
            // 计算到黑洞的距离
            double r = pos.norm();
            
            // 检查捕获条件
            if (r < black_hole.radius_s * 1.5) {
                traj.type = RayType::CAPTURED;
                break;
            }
            
            // 检查逃逸条件
            if (r > 100.0) {
                traj.type = RayType::ESCAPED;
                break;
            }
            
            // 螺旋运动的简化模拟
            double dr = -angular_momentum * angular_momentum / (r * r * r);
            double dtheta = angular_momentum / (r * r);
            
            // 更新位置（极坐标）
            double theta = atan2(pos.y(), pos.x());
            double r_new = r + dr * params.step_size;
            double theta_new = theta + dtheta * params.step_size;
            
            pos = Vec3(r_new * cos(theta_new), r_new * sin(theta_new), 0);
            
            // 计算新的方向
            Vec3 radial_dir = pos / r_new;
            Vec3 tangential_dir(-radial_dir.y(), radial_dir.x(), 0);
            dir = radial_dir * dr + tangential_dir * (r_new * dtheta);
            dir.normalize();
        }
        
        if (traj.type == RayType::WEAK_DEFLECTION) {
            traj.type = RayType::STRONG_DEFLECTION;
        }
        
        trajectories.push_back(traj);
    }
    
    // 分析螺旋轨迹特性
    cout << "螺旋轨迹分析:" << endl;
    for (size_t i = 0; i < trajectories.size(); ++i) {
        auto points = trajectories[i].get_points();
        if (points.size() > 1) {
            // 计算总旋转角度
            double total_angle = 0;
            for (size_t j = 1; j < points.size(); ++j) {
                double theta1 = atan2(points[j-1].position.y(), points[j-1].position.x());
                double theta2 = atan2(points[j].position.y(), points[j].position.x());
                total_angle += abs(theta2 - theta1);
            }
            
            cout << "角动量 " << angular_momenta[i] << ": 旋转角度=" 
                 << total_angle * 180 / M_PI << "°, 轨迹类型=" << (int)trajectories[i].type << endl;
        }
    }
    
    cout << endl;
}

// 示例2.3: 多焦点透镜效应
void example_2_3_multi_focus_lensing() {
    cout << "=== 示例2.3: 多焦点透镜效应 ===" << endl;
    
    // 创建多个黑洞形成的复杂透镜系统
    vector<BlackHole> lens_system;
    
    // 中央大黑洞
    BlackHole central_bh(5 * 1.989e30);
    central_bh.position = Vec3(0, 0, 0);
    lens_system.push_back(central_bh);
    
    // 周围小黑洞
    vector<Vec3> satellite_positions = {
        Vec3(50, 0, 0), Vec3(-50, 0, 0),
        Vec3(0, 50, 0), Vec3(0, -50, 0),
        Vec3(35, 35, 0), Vec3(-35, 35, 0),
        Vec3(35, -35, 0), Vec3(-35, -35, 0)
    };
    
    for (const auto& pos : satellite_positions) {
        BlackHole small_bh(0.5 * 1.989e30);
        small_bh.position = pos;
        lens_system.push_back(small_bh);
    }
    
    cout << "透镜系统包含 " << lens_system.size() << " 个黑洞" << endl;
    
    // 创建网格光线
    vector<pair<Vec3, Vec3>> grid_rays;
    int grid_size = 20;
    double grid_extent = 100.0;
    
    for (int i = 0; i < grid_size; ++i) {
        for (int j = 0; j < grid_size; ++j) {
            double x = -grid_extent + 2 * grid_extent * i / (grid_size - 1);
            double y = -grid_extent + 2 * grid_extent * j / (grid_size - 1);
            
            // 只有在透镜区域外的光线
            if (sqrt(x*x + y*y) > 80.0) {
                Vec3 pos(x, y, -50); // 从后方50单位处开始
                Vec3 dir(0, 0, 1);   // 向z正方向传播
                grid_rays.emplace_back(pos, dir);
            }
        }
    }
    
    cout << "计算 " << grid_rays.size() << " 条网格光线..." << endl;
    
    // 简化的多焦点透镜追踪
    vector<RayTrajectory> trajectories;
    
    for (const auto& ray_data : grid_rays) {
        RayTrajectory traj;
        Vec3 pos = ray_data.first;
        Vec3 dir = ray_data.second;
        
        // 追踪光线通过透镜系统
        for (int step = 0; step < 5000; ++step) {
            RayPoint point;
            point.position = pos;
            point.direction = dir;
            point.lambda = step * 1e-2;
            traj.add_point(point);
            
            // 计算总引力势
            Vec3 potential = calculate_gravitational_potential(lens_system, pos);
            
            // 更新方向
            dir = dir - potential * 1e-3;
            dir.normalize();
            
            // 更新位置
            pos = pos + dir * 1e-2;
            
            // 检查是否通过透镜系统
            if (abs(pos.z()) > 50) { // 通过了透镜平面
                break;
            }
        }
        
        trajectories.push_back(traj);
    }
    
    // 分析透镜效应
    cout << "多焦点透镜分析完成" << endl;
    
    // 保存透镜效应数据
    ofstream lensing_data("output/advanced/multi_focus_lensing.csv");
    lensing_data << "光线ID,初始位置X,初始位置Y,最终位置X,最终位置Y,偏转角\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        auto points = trajectories[i].get_points();
        if (points.size() > 1) {
            Vec3 initial_pos = points[0].position;
            Vec3 final_pos = points.back().position;
            
            // 计算偏转角
            Vec3 initial_dir = points[0].direction;
            Vec3 final_dir = points.back().direction;
            double deflection_angle = acos(initial_dir.dot(final_dir)) * 180 / M_PI;
            
            lensing_data << i << "," << initial_pos.x() << "," << initial_pos.y() << ","
                        << final_pos.x() << "," << final_pos.y() << "," << deflection_angle << "\n";
        }
    }
    lensing_data.close();
    
    cout << "透镜数据保存到 output/advanced/multi_focus_lensing.csv" << endl;
    cout << endl;
}

// 示例2.4: 轨道共振效应
void example_2_4_orbital_resonance() {
    cout << "=== 示例2.4: 轨道共振效应 ===" << endl;
    
    // 创建三个黑洞的共振系统
    BlackHole bh1(1.989e30), bh2(1.989e30), bh3(1.989e30);
    
    // 设置为1:2共振轨道
    double r1 = 30.0, r2 = 60.0; // 距离比例约1:2
    bh1.position = Vec3(r1, 0, 0);
    bh2.position = Vec3(-r1/2, r1 * sqrt(3)/2, 0); // 120度位置
    bh3.position = Vec3(-r2, 0, 0); // 外层黑洞
    
    vector<BlackHole> resonance_system = {bh1, bh2, bh3};
    
    cout << "共振系统配置:" << endl;
    cout << "黑洞1距离: " << r1 << endl;
    cout << "黑洞2距离: " << r1 << endl;
    cout << "黑洞3距离: " << r2 << " (约2倍)" << endl;
    
    // 测试不同角度入射的光线
    vector<pair<Vec3, Vec3>> test_rays;
    int num_angles = 24;
    double test_radius = 80.0;
    
    for (int i = 0; i < num_angles; ++i) {
        double angle = 2 * M_PI * i / num_angles;
        double x = test_radius * cos(angle);
        double y = test_radius * sin(angle);
        
        Vec3 pos(x, y, 0);
        Vec3 dir(-x, -y, 0); // 指向系统中心
        dir.normalize();
        
        test_rays.emplace_back(pos, dir);
    }
    
    cout << "测试 " << test_rays.size() << " 条共振光线..." << endl;
    
    // 模拟共振效应
    vector<RayTrajectory> trajectories;
    
    for (const auto& ray_data : test_rays) {
        RayTrajectory traj;
        Vec3 pos = ray_data.first;
        Vec3 dir = ray_data.second;
        
        // 添加轨道运动的动态效应
        for (int step = 0; step < 15000; ++step) {
            RayPoint point;
            point.position = pos;
            point.direction = dir;
            point.lambda = step * 1e-3;
            traj.add_point(point);
            
            // 计算黑洞系统的动态引力场
            Vec3 potential(0, 0, 0);
            double time = step * 1e-3;
            
            for (size_t i = 0; i < resonance_system.size(); ++i) {
                BlackHole hole = resonance_system[i];
                
                // 黑洞轨道运动（简化）
                if (i == 0 || i == 1) { // 内层黑洞，1倍角速度
                    double omega = 0.1;
                    double theta = omega * time;
                    Vec3 offset(r1 * cos(theta), r1 * sin(theta), 0);
                    if (i == 1) offset = Vec3(-r1 * cos(theta + M_PI/3), -r1 * sin(theta + M_PI/3), 0);
                    hole.position = offset;
                } else { // 外层黑洞，0.5倍角速度
                    double omega = 0.05;
                    double theta = omega * time;
                    hole.position = Vec3(-r2 * cos(theta), 0, 0);
                }
                
                Vec3 r = pos - hole.position;
                double r_mag = r.norm();
                if (r_mag > hole.radius_s) {
                    double phi = -hole.mass / r_mag;
                    potential += r * (phi / (r_mag * r_mag));
                }
            }
            
            // 更新方向
            dir = dir - potential * 1e-3;
            dir.normalize();
            
            // 更新位置
            pos = pos + dir * 1e-3;
            
            // 检查终止条件
            if (pos.norm() > 150.0) {
                traj.type = RayType::ESCAPED;
                break;
            }
            
            // 检查捕获
            for (const auto& hole : resonance_system) {
                if ((pos - hole.position).norm() < hole.radius_s * 2.0) {
                    traj.type = RayType::CAPTURED;
                    break;
                }
            }
            
            if (traj.type == RayType::CAPTURED) break;
        }
        
        if (traj.type == RayType::WEAK_DEFLECTION) {
            traj.type = RayType::STRONG_DEFLECTION;
        }
        
        trajectories.push_back(traj);
    }
    
    // 分析共振效应
    cout << "共振效应分析:" << endl;
    int escaped = 0, captured = 0, deflected = 0;
    for (const auto& traj : trajectories) {
        switch (traj.type) {
            case RayType::ESCAPED: escaped++; break;
            case RayType::CAPTURED: captured++; break;
            default: deflected++; break;
        }
    }
    
    cout << "逃逸光线: " << escaped << endl;
    cout << "被捕获光线: " << captured << endl;
    cout << "偏转光线: " << deflected << endl;
    
    // 保存共振数据
    ofstream resonance_data("output/advanced/orbital_resonance.csv");
    resonance_data << "角度,轨迹类型,偏转角,轨迹点数\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        double angle = 2 * M_PI * i / num_angles * 180 / M_PI;
        resonance_data << angle << "," << (int)trajectories[i].type << ","
                      << trajectories[i].max_deflection_angle << ","
                      << trajectories[i].point_count() << "\n";
    }
    resonance_data.close();
    
    cout << "共振数据保存到 output/advanced/orbital_resonance.csv" << endl;
    cout << endl;
}

// 主函数
int main() {
    cout << "进阶光线弯曲示例程序" << endl;
    cout << "===================" << endl;
    cout << endl;
    
    try {
        example_2_1_binary_system();
        example_2_2_spiral_trajectories();
        example_2_3_multi_focus_lensing();
        example_2_4_orbital_resonance();
        
        cout << "所有进阶示例运行完成！" << endl;
        cout << "请查看 output/advanced/ 目录中的输出文件" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}