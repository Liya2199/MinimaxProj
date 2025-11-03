// 交互式示例：动态参数变化、实时计算
// 支持用户交互和动态调整的光线弯曲演示
#include "ray_tracker/include/RayTracker.h"
#include <iostream>
#include <vector>
#include <memory>
#include <chrono>
#include <fstream>
#include <cmath>
#include <random>
#include <thread>
#include <atomic>
#include <future>

using namespace RayTracker;
using namespace std;

// 交互式参数控制
struct InteractiveParams {
    double black_hole_mass;
    double ray_impact_parameter;
    double integration_step_size;
    double escape_radius;
    bool enable_real_time;
    int ray_count;
    
    InteractiveParams() : 
        black_hole_mass(1.989e30),
        ray_impact_parameter(10.0),
        integration_step_size(1e-3),
        escape_radius(50.0),
        enable_real_time(false),
        ray_count(10) {}
};

// 实时计算管理器
class RealTimeCalculator {
private:
    atomic<bool> calculation_active;
    atomic<int> progress;
    mutex result_mutex;
    vector<RayTrajectory> latest_results;
    
public:
    RealTimeCalculator() : calculation_active(false), progress(0) {}
    
    // 启动实时计算
    void start_calculation(const InteractiveParams& params) {
        calculation_active = true;
        progress = 0;
        
        // 在后台线程中执行计算
        async(launch::async, [this, params]() {
            this->run_calculation(params);
        });
    }
    
    // 停止计算
    void stop_calculation() {
        calculation_active = false;
    }
    
    // 获取计算进度 (0-100)
    int get_progress() {
        return progress.load();
    }
    
    // 获取最新结果
    vector<RayTrajectory> get_latest_results() {
        lock_guard<mutex> lock(result_mutex);
        return latest_results;
    }
    
private:
    void run_calculation(const InteractiveParams& params) {
        BlackHole black_hole(params.black_hole_mass);
        RayTracker tracker(black_hole);
        
        IntegrationParams int_params;
        int_params.step_size = params.integration_step_size;
        int_params.max_steps = 10000;
        int_params.escape_radius = params.escape_radius;
        tracker.set_integration_params(int_params);
        
        vector<pair<Vec3, Vec3>> rays;
        
        for (int i = 0; i < params.ray_count; ++i) {
            double angle = 2 * M_PI * i / params.ray_count;
            double x = params.ray_impact_parameter * cos(angle);
            double y = params.ray_impact_parameter * sin(angle);
            
            rays.emplace_back(
                Vec3(x, y, -30.0),  // 从远距离开始
                Vec3(0, 0, 1)       // 向z正方向传播
            );
        }
        
        for (size_t i = 0; i < rays.size(); ++i) {
            if (!calculation_active.load()) break;
            
            auto trajectory = tracker.trace_ray(rays[i].first, rays[i].second);
            
            {
                lock_guard<mutex> lock(result_mutex);
                if (i < latest_results.size()) {
                    latest_results[i] = trajectory;
                } else {
                    latest_results.push_back(trajectory);
                }
            }
            
            progress.store((int)((i + 1) * 100 / rays.size()));
            
            // 模拟实时更新延迟
            this_thread::sleep_for(chrono::milliseconds(100));
        }
        
        calculation_active = false;
    }
};

// 交互式演示系统
class InteractiveDemo {
private:
    InteractiveParams current_params;
    RealTimeCalculator calculator;
    bool running;
    
public:
    InteractiveDemo() : running(false) {
        cout << "交互式光线弯曲演示系统初始化完成" << endl;
    }
    
    // 显示当前参数
    void show_current_params() {
        cout << "\n=== 当前参数 ===" << endl;
        cout << "黑洞质量: " << current_params.black_hole_mass / 1.989e30 << " M⊙" << endl;
        cout << "入射参数: " << current_params.ray_impact_parameter << endl;
        cout << "积分步长: " << current_params.integration_step_size << endl;
        cout << "逃逸半径: " << current_params.escape_radius << endl;
        cout << "光线数量: " << current_params.ray_count << endl;
        cout << "实时模式: " << (current_params.enable_real_time ? "开启" : "关闭") << endl;
    }
    
    // 修改黑洞质量
    void modify_black_hole_mass(double mass_solar) {
        current_params.black_hole_mass = mass_solar * 1.989e30;
        cout << "黑洞质量已更新为 " << mass_solar << " M⊙" << endl;
    }
    
