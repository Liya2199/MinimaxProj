// 科学计算示例：引力透镜、黑洞成像
// 展示精确的引力透镜效应和黑洞成像计算
#include "ray_tracker/include/RayTracker.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>
#include <fstream>
#include <cmath>
#include <complex>
#include <algorithm>

using namespace RayTracker;
using namespace std;

// 科学常数
const double G = 6.674e-11;           // 引力常数
const double C = 299792458;           // 光速
const double M_SUN = 1.989e30;        // 太阳质量
const double AU = 1.496e11;           // 天文单位

// 天体物理参数
struct AstrophysicalParams {
    double source_distance;      // 源距离 (Mpc)
    double lens_distance;        // 透镜距离 (Mpc)
    double lens_mass;           // 透镜质量 (太阳质量)
    double source_radius;       // 源半径 (太阳半径)
    double wavelength;          // 观测波长 (m)
};

// 引力透镜方程求解器
class GravitationalLensing {
private:
    AstrophysicalParams params;
    
    // 将物理距离转换为角距离
    double angular_distance(double distance_mpc) {
        // 简化计算：1 Mpc ≈ 206265 AU ≈ 3.086e22 m
        return distance_mpc * 3.086e22;
    }
    
    // 计算爱因斯坦半径
    double einstein_radius() {
        double D_s = angular_distance(params.source_distance);
        double D_l = angular_distance(params.lens_distance);
        double D_ls = D_s - D_l; // 简化假设
        
        double theta_e = sqrt((4 * G * params.lens_mass * M_SUN * D_ls) / 
                             (C * C * D_l * D_s));
        return theta_e;
    }
    
public:
    GravitationalLensing(const AstrophysicalParams& p) : params(p) {}
    
    // 计算透镜方程 β = θ - θ_E²/θ
    double lens_equation(double theta) {
        double theta_e = einstein_radius();
        double beta = theta - (theta_e * theta_e) / theta;
        return beta;
    }
    
    // 求解透镜方程的多个解
    vector<double> solve_lens_equation(double beta) {
        vector<double> solutions;
        double theta_e = einstein_radius();
        
        // 对于点质量透镜，最大有5个解
        for (double theta = -5 * theta_e; theta <= 5 * theta_e; theta += theta_e / 100) {
            if (abs(lens_equation(theta) - beta) < 1e-3) {
                solutions.push_back(theta);
            }
        }
        
        return solutions;
    }
    
    // 计算放大率
    double magnification(double theta) {
        double theta_e = einstein_radius();
        double y = theta / theta_e;
        double mu = 1.0 / (1.0 - 1.0 / (y*y*y*y + 4.0) + 4.0 / (y*y*y*y));
        return abs(mu);
    }
    
    // 生成完整透镜图
    vector<pair<Vec3, double>> generate_lens_map(int resolution) {
        vector<pair<Vec3, double>> lens_map;
        double theta_e = einstein_radius();
        
        for (int i = -resolution; i <= resolution; ++i) {
            for (int j = -resolution; j <= resolution; ++j) {
                double theta_x = i * theta_e / resolution * 2;
                double theta_y = j * theta_e / resolution * 2;
                
                Vec3 position(theta_x, theta_y, 0);
                double magnification_value = magnification(sqrt(theta_x*theta_x + theta_y*theta_y));
                
                lens_map.emplace_back(position, magnification_value);
            }
        }
        
        return lens_map;
    }
};

// 黑洞成像模拟器
class BlackHoleImaging {
private:
    BlackHole black_hole;
    double observer_distance;
    int image_resolution;
    
public:
    BlackHoleImaging(const BlackHole& bh, double obs_distance, int resolution = 512) 
        : black_hole(bh), observer_distance(obs_distance), image_resolution(resolution) {}
    
    // 计算黑洞阴影半径（光子球）
    double shadow_radius() {
        return 2.6 * black_hole.radius_s; // 史瓦西黑洞的经验值
    }
    
