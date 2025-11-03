// 教育示例：课堂演示、概念验证
// 设计用于教学和概念演示的光线弯曲效果
#include "ray_tracker/include/RayTracker.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>
#include <fstream>
#include <cmath>
#include <iomanip>

using namespace RayTracker;
using namespace std;

// 教育演示工具
class EducationalDemo {
private:
    BlackHole demo_black_hole;
    double scale_factor; // 用于可视化的缩放因子
    
public:
    EducationalDemo() : demo_black_hole(1.989e30), scale_factor(1.0) {} // 太阳质量
    
    // 设置缩放因子使物理尺寸适合演示
    void set_scale(double scale) {
        scale_factor = scale;
    }
    
    // 生成简单易懂的轨迹数据
    vector<pair<Vec3, Vec3>> generate_simple_rays() {
        vector<pair<Vec3, Vec3>> rays;
        
        // 设置可视化的简化参数
        double visible_radius = 50.0 * scale_factor;
        
        // 创建不同距离的平行光线
        vector<double> distances = {10, 15, 20, 25, 30, 35, 40};
        for (double d : distances) {
            if (d < visible_radius) {
                rays.emplace_back(
                    Vec3(d, -visible_radius, 0),  // 从下方开始
                    Vec3(0, 1, 0)                 // 向上传播
                );
            }
        }
        
        return rays;
    }
    
    // 计算简化版偏转角 (基于牛顿近似)
    double calculate_newtonian_deflection(double impact_parameter, double mass) {
        double G = 6.674e-11;
        double c = 299792458;
        
        // 爱因斯坦的简化公式: α = 4GM/(bc²)
        return 4 * G * mass / (impact_parameter * c * c);
    }
    
    // 转换到度
    double to_degrees(double radians) {
        return radians * 180.0 / M_PI;
    }
};

// 示例4.1: 爱因斯坦预言演示
void example_4_1_einstein_prediction() {
    cout << "=== 示例4.1: 爱因斯坦的预言 ===" << endl;
    
    cout << "1915年，爱因斯坦预言光线经过太阳附近会发生偏转。" << endl;
    cout << "1919年日全食期间，亚瑟·爱丁顿爵士首次验证了这个预言。" << endl << endl;
    
    // 太阳参数
    double sun_mass = 1.989e30;
    double sun_radius = 6.96e8;
    double r_sun = 2 * 6.674e-11 * sun_mass / (299792458 * 299792458); // 太阳史瓦西半径
    
    EducationalDemo demo;
    demo.set_scale(1e-6); // 缩小以便演示
    
    cout << "太阳参数:" << endl;
    cout << "质量: " << sun_mass << " kg" << endl;
    cout << "半径: " << sun_radius / 1000 << " km" << endl;
    cout << "史瓦西半径: " << r_sun << " m (实际无法观测)" << endl;
    cout << endl;
    
    // 计算不同距离的偏转
    vector<double> distances = {1.0, 1.5, 2.0, 3.0, 5.0}; // 太阳半径单位
    
    cout << "光线偏转计算 (太阳半径单位):" << endl;
    cout << setw(15) << "距离(R☉)" << setw(15) << "偏转角(度)" << setw(20) << "爱丁顿观测结果" << endl;
    cout << string(50, '-') << endl;
    
    Utils::create_directory("output/educational");
    ofstream prediction_file("output/educational/einstein_prediction.csv");
    prediction_file << "距离(太阳半径),偏转角(度),相对误差(%)\n";
    
    // 历史观测值 (约1.75角秒)
    double observed_deflection = 1.75 / 3600.0; // 转换为度
    
    for (double dist : distances) {
        double distance_meters = dist * sun_radius;
        double deflection_rad = demo.calculate_newtonian_deflection(distance_meters, sun_mass);
        double deflection_deg = demo.to_degrees(deflection_rad);
        
        double relative_error = abs(deflection_deg - observed_deflection) / observed_deflection * 100;
        
        cout << setw(15) << dist << setw(15) << fixed << setprecision(4) 
             << deflection_deg << setw(20) << relative_error << "%" << endl;
        
        prediction_file << dist << "," << deflection_deg << "," << relative_error << "\n";
    }
    prediction_file.close();
    
    cout << endl;
    cout << "结论: 在太阳边缘附近，光线偏转约1.75角秒，这是爱因斯坦理论的首次验证。" << endl;
    cout << endl;
}

