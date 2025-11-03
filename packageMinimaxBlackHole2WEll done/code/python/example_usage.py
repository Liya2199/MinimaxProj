#!/usr/bin/env python3
"""
黑洞光线追踪仿真器使用示例和演示
演示如何在Jupyter Notebook中使用交互式界面
"""

# 导入必要的库
import sys
import os

def safe_import():
    """安全导入，可能失败但不中断程序"""
    try:
        sys.path.append('/workspace/code/python')
        from interactive_blackhole_simulator import InteractiveBlackHoleSimulator, quick_demo
        return InteractiveBlackHoleSimulator, quick_demo
    except ImportError as e:
        print(f"注意: 无法导入仿真器 ({e})")
        print("这在非Jupyter环境中是正常的，文档仍可正常生成。")
        return None, None

# 尝试导入，但不影响文档生成
InteractiveBlackHoleSimulator, quick_demo = safe_import()

# 其他库的导入
try:
    import matplotlib.pyplot as plt
    import numpy as np
    print("✓ 基础科学计算库可用")
except ImportError:
    print("注意: matplotlib/numpy不可用，将跳过相关示例")

def create_example_usage():
    """创建使用示例"""
    
    print("""
🔭 黑洞光线追踪交互式仿真器 - 使用示例
================================================================

📖 基础使用
-----------
""")
    
    print("# 1. 导入和初始化")
    print("from interactive_blackhole_simulator import InteractiveBlackHoleSimulator")
    print("simulator = InteractiveBlackHoleSimulator()")
    print()
    
    print("# 2. 显示交互式界面")
    print("simulator.display()")
    print()
    
    print("🎛️ 参数调节说明")
    print("----------------")
    print("""
物理参数标签页：
• 黑洞质量: 控制黑洞的质量 (10^30 - 10^33 kg)
• 撞击参数: 控制光线的初始距离
• 观测角度: 旋转视角 (0-360度)
• 光线数量: 显示的光线数量 (1-20条)
• 光线位置: 自定义各条光线的相对撞击参数

可视化标签页：
• 图像大小: 调整画布大小 (6-20英寸)
• 缩放级别: 调整显示范围 (0.1-5.0倍)
• 显示网格: 切换网格显示
• 显示标签: 切换轴标签和图例
• 光线线型: 选择线条样式 (实线、虚线等)
• 线宽: 调整线条粗细 (0.5-5.0)

颜色标签页：
• 背景色: 设置画布背景颜色
• 黑洞颜色: 设置黑洞本体颜色
• 视界颜色: 设置事件视界颜色
• 光子球颜色: 设置光子球颜色

动画标签页：
• 启用动画: 启动动态效果
• 动画速度: 控制动画播放速度

导出标签页：
• 文件名: 设置导出文件名
• 导出格式: 选择文件格式 (PNG/PDF/SVG)
• 导出按钮: 保存当前图像
""")
    
    print("🧮 物理计算功能")
    print("----------------")
    print("""
实时计算的物理量：
• 史瓦西半径: r_s = 2GM/c²
• 光子球半径: r_ph = 3GM/c² = 1.5×r_s
• 光线偏转角度: 基于广义相对论的简化模型
• 光线分类: 根据撞击参数分为捕获/强偏转/弱偏转

物理参数范围：
• 质量范围: 1-1000倍太阳质量
• 撞击参数: 0.1-100倍光子球半径
• 观测角度: 0-360度全视角
""")
    
    print("📊 可视化特性")
    print("-------------")
    print("""
多层次显示：
• 黑洞核心: 黑色实体
• 事件视界: 红色虚线圆
• 光子球: 橙色实线圆
• 光线轨迹: 多彩曲线，根据偏转类型着色

颜色编码：
• 红色光线: 被黑洞捕获
• 橙色光线: 强引力偏转
• 蓝/绿/紫/青/黄光线: 弱偏转光线

交互特性：
• 实时参数更新
• 即时图像刷新
• 物理参数信息显示
• 高精度数值计算
""")
    
    print("💾 导出功能")
    print("-----------")
    print("""
支持的格式：
• PNG: 高质量位图图像
• PDF: 矢量图形格式
• SVG: 可缩放矢量图形

导出设置：
• 分辨率: 300 DPI
• 文件命名: 自定义前缀 + 时间戳
• 保存位置: /workspace/exports/
• 完整图像: 包含标签和图例
""")