    // 生成光线集合
    vector<pair<Vec3, Vec3>> generate_rays() {
        vector<pair<Vec3, Vec3>> rays;
        double ray_origin_distance = observer_distance;
        double angular_resolution = 2.0 / image_resolution; // 立体角分辨率
        
        for (int i = 0; i < image_resolution; ++i) {
            for (int j = 0; j < image_resolution; ++j) {
                // 计算光线方向
                double phi = 2 * M_PI * i / image_resolution;
                double theta = M_PI * j / image_resolution;
                
                // 光线从远处射向黑洞
                Vec3 origin(ray_origin_distance * sin(theta) * cos(phi),
                           ray_origin_distance * sin(theta) * sin(phi),
                           ray_origin_distance * cos(theta));
                
                // 指向黑洞中心的方向
                Vec3 direction = -origin;
                direction.normalize();
                
                rays.emplace_back(origin, direction);
            }
        }
        
        return rays;
    }
    
    // 简化的黑洞成像
    vector<pair<Vec2, int>> simulate_image() {
        vector<pair<Vec2, int>> image;
        double r_shadow = shadow_radius();
        
        for (int i = 0; i < image_resolution; ++i) {
            for (int j = 0; j < image_resolution; ++j) {
                double x = (double)i / image_resolution * 4 - 2; // [-2, 2]
                double y = (double)j / image_resolution * 4 - 2;
                
                double r = sqrt(x*x + y*y);
                
                // 判断是否在阴影区域内
                if (r < r_shadow / observer_distance) {
                    // 被黑洞阻挡
                    image.emplace_back(Vec2(x, y), 0);
                } else {
                    // 计算背景辐射强度
                    double intensity = 1.0;
                    
                    // 考虑引力透镜增强
                    if (r < r_shadow * 1.2 / observer_distance) {
                        intensity = 2.0; // 边缘增强
                    }
                    
                    image.emplace_back(Vec2(x, y), (int)(intensity * 255));
                }
            }
        }
        
        return image;
    }
};

// 示例3.1: 引力透镜效应计算
void example_3_1_gravitational_lensing() {
    cout << "=== 示例3.1: 引力透镜效应计算 ===" << endl;
    
    // 设置透镜参数
    AstrophysicalParams params;
    params.source_distance = 1000.0;  // 1 Gpc
    params.lens_distance = 500.0;     // 500 Mpc
    params.lens_mass = 1e12;          // 10^12太阳质量
    params.source_radius = 1.0;       // 1太阳半径
    
    GravitationalLensing lensing(params);
    
    cout << "透镜参数:" << endl;
    cout << "源距离: " << params.source_distance << " Mpc" << endl;
    cout << "透镜距离: " << params.lens_distance << " Mpc" << endl;
    cout << "透镜质量: " << params.lens_mass << " M⊙" << endl;
    
    double theta_e = lensing.einstein_radius();
    cout << "爱因斯坦半径: " << theta_e << " 弧度" << endl;
    cout << "爱因斯坦半径: " << theta_e * 206265 << " 角秒" << endl;
    
    // 计算不同源位置的像
    vector<double> source_positions = {-2*theta_e, -theta_e, 0, theta_e, 2*theta_e};
    
    Utils::create_directory("output/scientific");
    ofstream results("output/scientific/lens_images.csv");
    results << "源位置(θ_E),像位置(θ),放大率,像类型\n";
    
    for (double beta : source_positions) {
        cout << "\n源位置 β = " << beta << " θ_E:" << endl;
        
        auto solutions = lensing.solve_lens_equation(beta);
        
        for (double theta : solutions) {
            double mu = lensing.magnification(theta);
            string image_type = (theta > 0) ? "正像" : "虚像";
            
            cout << "  像位置: " << theta << " θ_E, 放大率: " << mu 
                 << ", 类型: " << image_type << endl;
            
            results << beta/theta_e << "," << theta/theta_e << "," << mu << "," << image_type << "\n";
        }
    }
    results.close();
    
    // 生成透镜图
    auto lens_map = lensing.generate_lens_map(100);
    
    ofstream map_file("output/scientific/lens_map.csv");
    map_file << "x,y,放大率\n";
    for (const auto& point : lens_map) {
        map_file << point.first.x() << "," << point.first.y() << "," << point.second << "\n";
    }
    map_file.close();
    
    cout << "透镜数据保存到 output/scientific/" << endl;
    cout << endl;
}