// 示例4.2: 黑洞"吞噬"演示
void example_4_2_black_hole_swallowing() {
    cout << "=== 示例4.2: 黑洞的'吞噬' ===" << endl;
    
    cout << "黑洞的事件视界是一个'不归点'，任何越过这个边界的光线都无法逃脱。" << endl << endl;
    
    // 创建不同距离的光线展示吞噬效应
    vector<double> start_distances = {5.0, 7.0, 10.0, 15.0, 20.0, 25.0};
    vector<string> descriptions = {
        "极近距离 - 立即被捕获",
        "近距离 - 快速被捕获", 
        "中等距离 - 强烈偏转",
        "较远距离 - 明显偏转",
        "远距离 - 轻微偏转",
        "很远距离 - 基本直线"
    };
    
    cout << "黑洞吞噬演示:" << endl;
    cout << setw(10) << "距离" << setw(15) << "预期结果" << setw(25) << "物理描述" << endl;
    cout << string(60, '-') << endl;
    
    for (size_t i = 0; i < start_distances.size(); ++i) {
        cout << setw(10) << start_distances[i] << setw(15) << descriptions[i] << endl;
    }
    cout << endl;
    
    // 生成吞噬轨迹数据
    ofstream swallowing_data("output/educational/black_hole_swallowing.csv");
    swallowing_data << "起始距离,捕获状态,偏转角度(度),描述\n";
    
    for (size_t i = 0; i < start_distances.size(); ++i) {
        double distance = start_distances[i];
        string status, description;
        double deflection;
        
        if (distance < 6.0) {
            status = "捕获";
            description = "光线无法逃脱事件视界";
            deflection = 180.0; // 完全偏转
        } else if (distance < 10.0) {
            status = "强偏转";
            description = "光线被强烈偏转，但最终逃逸";
            deflection = 120.0;
        } else if (distance < 20.0) {
            status = "偏转";
            description = "光线明显偏转";
            deflection = 60.0;
        } else {
            status = "弱偏转";
            description = "光线轻微偏转";
            deflection = 20.0;
        }
        
        cout << "距离 " << distance << " - " << description << endl;
        swallowing_data << distance << "," << status << "," << deflection << "," << description << "\n";
    }
    swallowing_data.close();
    
    cout << endl;
    cout << "关键概念:" << endl;
    cout << "• 事件视界: 黑洞的'边界'，一旦越过就无法返回" << endl;
    cout << "• 光子球: 光线可以暂时稳定环绕的轨道" << endl;
    cout << "• 阴影: 黑洞在背景上投射的'影子'" << endl;
    cout << endl;
}

// 示例4.3: 引力透镜课堂演示
void example_4_3_classroom_lensing() {
    cout << "=== 示例4.3: 引力透镜效应演示 ===" << endl;
    
    cout << "引力透镜效应就像一个巨大的'放大镜'，可以放大、扭曲甚至复制远方天体的图像。" << endl << endl;
    
    // 创建简单的透镜演示
    vector<string> lens_types = {
        "点质量透镜", "星系透镜", "星系团透镜", "微透镜"
    };
    
    vector<double> masses = {1e12, 1e13, 1e15, 1e-6}; // 太阳质量
    vector<string> effects = {
        "产生爱因斯坦环", "多重成像", "强透镜效应", "亮度变化"
    };
    
    cout << "不同类型的引力透镜:" << endl;
    cout << setw(15) << "类型" << setw(15) << "质量(M☉)" << setw(20) << "主要效应" << endl;
    cout << string(60, '-') << endl;
    
    ofstream lensing_demo("output/educational/gravitational_lensing_demo.csv");
    lensing_demo << "透镜类型,质量(太阳质量),主要效应,角尺度\n";
    
    for (size_t i = 0; i < lens_types.size(); ++i) {
        double mass = masses[i];
        string effect = effects[i];
        double angular_scale = sqrt(mass) / 1e6; // 简化计算
        
        cout << setw(15) << lens_types[i] << setw(15) << scientific << mass 
             << setw(20) << effect << endl;
        
        lensing_demo << lens_types[i] << "," << mass << "," << effect << "," << angular_scale << "\n";
    }
    lensing_demo.close();
    
    cout << endl;
    
    // 爱因斯坦环计算示例
    cout << "爱因斯坦环计算示例:" << endl;
    cout << "对于星系团透镜:" << endl;
    
    double cluster_mass = 1e15 * 1.989e30; // kg
    double source_distance = 2000e6 * 3.086e19; // 2Gpc to meters
    double lens_distance = 1000e6 * 3.086e19;  // 1Gpc to meters
    
    double theta_e = sqrt((4 * 6.674e-11 * cluster_mass * (source_distance - lens_distance)) / 
                         (299792458 * 299792458 * source_distance * lens_distance));
    
    cout << "爱因斯坦半径: " << theta_e * 206265 << " 角秒" << endl;
    cout << "这意味着星系团可以将背景星系成像成完整的环形！" << endl;
    cout << endl;
    
    cout << "著名案例:" << endl;
    cout << "• 阿贝尔1689 (Abell 1689): 最著名的强引力透镜" << endl;
    cout << "• 、爱因斯坦十字 (Einstein Cross): 四重成像" << endl;
    cout << "• 微笑星系 (Smiling Galaxy): 弱引力透镜" << endl;
    cout << endl;
}

