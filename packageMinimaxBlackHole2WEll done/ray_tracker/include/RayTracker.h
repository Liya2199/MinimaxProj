#pragma once

#include <vector>
#include <array>
#include <memory>
#include <functional>
#include <Eigen/Dense>

namespace RayTracker {

// 向量类型定义
using Vec3 = Eigen::Vector3d;
using Vec4 = Eigen::Vector4d;

// 光线轨迹点
struct RayPoint {
    double lambda;           // 仿射参数
    Vec3 position;           // 位置 (x, y, z)
    Vec3 velocity;           // 速度/切向量
    double time;             // 坐标时间
    double affine_parameter; // 仿射参数
    
    RayPoint(double lambda = 0, const Vec3& pos = Vec3::Zero(), 
             const Vec3& vel = Vec3::Zero(), double time = 0)
        : lambda(lambda), position(pos), velocity(vel), time(time), affine_parameter(lambda) {}
};

// 光线类型枚举
enum class RayType {
    WEAK_DEFLECTION,    // 弱偏转
    STRONG_DEFLECTION,  // 强偏lection
    CAPTURED,          // 捕获
    ESCAPED            // 逃逸
};

// 光线轨迹结果
struct RayTrajectory {
    std::vector<RayPoint> points;    // 轨迹点序列
    RayType type;                    // 光线类型
    double total_distance;           // 总距离
    double max_deflection_angle;     // 最大偏转角
    double closest_approach;         // 最近接近距离
    double impact_parameter;         // 入射参数
    bool is_captured;               // 是否被捕获
    bool escaped;                   // 是否逃逸
    
    size_t point_count() const { return points.size(); }
    double duration() const { 
        return points.empty() ? 0 : points.back().lambda - points.front().lambda; 
    }
};

// 黑洞参数
struct BlackHole {
    double mass;           // 质量 (kg)
    double radius_s;       // 史瓦西半径 (m)
    double photon_sphere;  // 光子球半径 (m)
    double g_constant;     // 万有引力常数
    double c_light;        // 光速
    
    // 构造函数
    BlackHole(double mass = 8.54e36, double g = 6.67430e-11, double c = 299792458.0)
        : mass(mass), g_constant(g), c_light(c) {
        radius_s = 2.0 * g_constant * mass / (c_light * c_light);
        photon_sphere = 3.0 * g_constant * mass / (c_light * c_light);
    }
    
    // 计算度规张量分量
    double metric_gtt(double r) const;      // g_tt
    double metric_grr(double r) const;      // g_rr
    double metric_gthth(double r) const;    // g_θθ
    double metric_gphph(double r, double theta) const; // g_φφ
    
    // 计算克里斯托费尔符号
    double christoffel_rtt(double r) const;    // Γ^r_tt
    double christoffel_rrr(double r) const;    // Γ^r_rr
    double christoffel_rthth(double r) const;  // Γ^r_θθ
    double christoffel_rphph(double r, double theta) const; // Γ^r_φφ
    double christoffel_trt(double r) const;    // Γ^t_rt
    double christoffel_thrt(double r) const;   // Γ^θ_rθ
    double christoffel_thphph(double theta) const; // Γ^θ_φφ
    double christoffel_phrp(double r) const;   // Γ^φ_rφ
    double christoffel_phthph(double theta) const; // Γ^φ_θφ
    
    // 物理判据
    bool is_inside_horizon(double r) const { return r <= radius_s; }
    bool is_in_photon_sphere(double r) const { 
        return r >= photon_sphere * 0.9 && r <= photon_sphere * 1.1; 
    }
};

// 数值积分器类型
enum class IntegratorType {
    EULER,     // 欧拉法
    RK4,       // 四阶龙格-库塔
    LEAPFROG   // 跳蛙法
};

// 积分控制参数
struct IntegrationParams {
    double step_size;          // 步长 (d_lambda)
    double max_steps;          // 最大步数
    double escape_radius;      // 逃逸半径
    double convergence_tol;    // 收敛容差
    double min_step_size;      // 最小步长
    double max_step_size;      // 最大步长
    
    IntegrationParams() 
        : step_size(1e-3), max_steps(20000), escape_radius(100.0),
          convergence_tol(1e-8), min_step_size(1e-6), max_step_size(1.0) {}
};

// 数据压缩参数
struct CompressionParams {
    bool enable_compression;   // 启用压缩
    double spatial_tolerance;  // 空间容差
    double angular_tolerance;  // 角度容差
    size_t max_points;         // 最大点数
    double min_point_spacing;  // 最小点间距
    