// 示例3.2: 黑洞阴影成像
void example_3_2_black_hole_imaging() {
    cout << "=== 示例3.2: 黑洞阴影成像 ===" << endl;
    
    // 创建银河系中心黑洞 (人马座A*)
    BlackHole sgr_a_star(4.1e6 * M_SUN);
    
    cout << "黑洞参数:" << endl;
    cout << "质量: " << sgr_a_star.mass / M_SUN << " M⊙" << endl;
    cout << "史瓦西半径: " << sgr_a_star.radius_s / 1000.0 << " km" << endl;
    cout << "距离: 8.3 kpc" << endl;
    
    // 创建成像器
    BlackHoleImaging imager(sgr_a_star, 8.3 * 3.086e19, 256); // 8.3 kpc
    
    double r_shadow = imager.shadow_radius();
    cout << "阴影半径: " << r_shadow / 1000.0 << " km" << endl;
    cout << "阴影角半径: " << r_shadow / (8.3 * 3.086e19) * 206265 << " 微角秒" << endl;
    
    // 生成黑洞图像
    auto image = imager.simulate_image();
    
    // 保存图像数据
    ofstream image_file("output/scientific/black_hole_image.csv");
    image_file << "x,y,强度(0-255)\n";
    for (const auto& pixel : image) {
        image_file << pixel.first.x() << "," << pixel.first.y() << "," << pixel.second << "\n";
    }
    image_file.close();
    
    // 计算图像统计
    int bright_pixels = 0, shadow_pixels = 0;
    for (const auto& pixel : image) {
        if (pixel.second > 0) {
            bright_pixels++;
        } else {
            shadow_pixels++;
        }
    }
    
    cout << "图像统计:" << endl;
    cout << "总像素数: " << image.size() << endl;
    cout << "明亮像素: " << bright_pixels << " (" << 100.0 * bright_pixels / image.size() << "%)" << endl;
    cout << "阴影像素: " << shadow_pixels << " (" << 100.0 * shadow_pixels / image.size() << "%)" << endl;
    
    cout << "黑洞图像数据保存到 output/scientific/black_hole_image.csv" << endl;
    cout << endl;
}

// 示例3.3: 多重成像效应
void example_3_3_multiple_imaging() {
    cout << "=== 示例3.3: 多重成像效应 ===" << endl;
    
    // 设置星系团透镜
    AstrophysicalParams cluster_params;
    cluster_params.source_distance = 2000.0;  // 2 Gpc
    cluster_params.lens_distance = 1000.0;    // 1 Gpc (星系团)
    cluster_params.lens_mass = 1e15;          // 10^15太阳质量
    cluster_params.source_radius = 0.1;       // 类星体
    
    GravitationalLensing cluster_lens(cluster_params);
    
    cout << "星系团透镜参数:" << endl;
    cout << "透镜质量: " << cluster_params.lens_mass << " M⊙" << endl;
    
    double theta_e = cluster_lens.einstein_radius();
    cout << "爱因斯坦半径: " << theta_e * 206265 << " 角秒" << endl;
    
    // 分析多重成像
    vector<double> critical_betas;
    for (double beta = -2*theta_e; beta <= 2*theta_e; beta += theta_e/100) {
        auto solutions = cluster_lens.solve_lens_equation(beta);
        if (solutions.size() >= 4) {
            critical_betas.push_back(beta);
        }
    }
    
    cout << "临界曲线范围: " << critical_betas.size() << " 个点" << endl;
    
    // 生成爱因斯坦环
    vector<pair<Vec3, double>> einstein_ring;
    int ring_points = 360;
    
    for (int i = 0; i < ring_points; ++i) {
        double angle = 2 * M_PI * i / ring_points;
        double x = theta_e * cos(angle);
        double y = theta_e * sin(angle);
        
        Vec3 position(x, y, 0);
        double magnification = cluster_lens.magnification(theta_e);
        
        einstein_ring.emplace_back(position, magnification);
    }
    
    // 保存爱因斯坦环数据
    ofstream ring_file("output/scientific/einstein_ring.csv");
    ring_file << "x,y,角度(度),放大率\n";
    for (const auto& point : einstein_ring) {
        double angle = atan2(point.first.y(), point.first.x()) * 180 / M_PI;
        ring_file << point.first.x() << "," << point.first.y() << "," 
                  << angle << "," << point.second << "\n";
    }
    ring_file.close();
    
    // 保存临界曲线数据
    ofstream critical_file("output/scientific/critical_curve.csv");
    critical_file << "源位置(θ_E),像数量\n";
    for (double beta : critical_betas) {
        auto solutions = cluster_lens.solve_lens_equation(beta);
        critical_file << beta/theta_e << "," << solutions.size() << "\n";
    }
    critical_file.close();
    
    cout << "多重成像数据保存到 output/scientific/" << endl;
    cout << endl;
}