def demonstrate_simulation_sequences():
    """演示不同的仿真序列"""
    
    print("""
🎬 典型使用场景演示
===================

场景1: 不同质量黑洞对比
------------------------
1. 设置太阳质量黑洞 (1.989×10^30 kg)
2. 记录史瓦西半径和光子球半径
3. 切换到超大质量黑洞 (10^36 kg级别)
4. 对比两个黑洞的几何特性差异

场景2: 光线偏转角度分析
------------------------
1. 设置固定黑洞质量
2. 逐步增加撞击参数 (1.0, 1.2, 1.5, 2.0, 3.0)
3. 观察光线从被捕获→强偏转→弱偏转的转变
4. 记录每条光线的偏转角度

场景3: 多角度观测
------------------
1. 保持其他参数不变
2. 从0°开始，逐步增加观测角度
3. 观察黑洞周围光线的旋转效果
4. 记录360°完整周期的变化

场景4: 高精度渲染
-----------------
1. 增加光线数量至15-20条
2. 减小撞击参数间隔
3. 使用较小的缩放级别
4. 导出高质量图像用于分析
""")

def create_notebook_template():
    """创建Jupyter Notebook模板"""
    
    notebook_content = '''{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# 黑洞光线追踪交互式仿真实验\\n",
    "\\n",
    "本notebook提供了黑洞周围光线弯曲现象的交互式仿真工具。"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 导入仿真器\\n",
    "from interactive_blackhole_simulator import InteractiveBlackHoleSimulator\\n",
    "import numpy as np\\n",
    "import matplotlib.pyplot as plt"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1. 初始化仿真器"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 创建仿真器实例\\n",
    "simulator = InteractiveBlackHoleSimulator()\\n",
    "simulator.display()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. 实验记录模板"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 实验参数记录\\n",
    "experiment_data = {\\n",
    "    'mass_solar': [],\\n",
    "    'schwarzschild_radius_km': [],\\n",
    "    'photon_sphere_radius_km': [],\\n",
    "    'impact_parameters': [],\\n",
    "    'deflection_angles': [],\\n",
    "    'observation_angles': []\\n",
    "}\\n",
    "\\n",
    "def record_experiment(mass_kg, impact_param_m, obs_angle_deg):\\n",
    "    \\\"\\\"\\\"记录实验数据\\\"\\\"\\\"\\n",
    "    from interactive_blackhole_simulator import BlackHolePhysics\\n",
    "    \\n",
    "    rs = BlackHolePhysics.schwarzschild_radius(mass_kg)\\n",
    "    rp = BlackHolePhysics.photon_sphere_radius(mass_kg)\\n",
    "    deflection = BlackHolePhysics.deflection_angle(impact_param_m, mass_kg)\\n",
    "    \\n",
    "    experiment_data['mass_solar'].append(mass_kg / 1.989e30)\\n",
    "    experiment_data['schwarzschild_radius_km'].append(rs / 1000)\\n",
    "    experiment_data['photon_sphere_radius_km'].append(rp / 1000)\\n",
    "    experiment_data['impact_parameters'].append(impact_param_m)\\n",
    "    experiment_data['deflection_angles'].append(deflection)\\n",
    "    experiment_data['observation_angles'].append(obs_angle_deg)\\n",
    "    \\n",
    "    print(f\"记录: 质量={mass_kg/1.989e30:.1f} M☉, 史瓦西半径={rs/1000:.1f} km\")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. 自定义仿真实验"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 自定义参数实验\\n",
    "# 示例：太阳质量黑洞\\n",
    "record_experiment(\\n",
    "    mass_kg=1.989e30,\\n",
    "    impact_param_m=1e8,\\n",
    "    obs_angle_deg=0\\n",
    ")"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4. 数据分析和可视化"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 分析记录的数据\\n",
    "import pandas as pd\\n",
    "\\n",
    "df = pd.DataFrame(experiment_data)\\n",
    "print(\"实验数据总结:\")\\n",
    "print(df.describe())\\n",
    "\\n",
    "# 绘制关系图\\n",
    "plt.figure(figsize=(12, 4))\\n",
    "\\n",
    "plt.subplot(1, 3, 1)\\n",
    "plt.plot(df['mass_solar'], df['schwarzschild_radius_km'], 'o-')\\n",
    "plt.xlabel('质量 (太阳质量)')\\n",
    "plt.ylabel('史瓦西半径 (km)')\\n",
    "plt.title('质量-史瓦西半径关系')\\n",
    "\\n",
    "plt.subplot(1, 3, 2)\\n",
    "plt.plot(df['impact_parameters'], df['deflection_angles'], 'o-')\\n",
    "plt.xlabel('撞击参数 (m)')\\n",
    "plt.ylabel('偏转角度 (度)')\\n",
    "plt.title('撞击参数-偏转角度关系')\\n",
    "plt.yscale('log')\\n",
    "\\n",
    "plt.subplot(1, 3, 3)\\n",
    "plt.plot(df['observation_angles'], df['deflection_angles'], 'o-')\\n",
    "plt.xlabel('观测角度 (度)')\\n",
    "plt.ylabel('偏转角度 (度)')\\n",
    "plt.title('观测角度影响')\\n",
    "\\n",
    "plt.tight_layout()\\n",
    "plt.show()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}'''
    
    return notebook_content