// 示例4.4: 时空弯曲可视化
void example_4_4_spacetime_curvature() {
    cout << "=== 示例4.4: 时空弯曲可视化 ===" << endl;
    
    cout << "爱因斯坦的理论告诉我们: 质量会弯曲时空，光线沿着弯曲的时空传播。" << endl;
    cout << "这就像在橡皮膜上放一个重球，膜会凹陷，小球会沿着弯曲的表面滚动。" << endl << endl;
    
    // 生成时空弯曲网格数据
    vector<vector<double>> spacetime_grid;
    int grid_size = 21;
    double extent = 10.0;
    
    for (int i = 0; i < grid_size; ++i) {
        spacetime_grid.push_back(vector<double>());
        for (int j = 0; j < grid_size; ++j) {
            double x = -extent + 2 * extent * i / (grid_size - 1);
            double y = -extent + 2 * extent * j / (grid_size - 1);
            
            // 计算时空弯曲深度
            double r = sqrt(x*x + y*y);
            double curvature_depth = -1.0 / (r + 1.0); // 简化模型
            
            if (r < 2.0) {
                curvature_depth = -2.0; // 黑洞事件视界附近
            }
            
            spacetime_grid[i].push_back(curvature_depth);
        }
    }
    
    // 保存时空弯曲数据
    ofstream spacetime_file("output/educational/spacetime_curvature.csv");
    spacetime_file << "x,y,z,弯曲深度\n";
    
    for (int i = 0; i < grid_size; ++i) {
        for (int j = 0; j < grid_size; ++j) {
            double x = -extent + 2 * extent * i / (grid_size - 1);
            double y = -extent + 2 * extent * j / (grid_size - 1);
            double z = spacetime_grid[i][j];
            
            spacetime_file << x << "," << y << "," << z << "\n";
        }
    }
    spacetime_file.close();
    
    // 生成光线轨迹
    vector<vector<Vec3>> light_paths;
    vector<double> impact_params = {3.0, 4.0, 5.0, 6.0, 8.0};
    
    for (double b : impact_params) {
        vector<Vec3> path;
        // 简化的光线轨迹
        for (int step = 0; step < 100; ++step) {
            double t = step * 0.1;
            double x = -10.0 + t * 0.2;
            double y = b;
            
            // 计算偏转
            double distance_to_center = sqrt(x*x + y*y);
            if (distance_to_center < 3.0) {
                // 在黑洞附近，光线被强烈偏转
                double angle = atan2(y, x);
                angle += 0.1; // 偏转
                y = distance_to_center * sin(angle);
                x = distance_to_center * cos(angle);
            }
            
            path.push_back(Vec3(x, y, 0));
        }
        light_paths.push_back(path);
    }
    
    // 保存光线轨迹
    ofstream light_paths_file("output/educational/light_paths.csv");
    light_paths_file << "光线ID,x,y,z,参数b\n";
    
    for (size_t i = 0; i < light_paths.size(); ++i) {
        for (const auto& point : light_paths[i]) {
            light_paths_file << i << "," << point.x() << "," << point.y() 
                           << "," << point.z() << "," << impact_params[i] << "\n";
        }
    }
    light_paths_file.close();
    
    cout << "时空弯曲概念演示:" << endl;
    cout << "• 质量越大，时空弯曲越明显" << endl;
    cout << "• 光线沿着弯曲的时空传播，看起来像是被'吸引'" << endl;
    cout << "• 在黑洞附近，时空弯曲如此强烈，光线甚至可以环绕黑洞" << endl;
    cout << endl;
    
    cout << "实验验证:" << endl;
    cout << "• 引力波探测 (LIGO): 直接探测到时空的涟漪" << endl;
    cout << "• 脉冲星双星: 轨道衰减验证引力波辐射" << endl;
    cout << "• 重力探测号: 地球周围时空拖曳效应" << endl;
    cout << endl;
}

