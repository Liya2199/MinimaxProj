#include "RayTracker.h"
#include <cmath>
#include <vector>

namespace RayTracker {
namespace Visualization {

std::vector<Vec3> generate_trajectory_mesh(const RayTrajectory& trajectory, int resolution) {
    std::vector<Vec3> mesh;
    
    if (trajectory.points.size() < 2) {
        return mesh;
    }
    
    // 生成轨迹管状网格
    for (size_t i = 0; i < trajectory.points.size() - 1; ++i) {
        Vec3 p1 = trajectory.points[i].position;
        Vec3 p2 = trajectory.points[i + 1].position;
        Vec3 direction = (p2 - p1).normalized();
        
        // 计算法向量
        Vec3 normal;
        if (std::abs(direction.z()) < 0.9) {
            normal = Vec3::UnitZ().cross(direction).normalized();
        } else {
            normal = Vec3::UnitX().cross(direction).normalized();
        }
        
        Vec3 binormal = direction.cross(normal);
        
        // 生成圆周上的点
        for (int j = 0; j < resolution; ++j) {
            double angle = 2.0 * M_PI * j / resolution;
            Vec3 offset = std::cos(angle) * normal + std::sin(angle) * binormal;
            
            // 添加顶点对
            mesh.push_back(p1 + 0.01 * offset); // 0.01是管道半径
            mesh.push_back(p2 + 0.01 * offset);
        }
    }
    
    return mesh;
}

std::vector<Vec3> generate_lensing_grid(double size, int resolution) {
    std::vector<Vec3> grid;
    
    double step = 2.0 * size / (resolution - 1);
    
    // 生成XY平面网格
    for (int i = 0; i < resolution; ++i) {
        for (int j = 0; j < resolution; ++j) {
            double x = -size + i * step;
            double y = -size + j * step;
            
            // 计算引力透镜效应造成的扭曲
            double r = std::sqrt(x * x + y * y);
            double deflection = 0.0;
            
            // 简化的引力透镜模型
            if (r > 0.1) { // 避免奇点
                deflection = 1.0 / r; // 简化的偏转公式
                double factor = deflection * 0.1; // 调整因子
                double angle = std::atan2(y, x);
                
                double new_r = r + factor;
                double new_x = new_r * std::cos(angle);
                double new_y = new_r * std::sin(angle);
                
                grid.push_back(Vec3(new_x, new_y, 0));
            } else {
                grid.push_back(Vec3(x, y, 0));
            }
        }
    }
    
    return grid;
}

std::vector<Vec3> generate_black_hole_shadow(const BlackHole& bh, int resolution) {
    std::vector<Vec3> shadow;
    
    // 生成黑洞阴影的边界
    double shadow_radius = bh.photon_sphere * 1.5; // 阴影半径大约是光子球的1.5倍
    
    for (int i = 0; i < resolution; ++i) {
        double angle = 2.0 * M_PI * i / resolution;
        double x = shadow_radius * std::cos(angle);
        double y = shadow_radius * std::sin(angle);
        
        shadow.push_back(Vec3(x, y, 0));
    }
    
    // 添加内部点以形成填充的阴影
    for (int i = 0; i < resolution / 2; ++i) {
        double r = shadow_radius * i / (resolution / 2);
        for (int j = 0; j < resolution; ++j) {
            double angle = 2.0 * M_PI * j / resolution;
            double x = r * std::cos(angle);
            double y = r * std::sin(angle);
            
            shadow.push_back(Vec3(x, y, -0.1)); // 稍微向下偏移以避免Z冲突
        }
    }
    
    return shadow;
}

} // namespace Visualization

namespace Utils {

double normalize_angle(double angle) {
    while (angle > M_PI) angle -= 2.0 * M_PI;
    while (angle < -M_PI) angle += 2.0 * M_PI;
    return angle;
}

Vec3 normalize_vector(const Vec3& v) {
    double norm = v.norm();
    if (norm > 0) {
        return v / norm;
    }
    return v;
}

void cartesian_to_spherical(const Vec3& cartesian, double& r, double& theta, double& phi) {
    r = cartesian.norm();
    theta = std::acos(cartesian.z() / r);
    phi = std::atan2(cartesian.y(), cartesian.x());
}

Vec3 spherical_to_cartesian(double r, double theta, double phi) {
    double sin_theta = std::sin(theta);
    return Vec3(
        r * sin_theta * std::cos(phi),
        r * sin_theta * std::sin(phi),
        r * std::cos(theta)
    );
}

double safe_division(double a, double b, double default_value) {
    if (std::abs(b) < 1e-15) {
        return default_value;
    }
    return a / b;
}

bool create_directory(const std::string& path) {
    try {
        return std::filesystem::create_directories(path);
    } catch (const std::exception& e) {
        std::cerr << "创建目录失败: " << e.what() << std::endl;
        return false;
    }
}

std::string get_file_extension(const std::string& filename) {
    size_t pos = filename.find_last_of('.');
    if (pos != std::string::npos) {
        return filename.substr(pos + 1);
    }
    return "";
}

} // namespace Utils

} // namespace RayTracker