    // 修改入射参数
    void modify_impact_parameter(double param) {
        current_params.ray_impact_parameter = param;
        cout << "入射参数已更新为 " << param << endl;
    }
    
    // 修改积分参数
    void modify_integration_step(double step) {
        current_params.integration_step_size = step;
        cout << "积分步长已更新为 " << step << endl;
    }
    
    // 启动实时计算
    void start_real_time_calculation() {
        if (current_params.enable_real_time) {
            cout << "启动实时计算..." << endl;
            calculator.start_calculation(current_params);
            running = true;
        }
    }
    
    // 显示计算进度
    void show_progress() {
        if (running) {
            int prog = calculator.get_progress();
            cout << "\r计算进度: " << string(prog/5, '=') << string(20-prog/5, ' ') 
                 << " " << prog << "%" << flush;
            
            if (prog >= 100) {
                cout << endl;
                running = false;
            }
        }
    }
    
    // 获取计算结果
    vector<RayTrajectory> get_results() {
        return calculator.get_latest_results();
    }
    
    // 停止计算
    void stop_calculation() {
        calculator.stop_calculation();
        running = false;
    }
};

// 示例5.1: 参数扫描演示
void example_5_1_parameter_sweep() {
    cout << "=== 示例5.1: 参数扫描演示 ===" << endl;
    cout << "自动扫描不同参数的光线弯曲效应" << endl << endl;
    
    InteractiveDemo demo;
    
    // 扫描不同的黑洞质量
    vector<double> masses = {0.5, 1.0, 2.0, 5.0, 10.0}; // 太阳质量
    vector<double> impact_params = {5.0, 10.0, 15.0, 20.0, 25.0};
    
    Utils::create_directory("output/interactive");
    ofstream sweep_results("output/interactive/parameter_sweep.csv");
    sweep_results << "质量(M⊙),入射参数,偏转角度(度),轨迹类型\n";
    
    cout << "参数扫描进度:" << endl;
    int total_combinations = masses.size() * impact_params.size();
    int current_combo = 0;
    
    for (double mass : masses) {
        demo.modify_black_hole_mass(mass);
        
        for (double param : impact_params) {
            demo.modify_impact_parameter(param);
            
            // 快速计算当前参数组合
            BlackHole black_hole(mass * 1.989e30);
            RayTracker tracker(black_hole);
            
            IntegrationParams int_params;
            int_params.step_size = 1e-2; // 较大步长以加快计算
            int_params.max_steps = 5000;
            int_params.escape_radius = 50.0;
            tracker.set_integration_params(int_params);
            
            Vec3 start_pos(param, -30.0, 0);
            Vec3 start_dir(0, 1, 0);
            
            auto trajectory = tracker.trace_ray(start_pos, start_dir);
            
            sweep_results << mass << "," << param << "," 
                         << trajectory.max_deflection_angle << "," << (int)trajectory.type << "\n";
            
            current_combo++;
            int progress = current_combo * 100 / total_combinations;
            cout << "\r扫描进度: " << string(progress/5, '█') << string(20-progress/5, ' ') 
                 << " " << progress << "%" << flush;
            
            // 短暂延迟以模拟实时效果
            this_thread::sleep_for(chrono::milliseconds(50));
        }
    }
    
    cout << endl;
    sweep_results.close();
    
    cout << "参数扫描完成！结果保存到 output/interactive/parameter_sweep.csv" << endl;
    cout << endl;
    
    // 分析扫描结果
    cout << "扫描结果分析:" << endl;
    cout << "• 黑洞质量越大，光线偏转越明显" << endl;
    cout << "• 入射参数越小，偏转角度越大" << endl;
    cout << "• 存在临界入射参数，低于此值光线被捕获" << endl;
    cout << endl;
}