    CompressionParams()
        : enable_compression(true), spatial_tolerance(1e-4),
          angular_tolerance(1e-3), max_points(5000), min_point_spacing(1e-3) {}
};

// 回调函数类型
using TrajectoryCallback = std::function<void(const RayPoint&)>;
using RayTypeCallback = std::function<void(RayType, const RayTrajectory&)>;

// 主要的光线跟踪器类
class RayTracker {
private:
    BlackHole black_hole_;
    IntegrationParams int_params_;
    CompressionParams comp_params_;
    IntegratorType integrator_type_;
    
public:
    // 构造函数
    explicit RayTracker(const BlackHole& bh = BlackHole()) 
        : black_hole_(bh), integrator_type_(IntegratorType::RK4) {}
    
    // 设置参数
    void set_integration_params(const IntegrationParams& params) { int_params_ = params; }
    void set_compression_params(const CompressionParams& params) { comp_params_ = params; }
    void set_integrator_type(IntegratorType type) { integrator_type_ = type; }
    
    // 主要跟踪函数
    RayTrajectory trace_ray(const Vec3& initial_position, const Vec3& initial_direction,
                          const TrajectoryCallback& point_callback = nullptr,
                          const RayTypeCallback& type_callback = nullptr);
    
    // 批量光线跟踪
    std::vector<RayTrajectory> trace_rays_batch(
        const std::vector<std::pair<Vec3, Vec3>>& ray_data,
        const TrajectoryCallback& point_callback = nullptr,
        const RayTypeCallback& type_callback = nullptr);
    
    // 分析光线类型
    RayType classify_ray_type(double impact_parameter, double closest_approach) const;
    
    // 计算偏转角
    double calculate_deflection_angle(const std::vector<RayPoint>& points) const;
    
    // 数据压缩
    std::vector<RayPoint> compress_trajectory(const std::vector<RayPoint>& points) const;
    
    // 可视化数据导出
    void export_to_vtk(const std::string& filename, const RayTrajectory& trajectory) const;
    void export_to_csv(const std::string& filename, const RayTrajectory& trajectory) const;
    void export_trajectories_to_json(const std::string& filename, 
                                   const std::vector<RayTrajectory>& trajectories) const;
    
    // 统计信息
    void print_statistics(const std::vector<RayTrajectory>& trajectories) const;
    
private:
    // 内部计算函数
    Vec4 compute_acceleration(double lambda, const Vec4& state, const BlackHole& bh) const;
    RayPoint euler_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
    RayPoint rk4_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
    RayPoint leapfrog_step(const RayPoint& current, double step_size, const BlackHole& bh) const;
    
    // 自适应步长控制
    double adapt_step_size(double current_step, const RayPoint& current, const RayPoint& next) const;
    
    // 轨迹分析
    void analyze_trajectory(RayTrajectory& trajectory) const;
    
    // 检查终止条件
    bool should_terminate(const RayPoint& current) const;
    
    // 计算入射参数
    double calculate_impact_parameter(const Vec3& initial_pos, const Vec3& initial_dir) const;
    
    // 计算最近接近距离
    double calculate_closest_approach(const std::vector<RayPoint>& points) const;
};

// 可视化辅助函数
namespace Visualization {
    // 生成轨迹网格数据
    std::vector<Vec3> generate_trajectory_mesh(const RayTrajectory& trajectory, int resolution = 10);
    
    // 生成引力透镜可视化数据
    std::vector<Vec3> generate_lensing_grid(double size, int resolution = 50);
    
    // 生成黑洞阴影数据
    std::vector<Vec3> generate_black_hole_shadow(const BlackHole& bh, int resolution = 100);
}

// 工具函数
namespace Utils {
    // 角度转换
    constexpr double degrees_to_radians(double degrees) { return degrees * M_PI / 180.0; }
    constexpr double radians_to_degrees(double radians) { return radians * 180.0 / M_PI; }
    
    // 向量操作
    double normalize_angle(double angle);
    Vec3 normalize_vector(const Vec3& v);
    
    // 球坐标转换
    void cartesian_to_spherical(const Vec3& cartesian, double& r, double& theta, double& phi);
    Vec3 spherical_to_cartesian(double r, double theta, double phi);
    
    // 数值稳定化
    double safe_division(double a, double b, double default_value = 0.0);
    
    // 文件操作
    bool create_directory(const std::string& path);
    std::string get_file_extension(const std::string& filename);
}

} // namespace RayTracker