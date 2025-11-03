#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
黑洞物理计算模块
实现黑洞物理参数的计算和转换
"""

import numpy as np
import math
from typing import Dict, List, Tuple, Optional

class BlackHolePhysics:
    """黑洞物理计算器"""
    
    def __init__(self):
        """初始化物理常数"""
        # 物理常数
        self.G = 6.67430e-11  # 引力常数 (m³ kg⁻¹ s⁻²)
        self.c = 299792458    # 光速 (m s⁻¹)
        self.M_sun = 1.989e30 # 太阳质量 (kg)
        self.k_B = 1.380649e-23  # 玻尔兹曼常数 (J K⁻¹)
        self.h = 6.62607015e-34  # 普朗克常数 (J s)
        self.sigma_sb = 5.670374419e-8  # 斯特藩-玻尔兹曼常数
        
        # 黑洞物理参数表
        self.black_hole_catalog = {
            'sagittarius_a': {
                'name': '人马座A*',
                'mass_msun': 4.3e6,
                'distance_pc': 8.15e3,
                'description': '银河系中心黑洞'
            },
            'm87': {
                'name': 'M87*',
                'mass_msun': 6.5e9,
                'distance_pc': 5.3e7,
                'description': '室女座星系团中心黑洞'
            },
            'cygnus_x1': {
                'name': '天鹅座X-1',
                'mass_msun': 21.2,
                'distance_pc': 1.86e3,
                'description': '第一个被确认的黑洞候选体'
            },
            'stellar_bh_1': {
                'name': '恒星质量黑洞 (典型)',
                'mass_msun': 10.0,
                'distance_pc': 1000.0,
                'description': '典型恒星质量黑洞'
            },
            'intermediate_bh': {
                'name': '中等质量黑洞',
                'mass_msun': 1e4,
                'distance_pc': 5000.0,
                'description': '中等质量黑洞'
            },
            'supermassive_bh': {
                'name': '超大质量黑洞 (典型)',
                'mass_msun': 1e9,
                'distance_pc': 1e8,
                'description': '典型超大质量黑洞'
            }
        }
    
    def mass_to_schwarzschild_radius(self, mass_kg: float) -> float:
        """
        将质量转换为史瓦西半径
        
        参数:
            mass_kg: 质量 (kg)
            
        返回:
            史瓦西半径 (m)
        """
        return 2 * self.G * mass_kg / (self.c**2)
    
    def radius_to_mass(self, schwarzschild_radius_m: float) -> float:
        """
        将史瓦西半径转换为质量
        
        参数:
            schwarzschild_radius_m: 史瓦西半径 (m)
            
        返回:
            质量 (kg)
        """
        return schwarzschild_radius_m * self.c**2 / (2 * self.G)
    
    def mass_to_schwarzschild_radius_scaled(self, mass_msun: float) -> float:
        """
        将太阳质量转换为史瓦西半径（以史瓦西半径为单位）
        
        参数:
            mass_msun: 质量（太阳质量单位）
            
        返回:
            史瓦西半径（史瓦西半径单位）
        """
        return mass_msun  # 在无量纲化单位中，史瓦西半径等于质量
    
    def photon_sphere_radius(self, mass_kg: float) -> float:
        """
        计算光子球半径
        
        参数:
            mass_kg: 质量 (kg)
            
        返回:
            光子球半径 (m)
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        return 1.5 * r_s
    
    def innermost_stable_circular_orbit(self, mass_kg: float) -> float:
        """
        计算最内层稳定圆轨道 (ISCO)
        
        参数:
            mass_kg: 质量 (kg)
            
        返回:
            ISCO半径 (m)
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        return 3 * r_s  # 非旋转黑洞的ISCO
    
    def tidal_radius(self, mass_kg: float, companion_mass_kg: float, 
                    separation_m: float) -> float:
        """
        计算潮汐半径
        
        参数:
            mass_kg: 黑洞质量 (kg)
            companion_mass_kg: 伴星质量 (kg)
            separation_m: 距离 (m)
            
       返回:
            潮汐半径 (m)
        """
        return separation_m * (mass_kg / (3 * companion_mass_kg))**(1/3)
    
    def accretion_disk_temperature(self, mass_kg: float, accretion_rate_kg_s: float, 
                                  radius_m: float) -> float:
        """
        计算吸积盘温度
        
        参数:
            mass_kg: 黑洞质量 (kg)
            accretion_rate_kg_s: 吸积率 (kg/s)
            radius_m: 半径 (m)
            
        返回:
            温度 (K)
        """
        # 简化的温度计算
        # T ~ (GM * dM/dt / (8πσr³))^(1/4)
        luminosity = self.G * mass_kg * accretion_rate_kg_s / radius_m
        temperature = (luminosity / (8 * np.pi * self.sigma_sb * radius_m**2))**(1/4)
        return temperature
    
    def gravitational_redshift(self, mass_kg: float, radius_m: float) -> float:
        """
        计算引力红移
        
        参数:
            mass_kg: 黑洞质量 (kg)
            radius_m: 半径 (m)
            
        返回:
            红移因子
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        
        if radius_m <= r_s:
            return float('inf')  # 事件视界内
            
        # 史瓦西红移
        redshift_factor = 1 / np.sqrt(1 - r_s / radius_m)
        return redshift_factor
    
    def light_deflection_angle(self, mass_kg: float, impact_parameter_m: float) -> float:
        """
        计算光线偏折角
        
        参数:
            mass_kg: 黑洞质量 (kg)
            impact_parameter_m: 碰撞参数 (m)
            
        返回:
            偏折角 (弧度)
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        
        # 广义相对论预测的偏折角
        # α ≈ 4GM/(c²b) = 2r_s/b
        if impact_parameter_m > 0:
            deflection = 2 * r_s / impact_parameter_m
            return deflection
        else:
            return np.pi  # 完全被捕获
    
    def hawking_temperature(self, mass_kg: float) -> float:
        """
        计算霍金温度
        
        参数:
            mass_kg: 黑洞质量 (kg)
            
        返回:
            霍金温度 (K)
        """
        hbar = self.h / (2 * np.pi)  # 约化普朗克常数
        
        # 霍金温度公式
        # T = ħc³/(8πGMk_B)
        temperature = (hbar * self.c**3) / (8 * np.pi * self.G * mass_kg * self.k_B)
        return temperature
    
    def evaporation_time(self, mass_kg: float) -> float:
        """
        计算黑洞蒸发时间
        
        参数:
            mass_kg: 黑洞质量 (kg)
            
        返回:
            蒸发时间 (秒)
        """
        # 简化的蒸发时间估算
        # t ~ (M³ / (3Hc⁴)) * (ħc²/(4πk_B²))²
        
        # 使用太阳质量黑洞的蒸发时间作为参考
        t_evap_sun = 2.1e67 * (self.M_sun**3)  # 大约2×10^67年
        
        # 对于其他质量
        t_evap = t_evap_sun * (mass_kg / self.M_sun)**3
        
        return t_evap
    
    def get_black_hole_info(self, name: str) -> Dict:
        """
        获取黑洞信息
        
        参数:
            name: 黑洞名称键
            
        返回:
            黑洞信息字典
        """
        if name not in self.black_hole_catalog:
            return None
            
        bh_data = self.black_hole_catalog[name]
        mass_kg = bh_data['mass_msun'] * self.M_sun
        
        # 计算物理参数
        info = bh_data.copy()
        info.update({
            'mass_kg': mass_kg,
            'schwarzschild_radius_m': self.mass_to_schwarzschild_radius(mass_kg),
            'photon_sphere_m': self.photon_sphere_radius(mass_kg),
            'isco_m': self.innermost_stable_circular_orbit(mass_kg),
            'hawking_temperature_k': self.hawking_temperature(mass_kg),
            'evaporation_time_years': self.evaporation_time(mass_kg) / (365.25 * 24 * 3600),
            'gravitational_redshift_surface': self.gravitational_redshift(mass_kg, 
                                                                     self.mass_to_schwarzschild_radius(mass_kg) * 1.01)
        })
        
        return info
    
    def create_mass_scale_comparison(self) -> Dict:
        """创建不同质量黑洞的规模比较"""
        masses_msun = [1, 10, 100, 1000, 1e4, 1e6, 1e9]
        comparison = {}
        
        for mass_msun in masses_msun:
            mass_kg = mass_msun * self.M_sun
            r_s = self.mass_to_schwarzschild_radius(mass_kg)
            
            comparison[mass_msun] = {
                'mass_kg': mass_kg,
                'radius_m': r_s,
                'radius_km': r_s / 1000,
                'photon_sphere_km': self.photon_sphere_radius(mass_kg) / 1000,
                'temperature_k': self.hawking_temperature(mass_kg),
                'evaporation_time_years': self.evaporation_time(mass_kg) / (365.25 * 24 * 3600)
            }
            
        return comparison
    
    def relativistic_mass_energy(self, rest_mass_kg: float) -> float:
        """
        计算相对论质能
        
        参数:
            rest_mass_kg: 静质量 (kg)
            
        返回:
            总能量 (J)
        """
        return rest_mass_kg * self.c**2
    
    def orbital_velocity_schwarzschild(self, radius_m: float, mass_kg: float) -> float:
        """
        计算史瓦西时空中的轨道速度
        
        参数:
            radius_m: 轨道半径 (m)
            mass_kg: 中心质量 (kg)
            
        返回:
            轨道速度 (m/s)
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        
        if radius_m <= r_s:
            return 0  # 在事件视界内
            
        # 史瓦西时空中的轨道速度
        v = self.c * np.sqrt(self.G * mass_kg / (radius_m * self.c**2))
        
        # 修正因子（考虑时空弯曲）
        v *= np.sqrt(r_s / (2 * radius_m))
        
        return v
    
    def time_dilation_factor(self, radius_m: float, mass_kg: float) -> float:
        """
        计算引力时间膨胀因子
        
        参数:
            radius_m: 半径 (m)
            mass_kg: 质量 (kg)
            
        返回:
            时间膨胀因子
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        
        if radius_m <= r_s:
            return float('inf')  # 事件视界内时间停止
            
        # 史瓦西时间膨胀
        dilation = 1 / np.sqrt(1 - r_s / radius_m)
        return dilation
    
    def cross_section_gravitational_lensing(self, mass_kg: float) -> float:
        """
        计算引力透镜有效截面
        
        参数:
            mass_kg: 黑洞质量 (kg)
            
        返回:
            透镜截面 (m²)
        """
        r_s = self.mass_to_schwarzschild_radius(mass_kg)
        
        # 引力透镜的临界碰撞参数
        b_critical = 2.6 * r_s  # 经验值
        
        return np.pi * b_critical**2
    
    def format_scientific_number(self, value: float, significant_digits: int = 3) -> str:
        """
        格式化科学计数法数字
        
        参数:
            value: 数值
            significant_digits: 有效数字位数
            
        返回:
            格式化后的字符串
        """
        if value == 0:
            return "0"
        elif abs(value) >= 1e-3 and abs(value) < 1e3:
            return f"{value:.{significant_digits}g}"
        else:
            return f"{value:.{significant_digits}e}"


def test_physics_calculator():
    """测试物理计算器"""
    print("测试黑洞物理计算器...")
    
    # 创建计算器
    physics = BlackHolePhysics()
    
    # 测试已知黑洞
    print("\n=== 已知黑洞参数 ===")
    for bh_name in ['sagittarius_a', 'm87', 'cygnus_x1']:
        info = physics.get_black_hole_info(bh_name)
        if info:
            print(f"\n{info['name']}:")
            print(f"  质量: {physics.format_scientific_number(info['mass_msun'])} M☉")
            print(f"  距离: {physics.format_scientific_number(info['distance_pc'])} pc")
            print(f"  史瓦西半径: {physics.format_scientific_number(info['schwarzschild_radius_m'])} m")
            print(f"  光子球: {physics.format_scientific_number(info['photon_sphere_m'])} m")
            print(f"  霍金温度: {physics.format_scientific_number(info['hawking_temperature_k'])} K")
            
    # 测试质量尺度比较
    print("\n=== 质量尺度比较 ===")
    comparison = physics.create_mass_scale_comparison()
    print(f"{'质量(M☉)':<12} {'半径(km)':<12} {'光子球(km)':<12} {'霍金温度(K)':<15}")
    print("-" * 60)
    for mass_msun, data in comparison.items():
        print(f"{physics.format_scientific_number(mass_msun):<12} "
              f"{physics.format_scientific_number(data['radius_km']):<12} "
              f"{physics.format_scientific_number(data['photon_sphere_km']):<12} "
              f"{physics.format_scientific_number(data['temperature_k']):<15}")
    
    # 测试特定计算
    print("\n=== 特定计算测试 ===")
    
    # 人马座A*的计算
    sag_mass = 4.3e6 * physics.M_sun
    print(f"人马座A*引力红移 (2r_s处): {physics.gravitational_redshift(sag_mass, 2*physics.mass_to_schwarzschild_radius(sag_mass)):.2f}")
    print(f"人马座A*时间膨胀 (2r_s处): {physics.time_dilation_factor(2*physics.mass_to_schwarzschild_radius(sag_mass), sag_mass):.2f}")
    
    # 光线偏折测试
    light_deflection = physics.light_deflection_angle(sag_mass, 10 * physics.mass_to_schwarzschild_radius(sag_mass))
    print(f"光线偏折角 (10r_s处): {np.degrees(light_deflection):.2f}°")
    
    return physics


if __name__ == "__main__":
    test_physics_calculator()