// 示例3.4: 毫秒脉冲星计时阵列
void example_3_4_pulsar_timing_array() {
    cout << "=== 示例3.4: 毫秒脉冲星计时阵列 ===" << endl;
    
    // 模拟引力波对脉冲星信号的影响
    vector<string> pulsar_names = {"PSR J0437-4715", "PSR J1713+0747", "PSR J1910+1456", 
                                  "PSR J2145-0750", "PSR J1853+1308"};
    vector<double> pulsar_distances = {0.156, 1.05, 1.26, 0.69, 1.35}; // kpc
    vector<double> pulsar_periods = {5.75, 4.57, 6.27, 16.05, 4.09}; // ms
    
    // 引力波参数
    double gw_frequency = 1e-8; // 30 nHz (类似PTA频率)
    double gw_amplitude = 1e-15; // 引力波应变
    
    cout << "脉冲星计时阵列模拟:" << endl;
    cout << "脉冲星数量: " << pulsar_names.size() << endl;
    cout << "引力波频率: " << gw_frequency << " Hz" << endl;
    cout << "引力波振幅: " << gw_amplitude << endl;
    
    ofstream pta_results("output/scientific/pulsar_timing_array.csv");
    pta_results << "脉冲星,距离(kpc),周期(ms),时间延迟(ns),信噪比\n";
    
    for (size_t i = 0; i < pulsar_names.size(); ++i) {
        string name = pulsar_names[i];
        double distance = pulsar_distances[i];
        double period = pulsar_periods[i];
        
        // 计算引力波引起的时间延迟
        double time_delay = gw_amplitude * distance * 3.086e19 / C; // 转换为秒
        time_delay *= 1e9; // 转换为纳秒
        
        // 计算信噪比 (假设观测时间为5年)
        double observation_time = 5.0 * 365.25 * 24 * 3600; // 5年
        double noise_level = 100.0; // ns, 典型脉冲星计时噪声
        double snr = time_delay / noise_level * sqrt(observation_time / (365.25 * 24 * 3600));
        
        cout << name << ":" << endl;
        cout << "  距离: " << distance << " kpc" << endl;
        cout << "  周期: " << period << " ms" << endl;
        cout << "  时间延迟: " << time_delay << " ns" << endl;
        cout << "  信噪比: " << snr << endl;
        
        pta_results << name << "," << distance << "," << period << "," 
                   << time_delay << "," << snr << "\n";
    }
    pta_results.close();
    
    // 计算整体探测能力
    double combined_snr = 0;
    for (size_t i = 0; i < pulsar_names.size(); ++i) {
        double distance = pulsar_distances[i];
        double time_delay = gw_amplitude * distance * 3.086e19 / C * 1e9;
        double noise_level = 100.0;
        double observation_time = 5.0 * 365.25 * 24 * 3600;
        double snr = time_delay / noise_level * sqrt(observation_time / (365.25 * 24 * 3600));
        combined_snr += snr * snr;
    }
    combined_snr = sqrt(combined_snr);
    
    cout << "\n整体探测能力:" << endl;
    cout << "组合信噪比: " << combined_snr << endl;
    cout << "探测阈值 (SNR > 4): " << (combined_snr > 4 ? "可探测" : "难以探测") << endl;
    
    cout << "PTA数据保存到 output/scientific/pulsar_timing_array.csv" << endl;
    cout << endl;
}