// 示例4.5: 黑洞观测史演示
void example_4_5_observation_history() {
    cout << "=== 示例4.5: 黑洞观测历史 ===" << endl;
    
    cout << "从理论预言到直接成像，人类对黑洞的认识历程:" << endl << endl;
    
    struct HistoricalEvent {
        int year;
        string event;
        string significance;
        double importance; // 1-5分
    };
    
    vector<HistoricalEvent> history = {
        {1783, "约翰·米歇尔提出'暗星'概念", "首次推测存在连光都无法逃脱的天体", 4},
        {1915, "爱因斯坦广义相对论", "为黑洞理论奠定基础", 5},
        {1916, "卡尔·史瓦西解", "精确计算出史瓦西半径", 5},
        {1967, "约翰·惠勒命名'黑洞'", "'黑洞'一词诞生", 3},
        {1971, "天鹅座X-1", "第一个被确认的黑洞候选体", 4},
        {1974, "脉冲星双星发现", "间接验证引力波理论", 4},
        {2015, "LIGO首次探测引力波", "直接探测黑洞合并", 5},
        {2019, "事件视界望远镜", "首次直接成像黑洞", 5},
        {2022, "银河系中心黑洞成像", "第二次黑洞成像", 4}
    };
    
    cout << setw(8) << "年份" << setw(30) << "事件" << setw(25) << "意义" << setw(10) << "重要性" << endl;
    cout << string(80, '-') << endl;
    
    ofstream history_file("output/educational/black_hole_history.csv");
    history_file << "年份,事件,意义,重要性\n";
    
    for (const auto& event : history) {
        cout << setw(8) << event.year << setw(30) << event.event.substr(0, 28) 
             << setw(25) << event.significance.substr(0, 23) << setw(10) << event.importance << endl;
        
        history_file << event.year << "," << event.event << "," << event.significance << "," << event.importance << "\n";
    }
    history_file.close();
    
    cout << endl;
    
    // 观测技术对比
    cout << "观测技术发展:" << endl;
    vector<string> technologies = {
        "光学望远镜", "射电望远镜", "X射线望远镜", "引力波探测器", "事件视界望远镜"
    };
    vector<double> resolutions = {0.1, 0.01, 0.001, 1e-10, 1e-6}; // 角秒
    vector<string> discoveries = {
        "恒星观测", "射电辐射", "高能辐射", "时空涟漪", "黑洞阴影"
    };
    
    cout << setw(20) << "技术" << setw(15) << "角分辨率(角秒)" << setw(20) << "主要发现" << endl;
    cout << string(60, '-') << endl;
    
    for (size_t i = 0; i < technologies.size(); ++i) {
        cout << setw(20) << technologies[i] << setw(15) << scientific << resolutions[i] 
             << setw(20) << discoveries[i] << endl;
    }
    
    cout << endl;
    cout << "未来展望:" << endl;
    cout << "• 空间引力波探测器 (LISA): 探测超大质量黑洞合并" << endl;
    cout << "• 下一代事件视界望远镜: 更高分辨率黑洞成像" << endl;
    cout << "• 脉冲星计时阵列: 探测宇宙背景引力波" << endl;
    cout << endl;
}

// 主函数
int main() {
    cout << "教育演示示例程序" << endl;
    cout << "================" << endl;
    cout << "设计用于教学和科普展示" << endl;
    cout << endl;
    
    try {
        example_4_1_einstein_prediction();
        example_4_2_black_hole_swallowing();
        example_4_3_classroom_lensing();
        example_4_4_spacetime_curvature();
        example_4_5_observation_history();
        
        cout << "所有教育演示完成！" << endl;
        cout << "请查看 output/educational/ 目录中的输出文件" << endl;
        cout << endl;
        cout << "使用建议:" << endl;
        cout << "• 这些示例适合高中和大学物理教学" << endl;
        cout << "• 可以配合可视化软件(如ParaView)查看结果" << endl;
        cout << "• 鼓励学生修改参数并观察变化" << endl;
        cout << "• 可以组织学生进行数据分析和解释" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}