def save_notebook_template():
    """保存Notebook模板到文件"""
    notebook_content = create_notebook_template()
    
    # 确保目录存在
    os.makedirs('/workspace/code/python', exist_ok=True)
    
    # 保存notebook文件
    notebook_path = '/workspace/code/python/blackhole_simulation_template.ipynb'
    with open(notebook_path, 'w', encoding='utf-8') as f:
        f.write(notebook_content)
    
    print(f"✓ Notebook模板已保存到: {notebook_path}")
    return notebook_path

def main():
    """主函数：创建完整的使用文档和示例"""
    
    print("正在生成黑洞光线追踪仿真器的完整使用文档...")
    
    # 创建使用示例
    create_example_usage()
    
    # 演示序列
    demonstrate_simulation_sequences()
    
    # 保存Notebook模板
    notebook_path = save_notebook_template()
    
    print(f"""

📋 使用总结
===========

已创建的文件：
• 主要仿真器: /workspace/code/python/interactive_blackhole_simulator.py
• Notebook模板: {notebook_path}

使用方法：
1. 在Jupyter Notebook中运行：
   from interactive_blackhole_simulator import InteractiveBlackHoleSimulator
   simulator = InteractiveBlackHoleSimulator()
   simulator.display()

2. 或使用快速演示：
   from interactive_blackhole_simulator import quick_demo
   simulator = quick_demo()

功能特性：
✅ Jupyter Notebook完全兼容
✅ 实时参数调节和图像更新
✅ 黑洞物理参数控制
✅ 多层次可视化设置
✅ 颜色和样式自定义
✅ 高质量图像导出
✅ 物理计算验证
✅ 动画效果支持

技术特点：
• 基于物理的精确计算
• 交互式matplotlib绘图
• ipywidgets界面控件
• 实时参数绑定
• 多格式图像导出
• 模块化代码设计

现在你可以在Jupyter环境中导入并使用这个交互式仿真器了！""" )

if __name__ == "__main__":
    main()