// 示例3.5: 黑洞吸积盘光谱
void example_3_5_accretion_disk_spectrum() {
    cout << "=== 示例3.5: 黑洞吸积盘光谱 ===" << endl;
    
    // 创建吸积盘模型
    double black_hole_mass = 1e8 * M_SUN; // 1亿太阳质量
    double accretion_rate = 0.1;          // 爱丁顿单位的10%
    double inner_radius = 3 * 6.674e-11 * black_hole_mass / (C*C); // 3倍史瓦西半径
    double outer_radius = 1000 * inner_radius;
    
    cout << "吸积盘参数:" << endl;
    cout << "黑洞质量: " << black_hole_mass / M_SUN << " M⊙" << endl;
    cout << "吸积率: " << accretion_rate << " M⊙/年" << endl;
    cout << "内半径: " << inner_radius / 1e9 << " 亿公里" << endl;
    cout << "外半径: " << outer_radius / 1e9 << " 亿公里" << endl;
    
    // 生成盘面网格
    vector<tuple<double, double, double>> disk_grid; // r, theta, temperature
    
    int radial_points = 50;
    int angular_points = 72;
    
    for (int i = 0; i < radial_points; ++i) {
        double r = inner_radius * pow(outer_radius / inner_radius, (double)i / (radial_points - 1));
        
        for (int j = 0; j < angular_points; ++j) {
            double theta = 2 * M_PI * j / angular_points;
            
            // 温度分布 (简化SSD模型)
            double temperature = pow(3 * 6.674e-11 * black_hole_mass * accretion_rate * 2e30 / (8 * M_PI * 5.67e-8 * r * r * r), 0.25);
            
            disk_grid.emplace_back(r, theta, temperature);
        }
    }
    
    // 计算光谱
    vector<pair<double, double>> spectrum; // wavelength, flux
    
    vector<double> wavelengths = {
        1e-7, 2e-7, 3e-7, 4e-7, 5e-7, 6e-7, 7e-7, 8e-7, 9e-7, 1e-6, // 光学-近红外
        2e-6, 3e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4, 2e-4, 5e-4, 1e-3  // 中红外-射电
    };
    
    for (double lambda : wavelengths) {
        double flux = 0;
        
        for (const auto& point : disk_grid) {
            double r, theta, temperature;
            tie(r, theta, temperature) = point;
            
            // 黑体辐射
            double h = 6.626e-34;
            double k = 1.381e-23;
            double nu = C / lambda;
            
            double b_nu = (2 * h * nu * nu * nu) / (C * C) / 
                         (exp(h * nu / (k * temperature)) - 1.0);
            
            // 投影因子和红移
            double projection = abs(cos(theta));
            double redshift = sqrt((1 + 2 * 6.674e-11 * black_hole_mass / (r * C * C)) / 
                                 (1 - 2 * 6.674e-11 * black_hole_mass / (r * C * C)));
            
            flux += b_nu * projection / (redshift * redshift * redshift * redshift);
        }
        
        spectrum.emplace_back(lambda * 1e6, flux); // 转换为微米
    }
    
    // 保存光谱数据
    ofstream spectrum_file("output/scientific/accretion_disk_spectrum.csv");
    spectrum_file << "波长(微米),流量(Jy)\n";
    
    for (const auto& point : spectrum) {
        spectrum_file << point.first << "," << point.second << "\n";
    }
    spectrum_file.close();
    
    // 计算特征参数
    double peak_flux = 0, peak_wavelength = 0;
    for (const auto& point : spectrum) {
        if (point.second > peak_flux) {
            peak_flux = point.second;
            peak_wavelength = point.first;
        }
    }
    
    // 韦恩位移定律峰值
    double wien_peak = 2898 / (1.0e6); // K转换为微米
    cout << "\n光谱特征:" << endl;
    cout << "峰值波长: " << peak_wavelength << " 微米" << endl;
    cout << "理论韦恩峰: " << wien_peak << " 微米" << endl;
    cout << "总流量: " << peak_flux << " Jy" << endl;
    
    cout << "吸积盘光谱保存到 output/scientific/accretion_disk_spectrum.csv" << endl;
    cout << endl;
}

// 主函数
int main() {
    cout << "科学计算示例程序" << endl;
    cout << "===============" << endl;
    cout << endl;
    
    try {
        example_3_1_gravitational_lensing();
        example_3_2_black_hole_imaging();
        example_3_3_multiple_imaging();
        example_3_4_pulsar_timing_array();
        example_3_5_accretion_disk_spectrum();
        
        cout << "所有科学计算示例运行完成！" << endl;
        cout << "请查看 output/scientific/ 目录中的输出文件" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}