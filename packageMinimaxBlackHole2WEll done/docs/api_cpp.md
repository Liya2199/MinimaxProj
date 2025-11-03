# C++ API 参考手册

本手册详细介绍了黑洞模拟系统C++版本的所有类和函数。

## 📋 目录

- [核心类](#核心类)
- [光线追踪引擎](#光线追踪引擎)
- [数值积分器](#数值积分器)
- [数据导出](#数据导出)
- [工具函数](#工具函数)
- [示例代码](#示例代码)

## 核心类

### BlackHole

黑洞物理模型类。

```cpp
namespace BlackHoleTracer {

class BlackHole {
public:
    // 构造函数
    explicit BlackHole(double mass);
    
    // 访问器
    double get_mass() const;
    double get_schwarzschild_radius() const;
    double get_photon_sphere_radius() const;
    
    // 计算函数
    double calculate_hawking_temperature() const;
    double calculate_evaporation_time() const;
    double calculate_isco_radius() const;
    
private:
    double mass_;
    double schwarzschild_radius_;
    double photon_sphere_radius_;
};

} // namespace BlackHoleTracer
```

#### 构造函数

```cpp
/**
 * @brief 构造函数
 * @param mass 黑洞质量 (几何单位)
 * 
 * 初始化黑洞对象并计算相关参数。
 * 质量单位为几何单位 (G = c = 1)。
 */
explicit BlackHole(double mass);
```

#### 公共方法

```cpp
/**
 * @brief 获取黑洞质量
 * @return 黑洞质量 (几何单位)
 */
double get_mass() const;

/**
 * @brief 获取史瓦西半径
 * @return 史瓦西半径 (几何单位)
 * 
 * 计算公式: r_s = 2M
 */
double get_schwarzschild_radius() const;

/**
 * @brief 获取光子球半径
 * @return 光子球半径 (几何单位)
 * 
 * 计算公式: r_ph = 3M
 */
double get_photon_sphere_radius() const;

/**
 * @brief 计算霍金温度
 * @return 霍金温度 (几何单位)
 * 
 * 计算公式: T = 1/(8πM)
 */
double calculate_hawking_temperature() const;

/**
 * @brief 计算蒸发时间
 * @return 蒸发时间 (几何单位)
 * 
 * 计算公式: t_evap ≈ 5120πM³
 */
double calculate_evaporation_time() const;

/**
 * @brief 计算最内稳定圆轨道半径
 * @return ISCO半径 (几何单位)
 * 
 * 对于无自旋黑洞: r_isco = 6M
 */
double calculate_isco_radius() const;
```

## 光线追踪引擎

### RayTracker

主要的光线追踪引擎类。

```cpp
namespace BlackHoleTracer {

class RayTracker {
public:
    // 构造函数
    explicit RayTracker(const BlackHole& black_hole);
    
    // 参数设置
    void set_integration_params(const IntegrationParams& params);
    void set_step_size(double step_size);
    void set_max_steps(int max_steps);
    void set_escape_radius(double escape_radius);
    
    // 单光线追踪
    RayTrajectory trace_ray(const Vec3& initial_position, 
                           const Vec3& initial_direction);
    
    // 批量追踪
    std::vector<RayTrajectory> trace_rays_batch(
        const std::vector<std::pair<Vec3, Vec3>>& ray_data);
    
    // 并行批量追踪
    std::vector<RayTrajectory> trace_rays_parallel(
        const std::vector<std::pair<Vec3, Vec3>>& ray_data,
        int num_threads = -1);
    
    // 导出功能
    void export_to_vtk(const std::string& filename, 
                      const RayTrajectory& trajectory);
    void export_to_csv(const std::string& filename, 
                      const RayTrajectory& trajectory);
    void export_to_json(const std::string& filename, 
                       const std::vector<RayTrajectory>& trajectories);
    
    // 统计信息
    void print_statistics(const std::vector<RayTrajectory>& trajectories);
    RayStatistics calculate_statistics(const RayTrajectory& trajectory);
    
private:
    BlackHole black_hole_;
    IntegrationParams params_;
    
    // 内部计算方法
    Vec3 calculate_acceleration(const Vec3& position, const Vec3& direction);
    bool should_terminate(const Vec3& position);
    RayType classify_ray(const RayTrajectory& trajectory);
    double calculate_deflection_angle(const Vec3& initial_direction, 
                                     const Vec3& final_direction);
    
    // 数值积分方法
    std::tuple<Vec3, Vec3, double> rk4_step(const Vec3& position, 
                                           const Vec3& direction, 
                                           double lambda);
    std::tuple<Vec3, Vec3, double> euler_step(const Vec3& position, 
                                            const Vec3& direction, 
                                            double lambda);
    std::tuple<Vec3, Vec3, double> leapfrog_step(const Vec3& position,
                                               const Vec3& direction,
                                               double lambda,
                                               Vec3& previous_acceleration);
};

} // namespace BlackHoleTracer
```

#### 构造函数

```cpp
/**
 * @brief 构造函数
 * @param black_hole 黑洞对象
 * 
 * 初始化光线追踪器，关联黑洞模型。
 */
explicit RayTracker(const BlackHole& black_hole);
```

#### 参数设置

```cpp
/**
 * @brief 设置积分参数
 * @param params 积分参数结构体
 * 
 * 设置步长、最大步数、逃逸半径等参数。
 */
void set_integration_params(const IntegrationParams& params);

/**
 * @brief 设置步长
 * @param step_size 数值积分步长
 * 
 * 步长过小会增加计算时间，过大会影响精度。
 * 推荐范围: 1e-4 到 1e-2。
 */
void set_step_size(double step_size);

/**
 * @brief 设置最大步数
 * @param max_steps 最大积分步数
 * 
 * 防止无限循环。
 * 推荐值: 10000 到 100000。
 */
void set_max_steps(int max_steps);

/**
 * @brief 设置逃逸半径
 * @param escape_radius 逃逸半径
 * 
 * 当光线距离超过此半径时认为已逃逸。
 * 推荐值: 20 到 100 (几何单位)。
 */
void set_escape_radius(double escape_radius);
```

#### 单光线追踪

```cpp
/**
 * @brief 追踪单条光线轨迹
 * @param initial_position 初始位置
 * @param initial_direction 初始方向 (单位向量)
 * @return 轨迹数据结构
 * 
 * 使用设定的数值积分方法追踪光线在黑洞引力场中的轨迹。
 */
RayTrajectory trace_ray(const Vec3& initial_position, 
                       const Vec3& initial_direction);
```

#### 批量追踪

```cpp
/**
 * @brief 批量追踪多条光线
 * @param ray_data 光线数据向量，每个元素为(位置，方向)对
 * @return 轨迹数据向量
 * 
 * 并行处理多条光线的轨迹追踪。
 */
std::vector<RayTrajectory> trace_rays_batch(
    const std::vector<std::pair<Vec3, Vec3>>& ray_data);

/**
 * @brief 并行批量追踪
 * @param ray_data 光线数据向量
 * @param num_threads 线程数，-1表示自动检测
 * @return 轨迹数据向量
 * 
 * 使用多线程并行追踪，提高大批量数据的处理速度。
 */
std::vector<RayTrajectory> trace_rays_parallel(
    const std::vector<std::pair<Vec3, Vec3>>& ray_data,
    int num_threads = -1);
```

#### 数据结构

```cpp
// 向量类型
using Vec3 = std::array<double, 3>;

// 光线轨迹点
struct RayPoint {
    Vec3 position;          // 位置坐标
    Vec3 direction;         // 方向向量
    double affine_parameter; // 仿射参数
};

// 光线类型枚举
enum class RayType {
    WEAK_DEFLECTION,      // 弱偏折
    STRONG_DEFLECTION,    // 强偏折
    CAPTURED,             // 被捕获
    ESCAPED              // 逃逸
};

// 轨迹数据结构
class RayTrajectory {
public:
    std::vector<RayPoint> points;        // 轨迹点序列
    RayType type;                         // 光线类型
    double deflection_angle = 0.0;        // 偏折角
    double impact_parameter = 0.0;        // 冲击参数
    double total_length = 0.0;            // 总长度
    
    // 方法
    void clear();
    size_t get_num_points() const;
    double get_minimum_radius() const;
    double get_maximum_radius() const;
    Vec3 get_initial_position() const;
    Vec3 get_final_position() const;
};

// 积分参数结构
struct IntegrationParams {
    double step_size = 1e-3;      // 步长
    int max_steps = 10000;        // 最大步数
    double escape_radius = 50.0;  // 逃逸半径
    double tolerance = 1e-6;      // 容差
    IntegrationMethod method = IntegrationMethod::RK4; // 积分方法
};

// 积分方法枚举
enum class IntegrationMethod {
    EULER,        // 欧拉法
    RK4,          // 四阶龙格-库塔
    RK45,         // 自适应龙格-库塔
    LEAPFROG      // 跳蛙法
};

// 统计信息结构
struct RayStatistics {
    size_t num_rays;              // 光线数量
    size_t captured_rays;         // 捕获光线数
    size_t weak_deflection_rays;  // 弱偏折光线数
    size_t strong_deflection_rays; // 强偏折光线数
    size_t escaped_rays;          // 逃逸光线数
    double average_deflection;    // 平均偏折角
    double total_computation_time; // 总计算时间
};
```

## 数值积分器

### 基类接口

```cpp
namespace BlackHoleTracer {

class GeodesicIntegrator {
public:
    virtual ~GeodesicIntegrator() = default;
    
    // 主要接口
    virtual std::tuple<Vec3, Vec3, double> step(
        const Vec3& position,
        const Vec3& direction,
        double lambda,
        const BlackHole& black_hole) = 0;
    
    // 参数设置
    virtual void set_step_size(double step_size);
    virtual void set_tolerance(double tolerance);
    
protected:
    double step_size_ = 1e-3;
    double tolerance_ = 1e-6;
};

} // namespace BlackHoleTracer
```

### 具体实现

#### EulerIntegrator

```cpp
namespace BlackHoleTracer {

class EulerIntegrator : public GeodesicIntegrator {
public:
    explicit EulerIntegrator(const BlackHole& black_hole, double step_size = 1e-3);
    
    std::tuple<Vec3, Vec3, double> step(
        const Vec3& position,
        const Vec3& direction,
        double lambda,
        const BlackHole& black_hole) override;
    
private:
    BlackHole black_hole_;
    
    Vec3 calculate_acceleration(const Vec3& position);
};

} // namespace BlackHoleTracer
```

#### RK4Integrator

```cpp
namespace BlackHoleTracer {

class RK4Integrator : public GeodesicIntegrator {
public:
    explicit RK4Integrator(const BlackHole& black_hole, double step_size = 1e-3);
    
    std::tuple<Vec3, Vec3, double> step(
        const Vec3& position,
        const Vec3& direction,
        double lambda,
        const BlackHole& black_hole) override;
    
private:
    BlackHole black_hole_;
    
    Vec3 calculate_acceleration(const Vec3& position);
    Vec3 rk4_k1(const Vec3& position, const Vec3& direction);
    Vec3 rk4_k2(const Vec3& position, const Vec3& direction, const Vec3& k1);
    Vec3 rk4_k3(const Vec3& position, const Vec3& direction, const Vec3& k2);
    Vec3 rk4_k4(const Vec3& position, const Vec3& direction, const Vec3& k3);
};

} // namespace BlackHoleTracer
```

#### AdaptiveIntegrator

```cpp
namespace BlackHoleTracer {

class AdaptiveIntegrator : public GeodesicIntegrator {
public:
    AdaptiveIntegrator(const BlackHole& black_hole, double initial_step = 1e-3);
    
    std::tuple<Vec3, Vec3, double> step(
        const Vec3& position,
        const Vec3& direction,
        double lambda,
        const BlackHole& black_hole) override;
    
    // 自适应参数设置
    void set_safety_factor(double safety_factor);
    void set_min_step_size(double min_step);
    void set_max_step_size(double max_step);
    
private:
    BlackHole black_hole_;
    double current_step_size_;
    double safety_factor_ = 0.9;
    double min_step_size_ = 1e-6;
    double max_step_size_ = 1e-1;
    
    // 自适应步长控制
    double estimate_error(const Vec3& y1, const Vec3& y2);
    void adjust_step_size(double error_estimate);
};

} // namespace BlackHoleTracer
```

## 数据导出

### 导出管理器

```cpp
namespace BlackHoleTracer {

class ExportManager {
public:
    // VTK格式导出
    static bool export_to_vtk(const std::string& filename, 
                             const RayTrajectory& trajectory);
    static bool export_trajectories_to_vtk(const std::string& filename,
                                          const std::vector<RayTrajectory>& trajectories);
    
    // CSV格式导出
    static bool export_to_csv(const std::string& filename,
                             const RayTrajectory& trajectory);
    static bool export_trajectories_to_csv(const std::string& filename,
                                          const std::vector<RayTrajectory>& trajectories);
    
    // JSON格式导出
    static bool export_to_json(const std::string& filename,
                              const RayTrajectory& trajectory);
    static bool export_trajectories_to_json(const std::string& filename,
                                           const std::vector<RayTrajectory>& trajectories);
    
    // HDF5格式导出
    static bool export_to_hdf5(const std::string& filename,
                              const RayTrajectory& trajectory);
    static bool export_trajectories_to_hdf5(const std::string& filename,
                                           const std::vector<RayTrajectory>& trajectories);
    
    // 自定义格式导出
    static bool export_custom_format(const std::string& filename,
                                   const RayTrajectory& trajectory,
                                   const ExportFormat& format);
    
    // 图像导出
    static bool export_to_image(const std::string& filename,
                               const RayTrajectory& trajectory,
                               const ImageFormat& format);
    
private:
    // 内部实现函数
    static std::string format_vtk_header(const RayTrajectory& trajectory);
    static std::string format_csv_header();
    static std::string format_json_structure(const RayTrajectory& trajectory);
};

} // namespace BlackHoleTracer
```

#### VTK导出

```cpp
/**
 * @brief 导出轨迹为VTK格式
 * @param filename 输出文件名
 * @param trajectory 轨迹数据
 * @return 是否成功
 * 
 * VTK格式适用于ParaView、VisIt等科学可视化软件。
 */
bool export_to_vtk(const std::string& filename, 
                  const RayTrajectory& trajectory);

/**
 * @brief 批量导出轨迹为VTK格式
 * @param filename 输出文件名
 * @param trajectories 轨迹数据向量
 * @return 是否成功
 */
bool export_trajectories_to_vtk(const std::string& filename,
                               const std::vector<RayTrajectory>& trajectories);
```

#### CSV导出

```cpp
/**
 * @brief 导出轨迹为CSV格式
 * @param filename 输出文件名
 * @param trajectory 轨迹数据
 * @return 是否成功
 * 
 * CSV格式便于数据分析和处理。
 * 包含列: lambda, x, y, z, vx, vy, vz
 */
bool export_to_csv(const std::string& filename,
                  const RayTrajectory& trajectory);

/**
 * @brief 批量导出轨迹为CSV格式
 * @param filename 输出文件名
 * @param trajectories 轨迹数据向量
 * @return 是否成功
 */
bool export_trajectories_to_csv(const std::string& filename,
                               const std::vector<RayTrajectory>& trajectories);
```

#### JSON导出

```cpp
/**
 * @brief 导出轨迹为JSON格式
 * @param filename 输出文件名
 * @param trajectory 轨迹数据
 * @return 是否成功
 * 
 * JSON格式便于程序间数据交换。
 */
bool export_to_json(const std::string& filename,
                   const RayTrajectory& trajectory);

/**
 * @brief 批量导出轨迹为JSON格式
 * @param filename 输出文件名
 * @param trajectories 轨迹数据向量
 * @return 是否成功
 */
bool export_trajectories_to_json(const std::string& filename,
                                const std::vector<RayTrajectory>& trajectories);
```

## 工具函数

### 数学工具

```cpp
namespace BlackHoleTracer {

// 向量运算
namespace VectorOps {
    double norm(const Vec3& v);
    Vec3 normalize(const Vec3& v);
    Vec3 add(const Vec3& a, const Vec3& b);
    Vec3 sub(const Vec3& a, const Vec3& b);
    Vec3 scale(const Vec3& v, double s);
    double dot(const Vec3& a, const Vec3& b);
    Vec3 cross(const Vec3& a, const Vec3& b);
    Vec3 project(const Vec3& a, const Vec3& b);
    Vec3 rotate(const Vec3& v, const Vec3& axis, double angle);
}

// 物理计算
namespace Physics {
    double schwarzschild_radius(double mass);
    double photon_sphere_radius(double mass);
    double isco_radius(double mass);
    double hawking_temperature(double mass);
    double deflection_angle(double impact_parameter, double mass);
    double critical_impact_parameter(double mass);
    
    // 单位转换
    double si_to_geometric(double value, PhysicalQuantity quantity);
    double geometric_to_si(double value, PhysicalQuantity quantity);
}

// 数值工具
namespace Numerics {
    template<typename T>
    T interpolate(const std::vector<T>& data, double x, double x0, double x1);
    
    double integrate_simpson(const std::function<double(double)>& f,
                           double a, double b, int n = 1000);
    
    double integrate_adaptive(const std::function<double(double)>& f,
                            double a, double b, double tolerance = 1e-6);
    
    std::pair<double, double> root_finding_bisection(
        const std::function<double(double)>& f,
        double a, double b, double tolerance = 1e-6);
    
    std::vector<double> solve_polynomial(const std::vector<double>& coefficients);
}

// 统计分析
namespace Statistics {
    struct StatisticalMoments {
        double mean;
        double variance;
        double standard_deviation;
        double skewness;
        double kurtosis;
        double min;
        double max;
    };
    
    StatisticalMoments calculate_moments(const std::vector<double>& data);
    double correlation_coefficient(const std::vector<double>& x,
                                  const std::vector<double>& y);
    std::vector<double> histogram(const std::vector<double>& data,
                                 int num_bins = 10);
    double chi_square_test(const std::vector<double>& observed,
                          const std::vector<double>& expected);
}

} // namespace BlackHoleTracer
```

### 物理量枚举

```cpp
namespace BlackHoleTracer {

enum class PhysicalQuantity {
    MASS,           // 质量
    LENGTH,         // 长度
    TIME,           // 时间
    VELOCITY,       // 速度
    ENERGY,         // 能量
    TEMPERATURE,    // 温度
    DENSITY         // 密度
};

} // namespace BlackHoleTracer
```

### 配置管理

```cpp
namespace BlackHoleTracer {

class ConfigurationManager {
public:
    // 单例模式
    static ConfigurationManager& get_instance();
    
    // 配置加载和保存
    bool load_from_file(const std::string& filename);
    bool save_to_file(const std::string& filename);
    
    // 参数设置
    void set_double_parameter(const std::string& key, double value);
    void set_int_parameter(const std::string& key, int value);
    void set_string_parameter(const std::string& key, const std::string& value);
    void set_bool_parameter(const std::string& key, bool value);
    
    // 参数获取
    double get_double_parameter(const std::string& key, double default_value = 0.0);
    int get_int_parameter(const std::string& key, int default_value = 0);
    std::string get_string_parameter(const std::string& key, const std::string& default_value = "");
    bool get_bool_parameter(const std::string& key, bool default_value = false);
    
    // 预设配置
    void load_preset(const std::string& preset_name);
    void save_preset(const std::string& preset_name);
    
    // 列出预设
    std::vector<std::string> list_presets() const;
    
private:
    std::map<std::string, std::variant<double, int, std::string, bool>> parameters_;
    std::map<std::string, std::map<std::string, std::variant<double, int, std::string, bool>>> presets_;
    
    ConfigurationManager() = default;
};

} // namespace BlackHoleTracer
```

## 示例代码

### 基础使用

```cpp
#include "RayTracker.h"
#include "BlackHole.h"
#include <iostream>
#include <vector>

using namespace BlackHoleTracer;

int main() {
    // 1. 创建黑洞 (1太阳质量)
    BlackHole black_hole(1.0);
    
    std::cout << "黑洞参数:" << std::endl;
    std::cout << "质量: " << black_hole.get_mass() << std::endl;
    std::cout << "史瓦西半径: " << black_hole.get_schwarzschild_radius() << std::endl;
    std::cout << "光子球半径: " << black_hole.get_photon_sphere_radius() << std::endl;
    
    // 2. 创建光线追踪器
    RayTracker tracker(black_hole);
    
    // 3. 设置参数
    IntegrationParams params;
    params.step_size = 1e-3;
    params.max_steps = 10000;
    params.escape_radius = 50.0;
    tracker.set_integration_params(params);
    
    // 4. 定义初始光线
    Vec3 initial_position = {0.0, -20.0, 0.0};
    Vec3 initial_direction = {0.0, 1.0, 0.0};
    
    // 5. 追踪光线
    std::cout << "\n追踪光线..." << std::endl;
    auto trajectory = tracker.trace_ray(initial_position, initial_direction);
    
    // 6. 显示结果
    std::cout << "轨迹类型: ";
    switch (trajectory.type) {
        case RayType::CAPTURED:
            std::cout << "被捕获" << std::endl;
            break;
        case RayType::STRONG_DEFLECTION:
            std::cout << "强偏折" << std::endl;
            break;
        case RayType::WEAK_DEFLECTION:
            std::cout << "弱偏折" << std::endl;
            break;
        case RayType::ESCAPED:
            std::cout << "逃逸" << std::endl;
            break;
    }
    
    std::cout << "轨迹点数: " << trajectory.points.size() << std::endl;
    std::cout << "偏折角: " << trajectory.deflection_angle << " 弧度" << std::endl;
    std::cout << "冲击参数: " << trajectory.impact_parameter << std::endl;
    
    // 7. 导出数据
    tracker.export_to_vtk("single_ray.vtk", trajectory);
    tracker.export_to_csv("single_ray.csv", trajectory);
    
    std::cout << "\n数据已导出为 single_ray.vtk 和 single_ray.csv" << std::endl;
    
    return 0;
}
```

### 批量处理

```cpp
#include "RayTracker.h"
#include <iostream>
#include <vector>
#include <cmath>

using namespace BlackHoleTracer;

int main() {
    // 创建黑洞
    BlackHole black_hole(1.0);
    RayTracker tracker(black_hole);
    
    // 设置参数
    IntegrationParams params;
    params.step_size = 1e-3;
    params.escape_radius = 30.0;
    tracker.set_integration_params(params);
    
    // 生成光线数据
    std::vector<std::pair<Vec3, Vec3>> ray_data;
    int num_rays = 20;
    
    for (int i = 0; i < num_rays; ++i) {
        // 在不同距离放置光线
        double distance = 10.0 + i * 2.0;
        Vec3 position = {distance, -20.0, 0.0};
        Vec3 direction = {0.0, 1.0, 0.0};
        
        ray_data.emplace_back(position, direction);
    }
    
    // 批量追踪
    std::cout << "批量追踪 " << num_rays << " 条光线..." << std::endl;
    
    auto trajectories = tracker.trace_rays_batch(ray_data);
    
    // 显示统计信息
    std::cout << "\n=== 批量追踪结果 ===" << std::endl;
    tracker.print_statistics(trajectories);
    
    // 导出批量结果
    tracker.export_trajectories_to_vtk("batch_rays.vtk", trajectories);
    tracker.export_trajectories_to_csv("batch_rays.csv", trajectories);
    tracker.export_trajectories_to_json("batch_rays.json", trajectories);
    
    std::cout << "\n批量数据已导出" << std::endl;
    
    return 0;
}
```

### 高级分析

```cpp
#include "RayTracker.h"
#include "BlackHole.h"
#include <iostream>
#include <vector>
#include <fstream>
#include <algorithm>

using namespace BlackHoleTracer;

int main() {
    // 扫描不同质量的黑洞
    std::vector<double> masses = {0.1, 0.5, 1.0, 2.0, 5.0, 10.0};
    
    std::cout << "=== 黑洞质量扫描分析 ===" << std::endl;
    
    // 输出CSV表头
    std::ofstream csv_file("mass_scan_results.csv");
    csv_file << "mass,schwarzschild_radius,photon_sphere_radius,ray_type,deflection_angle,impact_parameter\n";
    
    for (double mass : masses) {
        std::cout << "\n分析质量: " << mass << " M☉" << std::endl;
        
        // 创建黑洞
        BlackHole black_hole(mass);
        RayTracker tracker(black_hole);
        
        // 设置参数
        IntegrationParams params;
        params.step_size = 1e-3;
        params.escape_radius = 50.0;
        tracker.set_integration_params(params);
        
        // 测试不同冲击参数的光线
        std::vector<double> impact_parameters = {5.0, 10.0, 15.0, 20.0, 25.0};
        
        for (double b : impact_parameters) {
            // 计算初始条件
            double r0 = std::max(b, 20.0);
            Vec3 initial_position = {r0, -20.0, 0.0};
            Vec3 initial_direction = {0.0, 1.0, 0.0};
            
            // 追踪光线
            auto trajectory = tracker.trace_ray(initial_position, initial_direction);
            
            // 输出结果
            std::cout << "  冲击参数 " << b << ": ";
            std::string ray_type_str;
            switch (trajectory.type) {
                case RayType::CAPTURED:
                    ray_type_str = "CAPTURED";
                    std::cout << "被捕获";
                    break;
                case RayType::STRONG_DEFLECTION:
                    ray_type_str = "STRONG_DEFLECTION";
                    std::cout << "强偏折";
                    break;
                case RayType::WEAK_DEFLECTION:
                    ray_type_str = "WEAK_DEFLECTION";
                    std::cout << "弱偏折";
                    break;
                default:
                    ray_type_str = "UNKNOWN";
                    std::cout << "未知";
                    break;
            }
            
            std::cout << ", 偏折角: " << trajectory.deflection_angle 
                     << " rad" << std::endl;
            
            // 写入CSV
            csv_file << mass << "," 
                    << black_hole.get_schwarzschild_radius() << ","
                    << black_hole.get_photon_sphere_radius() << ","
                    << ray_type_str << ","
                    << trajectory.deflection_angle << ","
                    << trajectory.impact_parameter << "\n";
        }
    }
    
    csv_file.close();
    std::cout << "\n分析结果已保存到 mass_scan_results.csv" << std::endl;
    
    return 0;
}
```

### 性能测试

```cpp
#include "RayTracker.h"
#include <iostream>
#include <vector>
#include <chrono>
#include <iomanip>

using namespace BlackHoleTracer;
using namespace std::chrono;

int main() {
    // 性能测试参数
    std::vector<int> ray_counts = {10, 50, 100, 500, 1000};
    std::vector<std::string> methods = {"EULER", "RK4", "LEAPFROG"};
    
    std::cout << "=== 性能基准测试 ===" << std::endl;
    
    // 输出表头
    std::cout << std::setw(12) << "光线数量" 
              << std::setw(12) << "EULER(s)" 
              << std::setw(12) << "RK4(s)" 
              << std::setw(12) << "LEAPFROG(s)" << std::endl;
    std::cout << std::string(48, '-') << std::endl;
    
    for (int num_rays : ray_counts) {
        std::cout << std::setw(12) << num_rays;
        
        for (const auto& method_name : methods) {
            // 创建黑洞和追踪器
            BlackHole black_hole(1.0);
            RayTracker tracker(black_hole);
            
            // 设置参数
            IntegrationParams params;
            params.step_size = 1e-3;
            params.escape_radius = 30.0;
            
            // 设置积分方法 (这里需要相应的方法)
            // params.method = parse_integration_method(method_name);
            
            tracker.set_integration_params(params);
            
            // 生成光线数据
            std::vector<std::pair<Vec3, Vec3>> ray_data;
            for (int i = 0; i < num_rays; ++i) {
                double angle = 2.0 * M_PI * i / num_rays;
                double radius = 15.0;
                
                Vec3 position = {radius * std::cos(angle), -20.0, radius * std::sin(angle)};
                Vec3 direction = {0.0, 1.0, 0.0};
                
                ray_data.emplace_back(position, direction);
            }
            
            // 性能测试
            auto start = high_resolution_clock::now();
            auto trajectories = tracker.trace_rays_batch(ray_data);
            auto end = high_resolution_clock::now();
            
            auto duration = duration_cast<milliseconds>(end - start);
            double time_seconds = duration.count() / 1000.0;
            
            std::cout << std::setw(12) << std::fixed << std::setprecision(3) << time_seconds;
        }
        
        std::cout << std::endl;
    }
    
    std::cout << "\n性能测试完成" << std::endl;
    
    return 0;
}
```

### 自定义物理模型

```cpp
#include "RayTracker.h"
#include <memory>

using namespace BlackHoleTracer;

// 自定义黑洞模型
class CustomBlackHole : public BlackHole {
public:
    CustomBlackHole(double mass, double charge, double spin) 
        : BlackHole(mass), charge_(charge), spin_(spin) {
        
        // 验证参数
        if (std::abs(charge) > mass) {
            throw std::invalid_argument("电荷不能超过质量");
        }
        
        if (std::abs(spin) > mass) {
            throw std::invalid_argument("自旋不能超过质量");
        }
    }
    
    // 重写计算方法
    double get_horizon_radius() const override {
        // Reissner-Nordström黑洞的事件视界
        double discriminant = mass_ * mass_ - charge_ * charge_;
        if (discriminant < 0) {
            return 0.0; // 裸奇点
        }
        return mass_ + std::sqrt(discriminant);
    }
    
    double get_ergosphere_radius() const {
        // 能层半径 (简化计算)
        return 2.0 * mass_;
    }
    
    double get_charge() const { return charge_; }
    double get_spin() const { return spin_; }
    
private:
    double charge_;
    double spin_;
};

// 自定义光线追踪器
class CustomRayTracker : public RayTracker {
public:
    CustomRayTracker(std::shared_ptr<CustomBlackHole> black_hole)
        : RayTracker(*black_hole), black_hole_(black_hole) {}
    
    // 添加自定义分析
    RayAnalysis analyze_trajectory(const RayTrajectory& trajectory) {
        RayAnalysis analysis;
        
        // 基本统计
        analysis.num_points = trajectory.points.size();
        analysis.total_length = trajectory.total_length;
        analysis.deflection_angle = trajectory.deflection_angle;
        
        // 轨道稳定性分析
        analysis.stability = calculate_orbital_stability(trajectory);
        
        // 能量分析
        analysis.energy_conservation = check_energy_conservation(trajectory);
        
        // 角动量分析
        analysis.angular_momentum = calculate_angular_momentum(trajectory);
        
        return analysis;
    }
    
private:
    std::shared_ptr<CustomBlackHole> black_hole_;
    
    // 自定义分析函数
    double calculate_orbital_stability(const RayTrajectory& trajectory) {
        // 计算轨道稳定性指标
        // 这里实现具体的稳定性计算
        return 0.95; // 示例返回值
    }
    
    double check_energy_conservation(const RayTrajectory& trajectory) {
        // 检查能量守恒
        // 这里实现能量分析
        return 0.98; // 示例返回值
    }
    
    double calculate_angular_momentum(const RayTrajectory& trajectory) {
        // 计算角动量
        // 这里实现角动量计算
        return 1.2; // 示例返回值
    }
};

// 分析结果结构
struct RayAnalysis {
    size_t num_points;
    double total_length;
    double deflection_angle;
    double stability;
    double energy_conservation;
    double angular_momentum;
};

// 主函数示例
int main() {
    // 创建自定义黑洞
    auto custom_bh = std::make_shared<CustomBlackHole>(1.0, 0.1, 0.5);
    
    std::cout << "自定义黑洞参数:" << std::endl;
    std::cout << "质量: " << custom_bh->get_mass() << std::endl;
    std::cout << "电荷: " << custom_bh->get_charge() << std::endl;
    std::cout << "自旋: " << custom_bh->get_spin() << std::endl;
    std::cout << "视界半径: " << custom_bh->get_horizon_radius() << std::endl;
    std::cout << "能层半径: " << custom_bh->get_ergosphere_radius() << std::endl;
    
    // 创建自定义追踪器
    CustomRayTracker tracker(custom_bh);
    
    // 追踪光线
    Vec3 position = {0.0, -20.0, 0.0};
    Vec3 direction = {0.0, 1.0, 0.0};
    
    auto trajectory = tracker.trace_ray(position, direction);
    
    // 自定义分析
    auto analysis = tracker.analyze_trajectory(trajectory);
    
    std::cout << "\n轨迹分析结果:" << std::endl;
    std::cout << "点数: " << analysis.num_points << std::endl;
    std::cout << "总长度: " << analysis.total_length << std::endl;
    std::cout << "稳定性: " << analysis.stability << std::endl;
    std::cout << "能量守恒: " << analysis.energy_conservation << std::endl;
    std::cout << "角动量: " << analysis.angular_momentum << std::endl;
    
    return 0;
}
```

---

*C++ API参考手册最后更新: 2025年10月30日*