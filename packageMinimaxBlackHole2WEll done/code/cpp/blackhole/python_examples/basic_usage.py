#!/usr/bin/env python3
"""
黑洞物理引擎Python示例脚本
展示C++物理引擎的Python绑定使用方法
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# 尝试导入黑洞物理引擎
try:
    import blackhole_physics
    print("✓ 黑洞物理引擎Python绑定加载成功")
except ImportError as e:
    print(f"✗ 无法加载黑洞物理引擎: {e}")
    print("请先编译C++模块：")
    print("  cd code/cpp/blackhole")
    print("  mkdir build && cd build")
    print("  cmake .. -DPython_EXECUTABLE=$(which python3)")
    print("  make blackhole_physics")
    sys.exit(1)

def setup_matplotlib():
    """设置matplotlib绘图环境"""
    plt.style.use('seaborn-v0_8')
    plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False

def test_basic_functionality():
    """测试基本功能"""
    print("\n=== 基本功能测试 ===")
    
    # 创建引擎
    engine = blackhole_physics.create_engine(1.0)  # 1太阳质量
    print("✓ 创建黑洞引擎成功")
    
    # 配置参数
    config = {
        'black_hole_mass': 1.0,
        'tolerance': 1e-10,
        'initial_step': 1e-3,
        'adaptive_stepping': True,
        'energy_conservation': True
    }
    blackhole_physics.set_config(engine, config)
    print("✓ 配置参数设置成功")
    
    # 获取配置
    current_config = blackhole_physics.get_config(engine)
    print(f"✓ 当前配置: {current_config}")
    
    # 清理
    blackhole_physics.destroy_engine(engine)
    print("✓ 引擎清理完成")

def test_metric_computation():
    """测试度规计算"""
    print("\n=== 度规计算测试 ===")
    
    engine = blackhole_physics.create_engine(1.0)
    
    # 计算度规张量
    r, theta = 10.0, np.pi/2.0
    metric = blackhole_physics.compute_metric(engine, r, theta)
    print(f"✓ 度规张量计算成功: 形状 {metric.shape}")
    
    # 计算逆度规张量
    inverse_metric = blackhole_physics.compute_inverse_metric(engine, r, theta)
    print(f"✓ 逆度规张量计算成功: 形状 {inverse_metric.shape}")
    
    # 关键半径
    rs = blackhole_physics.get_schwarzschild_radius(engine)
    r_photon = blackhole_physics.get_photon_sphere_radius(engine)
    
    print(f"✓ 施瓦西半径: {rs:.3f}")
    print(f"✓ 光子球半径: {r_photon:.3f}")
    
    blackhole_physics.destroy_engine(engine)

def test_geodesic_computation():
    """测试测地线计算"""
    print("\n=== 测地线计算测试 ===")
    
    engine = blackhole_physics.create_engine(1.0)
    
    # 定义初始状态
    initial_state = {
        'position': [0.0, 20.0, np.pi/2.0, 0.0],  # t, r, θ, φ
        'velocity': [1.0, 0.0, 0.0, 0.05],        # dt/dλ, dr/dλ, dθ/dλ, dφ/dλ
        'affine_parameter': 0.0
    }
    
    # 计算测地线
    final_state = blackhole_physics.compute_geodesic(engine, initial_state, 50.0)
    print("✓ 测地线计算成功")
    print(f"  最终位置: {final_state['position']}")
    print(f"  最终速度: {final_state['velocity']}")
    print(f"  仿射参数: {final_state['affine_parameter']}")
    
    # 计算守恒量
    energy = blackhole_physics.compute_conserved_energy(engine, final_state)
    ang_momentum = blackhole_physics.compute_conserved_angular_momentum(engine, final_state)
    
    print(f"✓ 守恒能量: {energy:.6f}")
    print(f"✓ 守恒角动量: {ang_momentum:.6f}")
    
    blackhole_physics.destroy_engine(engine)

def test_light_ray_computation():
    """测试光线轨迹计算"""
    print("\n=== 光线轨迹计算测试 ===")
    
    engine = blackhole_physics.create_engine(1.0)
    
    # 测试不同冲击参数
    impact_parameters = [2.0, 3.0, 5.0, 8.0]
    
    for b in impact_parameters:
        try:
            ray = blackhole_physics.compute_light_ray(engine, b, 30.0, 1.0)
            print(f"✓ 冲击参数 b={b}: 计算了 {len(ray)} 个点")
        except Exception as e:
            print(f"✗ 冲击参数 b={b}: 计算失败 - {e}")
    
    blackhole_physics.destroy_engine(engine)

def test_unit_conversion():
    """测试单位转换"""
    print("\n=== 单位转换测试 ===")
    
    engine = blackhole_physics.create_engine(1.0)
    
    # 质量转换
    mass_value, mass_unit = blackhole_physics.convert_mass_to_solar_units(engine, 1.0)
    print(f"✓ 质量转换: 1.0 几何单位 = {mass_value:.2e} {mass_unit}")
    
    # 长度转换
    length_value, length_unit = blackhole_physics.convert_length_to_km(engine, 1.0)
    print(f"✓ 长度转换: 1.0 几何单位 = {length_value:.2e} {length_unit}")
    
    # 时间转换
    time_value, time_unit = blackhole_physics.convert_time_to_seconds(engine, 1.0)
    print(f"✓ 时间转换: 1.0 几何单位 = {time_value:.2e} {time_unit}")
    
    blackhole_physics.destroy_engine(engine)

def visualize_photon_sphere():
    """可视化光子球"""
    print("\n=== 光子球可视化 ===")
    
    setup_matplotlib()
    
    # 创建不同质量的引擎
    masses = [0.1, 1.0, 10.0]  # 太阳质量倍数
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    for i, mass in enumerate(masses):
        engine = blackhole_physics.create_engine(mass)
        
        rs = blackhole_physics.get_schwarzschild_radius(engine)
        r_photon = blackhole_physics.get_photon_sphere_radius(engine)
        
        ax = axes[i]
        
        # 绘制黑洞、光子球和事件视界
        bh_circle = Circle((0, 0), rs, color='black', label='事件视界')
        photon_circle = Circle((0, 0), r_photon, fill=False, 
                             color='orange', linewidth=2, label='光子球')
        
        ax.add_patch(bh_circle)
        ax.add_patch(photon_circle)
        
        ax.set_xlim(-r_photon*1.2, r_photon*1.2)
        ax.set_ylim(-r_photon*1.2, r_photon*1.2)
        ax.set_aspect('equal')
        ax.set_title(f'黑洞 (M={mass} M☉)')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        blackhole_physics.destroy_engine(engine)
    
    plt.tight_layout()
    plt.savefig('/workspace/charts/photon_sphere_comparison.png', dpi=300, bbox_inches='tight')
    print("✓ 光子球对比图已保存到 /workspace/charts/photon_sphere_comparison.png")
    
    plt.close()

def benchmark_computation():
    """性能基准测试"""
    print("\n=== 性能基准测试 ===")
    
    import time
    
    engine = blackhole_physics.create_engine(1.0)
    
    # 测试测地线计算性能
    num_runs = 100
    times = []
    
    initial_state = {
        'position': [0.0, 10.0, np.pi/2.0, 0.0],
        'velocity': [1.0, 0.0, 0.0, 0.1],
        'affine_parameter': 0.0
    }
    
    start_time = time.time()
    
    for i in range(num_runs):
        run_start = time.time()
        blackhole_physics.compute_geodesic(engine, initial_state, 10.0)
        run_time = time.time() - run_start
        times.append(run_time)
    
    total_time = time.time() - start_time
    avg_time = np.mean(times)
    std_time = np.std(times)
    
    print(f"✓ 运行 {num_runs} 次测地线计算")
    print(f"  总时间: {total_time:.3f} 秒")
    print(f"  平均时间: {avg_time*1000:.2f} ± {std_time*1000:.2f} 毫秒")
    print(f"  每秒计算量: {num_runs/total_time:.1f} 次")
    
    blackhole_physics.destroy_engine(engine)

def main():
    """主函数"""
    print("黑洞物理引擎Python示例")
    print("=" * 50)
    
    try:
        # 基本功能测试
        test_basic_functionality()
        
        # 度规计算测试
        test_metric_computation()
        
        # 测地线计算测试
        test_geodesic_computation()
        
        # 光线轨迹测试
        test_light_ray_computation()
        
        # 单位转换测试
        test_unit_conversion()
        
        # 可视化
        visualize_photon_sphere()
        
        # 性能基准测试
        benchmark_computation()
        
        print("\n" + "=" * 50)
        print("✓ 所有测试完成！")
        
    except Exception as e:
        print(f"\n✗ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()