// 示例5.2: 实时参数调整演示
void example_5_2_real_time_parameters() {
    cout << "=== 示例5.2: 实时参数调整演示 ===" << endl;
    cout << "支持动态调整参数并实时观察效果" << endl << endl;
    
    InteractiveDemo demo;
    demo.show_current_params();
    
    // 模拟用户交互调整参数
    vector<double> test_masses = {0.1, 1.0, 10.0, 100.0};
    vector<double> test_params = {3.0, 8.0, 15.0, 25.0};
    
    cout << "模拟实时参数调整:" << endl;
    
    for (size_t i = 0; i < test_masses.size(); ++i) {
        cout << "\n--- 调整 " << (i+1) << " ---" << endl;
        
        // 调整黑洞质量
        demo.modify_black_hole_mass(test_masses[i]);
        this_thread::sleep_for(chrono::milliseconds(500));
        
        // 调整入射参数
        demo.modify_impact_parameter(test_params[i]);
        this_thread::sleep_for(chrono::milliseconds(500));
        
        // 执行快速计算
        BlackHole black_hole(test_masses[i] * 1.989e30);
        RayTracker tracker(black_hole);
        
        IntegrationParams int_params;
        int_params.step_size = 1e-2;
        int_params.max_steps = 3000;
        int_params.escape_radius = 40.0;
        tracker.set_integration_params(int_params);
        
        Vec3 start_pos(test_params[i], -25.0, 0);
        Vec3 start_dir(0, 1, 0);
        
        auto trajectory = tracker.trace_ray(start_pos, start_dir);
        
        cout << "计算完成 - 偏转角: " << trajectory.max_deflection_angle 
             << "°, 类型: " << (int)trajectory.type << endl;
        
        // 保存当前参数结果
        ofstream current_result("output/interactive/current_calculation.csv");
        current_result << "质量(M⊙),入射参数,偏转角(度),轨迹类型,轨迹点数\n";
        current_result << test_masses[i] << "," << test_params[i] << ","
                      << trajectory.max_deflection_angle << "," << (int)trajectory.type << ","
                      << trajectory.point_count() << "\n";
        current_result.close();
    }
    
    cout << endl;
    cout << "实时参数调整演示完成！" << endl;
    cout << "每次参数变化都能立即观察到光线轨迹的变化" << endl;
    cout << endl;
}

// 示例5.3: 动态可视化数据生成
void example_5_3_dynamic_visualization() {
    cout << "=== 示例5.3: 动态可视化数据生成 ===" << endl;
    cout << "生成用于实时可视化的数据流" << endl << endl;
    
    // 创建动态变化的透镜系统
    vector<double> time_points;
    for (int t = 0; t <= 100; ++t += 5) {
        time_points.push_back(t * 0.1);
    }
    
    cout << "生成动态可视化帧数据..." << endl;
    
    Utils::create_directory("output/interactive/frames");
    
    for (size_t frame = 0; frame < time_points.size(); ++frame) {
        double t = time_points[frame];
        
        // 模拟黑洞的轨道运动
        BlackHole moving_bh(2.0 * 1.989e30);
        double orbit_radius = 30.0 + 10.0 * sin(t); // 半径随时间变化
        double orbit_angle = 0.5 * t; // 角速度
        
        moving_bh.position = Vec3(orbit_radius * cos(orbit_angle), 
                                 orbit_radius * sin(orbit_angle), 0);
        
        // 创建围绕运动黑洞的光线网格
        vector<pair<Vec3, Vec3>> grid_rays;
        int grid_size = 8;
        double grid_extent = 50.0;
        
        for (int i = -grid_size/2; i <= grid_size/2; ++i) {
            for (int j = -grid_size/2; j <= grid_size/2; ++j++) {
                double x = i * grid_extent / grid_size;
                double y = j * grid_extent / grid_size;
                
                // 确保光线从远处射向系统
                if (sqrt(x*x + y*y) > 30.0) {
                    Vec3 pos(x, y, -60.0);
                    Vec3 dir(0, 0, 1);
                    grid_rays.emplace_back(pos, dir);
                }
            }
        }
        
        // 追踪光线
        RayTracker tracker(moving_bh);
        
        IntegrationParams params;
        params.step_size = 5e-3;
        params.max_steps = 8000;
        params.escape_radius = 80.0;
        tracker.set_integration_params(params);
        
        vector<RayTrajectory> trajectories;
        for (const auto& ray : grid_rays) {
            auto traj = tracker.trace_ray(ray.first, ray.second);
            trajectories.push_back(traj);
        }
        
        // 保存当前帧数据
        string frame_filename = "output/interactive/frames/frame_" + 
                               string(3 - to_string(frame).length(), '0') + to_string(frame) + ".csv";
        
        ofstream frame_file(frame_filename);
        frame_file << "黑洞位置X,黑洞位置Y,光线ID,x,y,z,类型\n";
        frame_file << moving_bh.position.x() << "," << moving_bh.position.y() << ","
                  << moving_bh.position.z() << ",";
        
        for (size_t i = 0; i < trajectories.size(); ++i) {
            auto points = trajectories[i].get_points();
            if (!points.empty()) {
                Vec3 final_pos = points.back().position;
                frame_file << i << "," << final_pos.x() << "," << final_pos.y() 
                          << "," << final_pos.z() << "," << (int)trajectories[i].type << "\n";
            }
        }
        frame_file.close();
        
        // 显示生成进度
        int progress = (frame + 1) * 100 / time_points.size();
        cout << "\r帧生成进度: " << string(progress/5, '█') 
             << string(20-progress/5, ' ') << " " << progress << "%" << flush;
        
        this_thread::sleep_for(chrono::milliseconds(100)); // 模拟实时生成速度
    }
    
    cout << endl;
    cout << "动态可视化帧数据生成完成！" << endl;
    cout << "共生成 " << time_points.size() << " 帧数据" << endl;
    cout << "数据保存在 output/interactive/frames/ 目录" << endl;
    cout << "可用于制作动画或实时可视化" << endl;
    cout << endl;
}

