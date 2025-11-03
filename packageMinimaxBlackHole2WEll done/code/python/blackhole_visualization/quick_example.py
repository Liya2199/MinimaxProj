"""
简单使用示例 - 黑洞可视化核心模块
展示最基本的使用方法
"""

from visualization_core import BlackHoleVisualization

# 创建黑洞可视化系统
print("创建黑洞可视化系统...")
vis = BlackHoleVisualization()

# 生成基本的黑洞可视化
print("生成黑洞可视化...")
result = vis.create_comprehensive_visualization(
    mass=1.0,      # 1个太阳质量
    save_output=True,
    filename_prefix="simple_example"
)

# 输出结果
print("生成完成！")
print("生成的文件:")
for name, path in result.items():
    print(f"  - {name}: {path}")

# 查看系统信息
print("\n系统信息:")
info = vis.get_system_info()
print(f"当前黑洞质量: {info['black_hole_params']['mass']} M☉")
print(f"事件视界半径: {info['black_hole_params']['schwarzschild_radius']:.3f} km")
print(f"色彩方案: {info['color_scheme']['name']}")

print("\n使用完成！")