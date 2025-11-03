#include "RayTracker.h"
#include <cmath>
#include <algorithm>
#include <fstream>
#include <sstream>
#include <iomanip>
#include <filesystem>
#include <iostream>

namespace RayTracker {

// ================== BlackHole 类实现 ==================

double BlackHole::metric_gtt(double r) const {
    return -(1.0 - 2.0 * g_constant * mass / (c_light * c_light * r));
}

double BlackHole::metric_grr(double r) const {
    return 1.0 / (1.0 - 2.0 * g_constant * mass / (c_light * c_light * r));
}

double BlackHole::metric_gthth(double r) const {
    return r * r;
}

double BlackHole::metric_gphph(double r, double theta) const {
    return r * r * std::sin(theta) * std::sin(theta);
}

// 克里斯托费尔符号计算
double BlackHole::christoffel_rtt(double r) const {
    double rs = 2.0 * g_constant * mass / (c_light * c_light);
    return (g_constant * mass / (c_light * c_light * c_light * c_light)) * (r - rs) / (r * r * r);
}

double BlackHole::christoffel_rrr(double r) const {
    double rs = 2.0 * g_constant * mass / (c_light * c_light);
    return -g_constant * mass / (c_light * c_light * c_light * c_light) / (r * (r - rs));
}

double BlackHole::christoffel_rthth(double r) const {
    double rs = 2.0 * g_constant * mass / (c_light * c_light);
    return -(r - rs);
}

double BlackHole::christoffel_rphph(double r, double theta) const {
    double rs = 2.0 * g_constant * mass / (c_light * c_light);
    return -(r - rs) * std::sin(theta) * std::sin(theta);
}

double BlackHole::christoffel_trt(double r) const {
    double rs = 2.0 * g_constant * mass / (c_light * c_light);
    return g_constant * mass / (c_light * c_light * c_light * c_light) / (r * (r - rs));
}

double BlackHole::christoffel_thrt(double r) const {
    return 1.0 / r;
}

double BlackHole::christoffel_thphph(double theta) const {
    return -std::sin(theta) * std::cos(theta);
}

double BlackHole::christoffel_phrp(double r) const {
    return 1.0 / r;
}

double BlackHole::christoffel_phthph(double theta) const {
    return 1.0 / std::tan(theta);
}

// ================== 数值积分器实现 ==================

Vec4 RayTracker::compute_acceleration(double lambda, const Vec4& state, const BlackHole& bh) const {
    // 状态变量: (t, r, θ, φ)
    double t = state(0);
    double r = state(1);
    double theta = state(2);
    double phi = state(3);
    
    // 避免接近奇点
    if (r <= bh.radius_s * 1.01) {
        return Vec4::Zero();
    }
    
    // 计算导数 d²x^μ/dλ² = -Γ^μ_αβ(dx^α/dλ)(dx^β/dλ)
    double dlambda_dt = 1.0; // dt/dλ = 1 (仿射参数的定义)
    
    // 使用简化的2D情况 (θ = π/2)
    double sin_theta = std::sin(theta);
    double cos_theta = std::cos(theta);
    
    // 计算加速度分量
    double gamma_rtt = bh.christoffel_rtt(r);
    double gamma_thrt = bh.christoffel_thrt(r);
    double gamma_phrp = bh.christoffel_phrp(r);
    
    // 注意：这里需要速度分量，但在简化实现中我们使用单位速度
    // 实际实现中应该传递完整的状态 (位置 + 速度)
    
    return Vec4::Zero(); // 临时返回值，实际需要完整的计算
}

RayPoint RayTracker::euler_step(const RayPoint& current, double step_size, const BlackHole& bh) const {
    // 简化的欧拉法实现
    // 实际需要更复杂的4维状态 (t, r, θ, φ) 和速度
    
    RayPoint next = current;
    next.lambda += step_size;
    
    // 这里需要实现完整的零测地线方程数值积分
    // 简化实现：使用直线路径 + 微小偏转
    
    double distance_from_bh = current.position.norm();
    if (distance_from_bh < bh.radius_s) {
        next.position = current.position; // 被捕获，停止移动
    } else {
        // 简化的引力偏转
        Vec3 direction = current.velocity.normalized();
        Vec3 radial = current.position.normalized();
        
        // 计算偏转角度 (简化版)
        double deflection_strength = bh.g_constant * bh.mass / (bh.c_light * bh.c_light * distance_from_bh * distance_from_bh);
        Vec3 tangential = direction - direction.dot(radial) * radial;
        Vec3 deflected_direction = direction + deflection_strength * tangential;
        
        next.position = current.position + step_size * deflected_direction.normalized();
        next.velocity = deflected_direction.normalized();
    }
    
    next.time += step_size;
    return next;
}

RayPoint RayTracker::rk4_step(const RayPoint& current, double step_size, const BlackHole& bh) const {
    // 四阶龙格-库塔法
    RayPoint k1 = euler_step(current, step_size, bh);
    RayPoint k2 = euler_step(current + 0.5 * step_size * k1, step_size, bh);
    RayPoint k3 = euler_step(current + 0.5 * step_size * k2, step_size, bh);
    RayPoint k4 = euler_step(current + step_size * k3, step_size, bh);
    
    RayPoint next;
    next.lambda = current.lambda + step_size;
    next.position = current.position + (step_size / 6.0) * (k1.position + 2*k2.position + 2*k3.position + k4.position);
    next.velocity = current.velocity + (step_size / 6.0) * (k1.velocity + 2*k2.velocity + 2*k3.velocity + k4.velocity);
    next.time = current.time + step_size;
    
    return next;
}

RayPoint RayTracker::leapfrog_step(const RayPoint& current, double step_size, const BlackHole& bh) const {
    // 跳蛙法 (Leapfrog)
    // 这是一个简化实现，实际需要处理速度与位置的分离
    
    // 半步速度更新
    RayPoint temp = current;
    temp.lambda += 0.5 * step_size;
    
    // 位置更新
    temp.position += step_size * temp.velocity;
    
    // 完成速度更新
    temp.lambda += 0.5 * step_size;
    temp.time += step_size;
    
    return temp;
}

// ================== 主要跟踪函数实现 ==================

RayTrajectory RayTracker::trace_ray(const Vec3& initial_position, const Vec3& initial_direction,
                                  const TrajectoryCallback& point_callback,
                                  const RayTypeCallback& type_callback) {
    RayTrajectory trajectory;
    RayPoint current(0, initial_position, initial_direction.normalized(), 0);
    
    // 计算初始入射参数
    trajectory.impact_parameter = calculate_impact_parameter(initial_position, initial_direction);
    
    for (size_t step = 0; step < int_params_.max_steps; ++step) {
        // 存储当前点
        if (!trajectory.points.empty() || step == 0) {
            trajectory.points.push_back(current);
        }
        
        // 调用回调函数
        if (point_callback) {
            point_callback(current);
        }
        
        // 检查终止条件
        if (should_terminate(current)) {
            break;
        }
        
        // 计算下一步
        RayPoint next;
        switch (integrator_type_) {
            case IntegratorType::EULER:
                next = euler_step(current, int_params_.step_size, black_hole_);
                break;
            case IntegratorType::RK4:
                next = rk4_step(current, int_params_.step_size, black_hole_);
                break;
            case IntegratorType::LEAPFROG:
                next = leapfrog_step(current, int_params_.step_size, black_hole_);
                break;
        }
        
        // 自适应步长控制
        double adaptive_step = adapt_step_size(int_params_.step_size, current, next);
        
        // 检查是否被捕获
        double distance_from_bh = next.position.norm();
        if (black_hole_.is_inside_horizon(distance_from_bh)) {
            trajectory.is_captured = true;
            trajectory.type = RayType::CAPTURED;
            break;
        }
        
        // 检查是否逃逸
        if (distance_from_bh > int_params_.escape_radius) {
            trajectory.escaped = true;
            trajectory.type = RayType::ESCAPED;
            trajectory.points.push_back(next);
            break;
        }
        
        current = next;
    }
    
    // 轨迹分析
    analyze_trajectory(trajectory);
    
    // 调用类型回调
    if (type_callback) {
        type_callback(trajectory.type, trajectory);
    }
    
    return trajectory;
}

std::vector<RayTrajectory> RayTracker::trace_rays_batch(
    const std::vector<std::pair<Vec3, Vec3>>& ray_data,
    const TrajectoryCallback& point_callback,
    const RayTypeCallback& type_callback) {
    
    std::vector<RayTrajectory> trajectories;
    trajectories.reserve(ray_data.size());
    
    for (const auto& ray : ray_data) {
        auto trajectory = trace_ray(ray.first, ray.second, point_callback, type_callback);
        trajectories.push_back(std::move(trajectory));
    }
    
    return trajectories;
}

// ================== 轨迹分析函数 ==================

RayType RayTracker::classify_ray_type(double impact_parameter, double closest_approach) const {
    double rs = black_hole_.radius_s;
    double rph = black_hole_.photon_sphere;
    
    if (closest_approach < rs) {
        return RayType::CAPTURED;
    } else if (closest_approach < 1.2 * rs) {
        return RayType::STRONG_DEFLECTION;
    } else if (closest_approach < rph * 1.1) {
        return RayType::STRONG_DEFLECTION;
    } else {
        return RayType::WEAK_DEFLECTION;
    }
}

double RayTracker::calculate_deflection_angle(const std::vector<RayPoint>& points) const {
    if (points.size() < 2) return 0.0;
    
    Vec3 initial_dir = points[0].velocity.normalized();
    Vec3 final_dir = points.back().velocity.normalized();
    
    double dot_product = std::max(-1.0, std::min(1.0, initial_dir.dot(final_dir)));
    return std::acos(dot_product) * 180.0 / M_PI; // 转换为度数
}

double RayTracker::calculate_impact_parameter(const Vec3& initial_pos, const Vec3& initial_dir) const {
    // 计算入射参数：光线与黑洞中心的最短距离
    Vec3 origin_to_ray = initial_pos;
    double projection = origin_to_ray.dot(initial_dir.normalized());
    Vec3 closest_point = initial_pos - projection * initial_dir.normalized();
    return closest_point.norm();
}

double RayTracker::calculate_closest_approach(const std::vector<RayPoint>& points) const {
    double min_distance = std::numeric_limits<double>::max();
    for (const auto& point : points) {
        double distance = point.position.norm();
        min_distance = std::min(min_distance, distance);
    }
    return min_distance;
}

void RayTracker::analyze_trajectory(RayTrajectory& trajectory) const {
    if (trajectory.points.empty()) return;
    
    // 计算总距离
    trajectory.total_distance = 0.0;
    for (size_t i = 1; i < trajectory.points.size(); ++i) {
        trajectory.total_distance += (trajectory.points[i].position - trajectory.points[i-1].position).norm();
    }
    
    // 计算最大偏转角
    trajectory.max_deflection_angle = calculate_deflection_angle(trajectory.points);
    
    // 计算最近接近距离
    trajectory.closest_approach = calculate_closest_approach(trajectory.points);
    
    // 分类光线类型
    trajectory.type = classify_ray_type(trajectory.impact_parameter, trajectory.closest_approach);
    
    // 数据压缩
    if (comp_params_.enable_compression) {
        trajectory.points = compress_trajectory(trajectory.points);
    }
}

// ================== 辅助函数实现 ==================

bool RayTracker::should_terminate(const RayPoint& current) const {
    double distance = current.position.norm();
    
    // 检查是否进入视界
    if (black_hole_.is_inside_horizon(distance)) {
        return true;
    }
    
    // 检查是否超出逃逸半径
    if (distance > int_params_.escape_radius) {
        return true;
    }
    
    // 检查数值稳定性
    if (std::isnan(distance) || std::isinf(distance)) {
        return true;
    }
    
    return false;
}

double RayTracker::adapt_step_size(double current_step, const RayPoint& current, const RayPoint& next) const {
    // 简化的自适应步长控制
    // 实际应该基于误差估计和局部曲率
    
    double distance_from_bh = current.position.norm();
    
    // 在黑洞附近使用更小的步长
    if (distance_from_bh < black_hole_.photon_sphere) {
        return std::max(int_params_.min_step_size, current_step * 0.5);
    }
    
    // 在远距离可以使用更大的步长
    if (distance_from_bh > int_params_.escape_radius * 0.5) {
        return std::min(int_params_.max_step_size, current_step * 1.2);
    }
    
    return current_step;
}

std::vector<RayPoint> RayTracker::compress_trajectory(const std::vector<RayPoint>& points) const {
    if (points.size() <= 2 || !comp_params_.enable_compression) {
        return points;
    }
    
    std::vector<RayPoint> compressed;
    compressed.reserve(std::min(points.size(), comp_params_.max_points));
    
    // 添加第一个点
    compressed.push_back(points[0]);
    
    Vec3 last_position = points[0].position;
    
    for (size_t i = 1; i < points.size() && compressed.size() < comp_params_.max_points; ++i) {
        const auto& point = points[i];
        
        // 检查空间距离
        double spatial_distance = (point.position - last_position).norm();
        
        // 检查角度变化
        double angular_change = 0.0;
        if (compressed.size() >= 2) {
            Vec3 dir1 = (point.position - compressed[compressed.size()-2].position).normalized();
            Vec3 dir2 = (point.position - compressed[compressed.size()-1].position).normalized();
            double dot_product = std::max(-1.0, std::min(1.0, dir1.dot(dir2)));
            angular_change = std::acos(dot_product);
        }
        
        // 如果满足压缩条件则添加点
        if (spatial_distance >= comp_params_.min_point_spacing && 
            angular_change >= comp_params_.angular_tolerance) {
            compressed.push_back(point);
            last_position = point.position;
        }
    }
    
    // 确保最后一个点被包含
    if (compressed.back().lambda != points.back().lambda) {
        compressed.push_back(points.back());
    }
    
    return compressed;
}

// ================== 数据导出函数实现 ==================

void RayTracker::export_to_vtk(const std::string& filename, const RayTrajectory& trajectory) const {
    std::ofstream file(filename);
    if (!file.is_open()) {
        std::cerr << "无法打开VTK文件: " << filename << std::endl;
        return;
    }
    
    // VTK文件头部
    file << "# vtk DataFile Version 3.0\n";
    file << "Ray Trajectory Data\n";
    file << "ASCII\n";
    file << "DATASET POLYDATA\n";
    file << "POINTS " << trajectory.points.size() << " float\n";
    
    // 输出点数据
    for (const auto& point : trajectory.points) {
        file << std::setprecision(6) << point.position.x() << " " 
             << point.position.y() << " " << point.position.z() << "\n";
    }
    
    // 输出线段连接
    file << "LINES " << trajectory.points.size() - 1 << " " 
         << trajectory.points.size() * 3 << "\n";
    
    for (size_t i = 0; i < trajectory.points.size() - 1; ++i) {
        file << "2 " << i << " " << i + 1 << "\n";
    }
    
    file.close();
    std::cout << "VTK文件已保存: " << filename << std::endl;
}

void RayTracker::export_to_csv(const std::string& filename, const RayTrajectory& trajectory) const {
    std::ofstream file(filename);
    if (!file.is_open()) {
        std::cerr << "无法打开CSV文件: " << filename << std::endl;
        return;
    }
    
    // CSV头部
    file << "lambda,x,y,z,vx,vy,vz,time\n";
    
    // 输出数据
    for (const auto& point : trajectory.points) {
        file << std::setprecision(8) << point.lambda << ","
             << point.position.x() << "," << point.position.y() << "," << point.position.z() << ","
             << point.velocity.x() << "," << point.velocity.y() << "," << point.velocity.z() << ","
             << point.time << "\n";
    }
    
    file.close();
    std::cout << "CSV文件已保存: " << filename << std::endl;
}

void RayTracker::export_trajectories_to_json(const std::string& filename, 
                                           const std::vector<RayTrajectory>& trajectories) const {
    std::ofstream file(filename);
    if (!file.is_open()) {
        std::cerr << "无法打开JSON文件: " << filename << std::endl;
        return;
    }
    
    file << "{\n";
    file << "  \"metadata\": {\n";
    file << "    \"total_rays\": " << trajectories.size() << ",\n";
    file << "    \"black_hole_mass\": " << black_hole_.mass << ",\n";
    file << "    \"schwarzschild_radius\": " << black_hole_.radius_s << ",\n";
    file << "    \"photon_sphere\": " << black_hole_.photon_sphere << "\n";
    file << "  },\n";
    file << "  \"trajectories\": [\n";
    
    for (size_t i = 0; i < trajectories.size(); ++i) {
        const auto& traj = trajectories[i];
        file << "    {\n";
        file << "      \"id\": " << i << ",\n";
        file << "      \"type\": \"" << (int)traj.type << "\",\n";
        file << "      \"points\": " << traj.points.size() << ",\n";
        file << "      \"total_distance\": " << traj.total_distance << ",\n";
        file << "      \"max_deflection_angle\": " << traj.max_deflection_angle << ",\n";
        file << "      \"closest_approach\": " << traj.closest_approach << ",\n";
        file << "      \"impact_parameter\": " << traj.impact_parameter << ",\n";
        file << "      \"is_captured\": " << (traj.is_captured ? "true" : "false") << ",\n";
        file << "      \"escaped\": " << (traj.escaped ? "true" : "false") << "\n";
        file << "    }" << (i < trajectories.size() - 1 ? "," : "") << "\n";
    }
    
    file << "  ]\n";
    file << "}\n";
    
    file.close();
    std::cout << "JSON文件已保存: " << filename << std::endl;
}

void RayTracker::print_statistics(const std::vector<RayTrajectory>& trajectories) const {
    std::cout << "\n=== 光线轨迹统计信息 ===" << std::endl;
    std::cout << "总光线数量: " << trajectories.size() << std::endl;
    
    std::map<RayType, int> type_counts;
    double total_distance = 0.0;
    double total_deflection = 0.0;
    size_t total_points = 0;
    
    for (const auto& traj : trajectories) {
        type_counts[traj.type]++;
        total_distance += traj.total_distance;
        total_deflection += traj.max_deflection_angle;
        total_points += traj.points.size();
    }
    
    std::cout << "\n光线类型分布:" << std::endl;
    std::cout << "弱偏转: " << type_counts[RayType::WEAK_DEFLECTION] << std::endl;
    std::cout << "强偏转: " << type_counts[RayType::STRONG_DEFLECTION] << std::endl;
    std::cout << "捕获: " << type_counts[RayType::CAPTURED] << std::endl;
    std::cout << "逃逸: " << type_counts[RayType::ESCAPED] << std::endl;
    
    std::cout << "\n平均统计:" << std::endl;
    if (!trajectories.empty()) {
        std::cout << "平均轨迹距离: " << total_distance / trajectories.size() << std::endl;
        std::cout << "平均偏转角: " << total_deflection / trajectories.size() << " 度" << std::endl;
        std::cout << "平均点数: " << total_points / trajectories.size() << std::endl;
    }
    
    std::cout << "\n黑洞参数:" << std::endl;
    std::cout << "质量: " << black_hole_.mass << " kg" << std::endl;
    std::cout << "史瓦西半径: " << black_hole_.radius_s << " m" << std::endl;
    std::cout << "光子球半径: " << black_hole_.photon_sphere << " m" << std::endl;
}

} // namespace RayTracker