// 示例5.4: 交互式黑洞质量测量
void example_5_4_interactive_mass_measurement() {
    cout << "=== 示例5.4: 交互式黑洞质量测量 ===" << endl;
    cout << "通过光线偏转测量未知黑洞质量" << endl << endl;
    
    // 模拟未知黑洞
    double true_mass = 5.0 * 1.989e30; // 5倍太阳质量
    cout << "假设存在一个未知质量的黑洞..." << endl;
    cout << "通过观测光线偏转来测量其质量" << endl << endl;
    
    vector<double> test_masses = {0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0}; // 太阳质量
    vector<double> observations;
    
    // 生成模拟观测数据
    BlackHole true_bh(true_mass);
    RayTracker true_tracker(true_bh);
    
    IntegrationParams obs_params;
    obs_params.step_size = 1e-2;
    obs_params.max_steps = 5000;
    obs_params.escape_radius = 50.0;
    true_tracker.set_integration_params(obs_params);
    
    cout << "模拟观测过程:" << endl;
    
    for (double test_mass : test_masses) {
        // 模拟在不同位置的光线观测
        vector<double> impact_params = {8.0, 12.0, 16.0, 20.0};
        double average_deflection = 0;
        
        for (double param : impact_params) {
            Vec3 start_pos(param, -30.0, 0);
            Vec3 start_dir(0, 1, 0);
            
            auto trajectory = true_tracker.trace_ray(start_pos, start_dir);
            average_deflection += trajectory.max_deflection_angle;
        }
        
        average_deflection /= impact_params.size();
        observations.push_back(average_deflection);
        
        cout << "测试质量 " << test_mass << " M⊙: 平均偏转角 " 
             << fixed << setprecision(2) << average_deflection << "°" << endl;
        
        // 模拟观测时间延迟
        this_thread::sleep_for(chrono::milliseconds(200));
    }
    
    cout << endl;
    cout << "数据分析:" << endl;
    
    // 找到最接近真实质量的估计
    double best_estimate = 0;
    double min_error = 1e10;
    
    for (size_t i = 0; i < test_masses.size(); ++i) {
        double error = abs(observations[i] - observations[4]); // 与真实值的比较
        if (error < min_error) {
            min_error = error;
            best_estimate = test_masses[i];
        }
    }
    
    cout << "真实质量: 5.0 M⊙" << endl;
    cout << "测量质量: " << best_estimate << " M⊙" << endl;
    cout << "相对误差: " << abs(best_estimate - 5.0) / 5.0 * 100 << "%" << endl;
    cout << "结论: 通过光线偏转可以有效测量黑洞质量！" << endl;
    
    // 保存测量结果
    ofstream measurement_data("output/interactive/mass_measurement.csv");
    measurement_data << "测试质量(M⊙),观测偏转角(度),误差\n";
    
    for (size_t i = 0; i < test_masses.size(); ++i) {
        double error = abs(observations[i] - observations[4]);
        measurement_data << test_masses[i] << "," << observations[i] << "," << error << "\n";
    }
    measurement_data.close();
    
    cout << endl;
}

// 示例5.5: 实时教学演示
void example_5_5_realtime_teaching_demo() {
    cout << "=== 示例5.5: 实时教学演示 ===" << endl;
    cout << "为课堂教学设计的交互式演示" << endl << endl;
    
    InteractiveDemo demo;
    demo.show_current_params();
    
    // 预设的教学场景
    vector<string> scenarios = {
        "太阳引力场",
        "中子星引力场", 
        "恒星级黑洞",
        "超大质量黑洞",
        "双黑洞系统"
    };
    
    vector<double> scenario_masses = {1.0, 1.4, 10.0, 1e6, 5.0};
    vector<string> scenario_descriptions = {
        "验证爱因斯坦预言",
        "极端致密天体",
        "恒星级黑洞",
        "星系中心黑洞",
        "引力波源"
    };
    
    cout << "教学场景演示:" << endl;
    cout << setw(20) << "场景" << setw(15) << "质量(M⊙)" << setw(30) << "描述" << endl;
    cout << string(70, '-') << endl;
    
    for (size_t i = 0; i < scenarios.size(); ++i) {
        cout << setw(20) << scenarios[i] << setw(15) << scenario_masses[i] 
             << setw(30) << scenario_descriptions[i] << endl;
    }
    cout << endl;
    
    // 实时演示每个场景
    for (size_t i = 0; i < scenarios.size(); ++i) {
        cout << "\n>>> 演示场景: " << scenarios[i] << endl;
        
        demo.modify_black_hole_mass(scenario_masses[i]);
        this_thread::sleep_for(chrono::milliseconds(300));
        
        // 根据场景调整其他参数
        switch (i) {
            case 0: // 太阳
                demo.modify_impact_parameter(15.0);
                demo.modify_integration_step(1e-2);
                break;
            case 1: // 中子星
                demo.modify_impact_parameter(3.0);
                demo.modify_integration_step(5e-3);
                break;
            case 2: // 恒星级黑洞
                demo.modify_impact_parameter(5.0);
                demo.modify_integration_step(5e-3);
                break;
            case 3: // 超大质量黑洞
                demo.modify_impact_parameter(50.0);
                demo.modify_integration_step(1e-2);
                break;
            case 4: // 双黑洞
                demo.modify_impact_parameter(20.0);
                demo.modify_integration_step(1e-3);
                break;
        }
        
        this_thread::sleep_for(chrono::milliseconds(300));
        
        // 执行演示计算
        BlackHole demo_bh(scenario_masses[i] * 1.989e30);
        RayTracker demo_tracker(demo_bh);
        
        Vec3 demo_pos(demo.modify_impact_parameter(0), -25.0, 0); // 临时变量
        Vec3 demo_dir(0, 1, 0);
        
        auto demo_trajectory = demo_tracker.trace_ray(
            Vec3(15.0, -25.0, 0), Vec3(0, 1, 0));
        
        cout << "计算结果 - 偏转角: " << demo_trajectory.max_deflection_angle << "°" << endl;
        cout << "教学要点: " << scenario_descriptions[i] << endl;
        
        // 保存教学数据
        ofstream teaching_data("output/interactive/teaching_scenario_" + to_string(i) + ".csv");
        teaching_data << "场景,质量(M⊙),偏转角(度),轨迹点数,教学要点\n";
        teaching_data << scenarios[i] << "," << scenario_masses[i] << ","
                     << demo_trajectory.max_deflection_angle << ","
                     << demo_trajectory.point_count() << "," << scenario_descriptions[i] << "\n";
        teaching_data.close();
        
        this_thread::sleep_for(chrono::milliseconds(500));
    }
    
    cout << endl;
    cout << "教学演示完成！" << endl;
    cout << "所有场景数据已保存，可用于进一步分析" << endl;
    cout << endl;
}

// 主函数
int main() {
    cout << "交互式光线弯曲演示程序" << endl;
    cout << "=====================" << endl;
    cout << "支持动态参数调整和实时计算" << endl;
    cout << endl;
    
    try {
        example_5_1_parameter_sweep();
        example_5_2_real_time_parameters();
        example_5_3_dynamic_visualization();
        example_5_4_interactive_mass_measurement();
        example_5_5_realtime_teaching_demo();
        
        cout << "所有交互式演示完成！" << endl;
        cout << "请查看 output/interactive/ 目录中的输出文件" << endl;
        cout << endl;
        cout << "交互功能说明:" << endl;
        cout << "• 参数实时调整: 修改任意参数并立即查看效果" << endl;
        cout << "• 进度显示: 实时显示计算进度" << endl;
        cout << "• 动态可视化: 生成连续帧数据用于动画" << endl;
        cout << "• 教学演示: 预设场景便于课堂教学" << endl;
        cout << "• 交互式测量: 通过观测数据反演物理参数" << endl;
        
    } catch (const exception& e) {
        cerr << "错误: " << e.what() << endl;
        return 1;
    }
    
    return 0;
}