#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
物理计算准确性验证测试
与理论值比较，验证黑洞物理计算的准确性
"""

import unittest
import numpy as np
import math
import sys
import os

# 添加代码路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../../code/python'))

from black_hole_physics import BlackHolePhysics

class TestPhysicsAccuracy(unittest.TestCase):
    """物理计算准确性测试类"""
    
    def setUp(self):
        """测试初始化"""
        self.physics = BlackHolePhysics()
        self.tolerance = 1e-6  # 精度容差
        
    def test_schwarzschild_radius_accuracy(self):
        """测试史瓦西半径计算的准确性"""
        print("\n=== 史瓦西半径计算准确性测试 ===")
        
        # 理论值与计算值比较
        test_cases = [
            (self.physics.M_sun, "太阳质量"),
            (4.3e6 * self.physics.M_sun, "人马座A*"),
            (6.5e9 * self.physics.M_sun, "M87*"),
            (10 * self.physics.M_sun, "典型恒星质量黑洞"),
            (21.2 * self.physics.M_sun, "天鹅座X-1")
        ]
        
        for mass, name in test_cases:
            calculated = self.physics.mass_to_schwarzschild_radius(mass)
            
            # 理论值：r_s = 2GM/c²
            expected = 2 * self.physics.G * mass / (self.physics.c ** 2)
            
            error = abs(calculated - expected) / expected
            print(f"{name}: 质量={mass:.2e}kg")
            print(f"  计算值: {calculated:.2e}m")
            print(f"  理论值: {expected:.2e}m") 
            print(f"  相对误差: {error:.2e}")
            
            self.assertLess(error, self.tolerance, 
                          f"{name}史瓦西半径计算误差过大")
    
    def test_photon_sphere_accuracy(self):
        """测试光子球半径计算的准确性"""
        print("\n=== 光子球半径计算准确性测试 ===")
        
        mass = self.physics.M_sun
        calculated = self.physics.photon_sphere_radius(mass)
        
        # 理论值：1.5 * r_s
        expected = 1.5 * self.physics.mass_to_schwarzschild_radius(mass)
        
        error = abs(calculated - expected) / expected
        print(f"质量: {mass:.2e}kg")
        print(f"计算值: {calculated:.2e}m")
        print(f"理论值: {expected:.2e}m")
        print(f"相对误差: {error:.2e}")
        
        self.assertLess(error, self.tolerance, "光子球半径计算误差过大")
    
    def test_isco_accuracy(self):
        """测试ISCO半径计算的准确性"""
        print("\n=== ISCO半径计算准确性测试 ===")
        
        mass = self.physics.M_sun
        calculated = self.physics.innermost_stable_circular_orbit(mass)
        
        # 非旋转黑洞理论值：3 * r_s
        expected = 3 * self.physics.mass_to_schwarzschild_radius(mass)
        
        error = abs(calculated - expected) / expected
        print(f"质量: {mass:.2e}kg")
        print(f"计算值: {calculated:.2e}m")
        print(f"理论值: {expected:.2e}m")
        print(f"相对误差: {error:.2e}")
        
        self.assertLess(error, self.tolerance, "ISCO半径计算误差过大")
    
    def test_gravitational_redshift_accuracy(self):
        """测试引力红移计算的准确性"""
        print("\n=== 引力红移计算准确性测试 ===")
        
        mass = self.physics.M_sun
        test_radii = [
            10 * self.physics.mass_to_schwarzschild_radius(mass),  # 远离黑洞
            5 * self.physics.mass_to_schwarzschild_radius(mass),   # 中等距离
            2 * self.physics.mass_to_schwarzschild_radius(mass),   # 接近视界
        ]
        
        for r in test_radii:
            calculated = self.physics.gravitational_redshift(mass, r)
            
            # 史瓦西红移理论值：1/sqrt(1 - r_s/r)
            expected = 1 / np.sqrt(1 - self.physics.mass_to_schwarzschild_radius(mass) / r)
            
            if calculated != float('inf'):  # 事件视界内
                error = abs(calculated - expected) / expected
                print(f"半径: {r:.2e}m")
                print(f"计算值: {calculated:.2e}")
                print(f"理论值: {expected:.2e}")
                print(f"相对误差: {error:.2e}")
                self.assertLess(error, self.tolerance, "引力红移计算误差过大")
            else:
                self.assertLessEqual(r, self.physics.mass_to_schwarzschild_radius(mass), 
                                   "半径应在事件视界内才返回无穷大")
    
    def test_light_deflection_accuracy(self):
        """测试光线偏折角计算的准确性"""
        print("\n=== 光线偏折角计算准确性测试 ===")
        
        mass = self.physics.M_sun
        test_impact_params = [
            100 * self.physics.mass_to_schwarzschild_radius(mass),
            50 * self.physics.mass_to_schwarzschild_radius(mass),
            10 * self.physics.mass_to_schwarzschild_radius(mass),
        ]
        
        for b in test_impact_params:
            calculated = self.physics.light_deflection_angle(mass, b)
            
            # 经典广义相对论预测：α ≈ 4GM/(c²b) = 2r_s/b
            expected = 2 * self.physics.mass_to_schwarzschild_radius(mass) / b
            
            error = abs(calculated - expected) / expected
            print(f"碰撞参数: {b:.2e}m")
            print(f"计算值: {calculated:.2e}弧度")
            print(f"理论值: {expected:.2e}弧度")
            print(f"相对误差: {error:.2e}")
            
            self.assertLess(error, self.tolerance, "光线偏折角计算误差过大")
    
    def test_physics_constants_consistency(self):
        """测试物理常数的内部一致性"""
        print("\n=== 物理常数一致性测试 ===")
        
        # 检查史瓦西半径关系
        mass = self.physics.M_sun
        r_s = self.physics.mass_to_schwarzschild_radius(mass)
        
        # 验证：r_s = 2GM/c²
        expected_rs = 2 * self.physics.G * mass / (self.physics.c ** 2)
        error = abs(r_s - expected_rs) / expected_rs
        
        print(f"太阳质量史瓦西半径一致性:")
        print(f"  直接计算: {r_s:.2e}m")
        print(f"  公式计算: {expected_rs:.2e}m")
        print(f"  相对误差: {error:.2e}")
        
        self.assertLess(error, self.tolerance, "史瓦西半径计算不一致")
    
    def test_mass_conversion_accuracy(self):
        """测试质量转换的准确性"""
        print("\n=== 质量转换准确性测试 ===")
        
        test_masses_msun = [1.0, 4.3e6, 6.5e9, 10.0, 21.2]
        
        for mass_msun in test_masses_msun:
            mass_kg = mass_msun * self.physics.M_sun
            
            # 转换为太阳质量再转换回来
            back_to_sun = self.physics.mass_to_solar_masses(mass_kg)
            
            error = abs(back_to_sun - mass_msun) / mass_msun
            print(f"原始质量: {mass_msun:.2e}M☉")
            print(f"转换后质量: {back_to_sun:.2e}M☉")
            print(f"相对误差: {error:.2e}")
            
            self.assertLess(error, self.tolerance, f"{mass_msun}M☉质量转换误差过大")
    
    def test_edge_case_behavior(self):
        """测试边界情况的行为"""
        print("\n=== 边界情况测试 ===")
        
        # 测试事件视界内的引力红移
        mass = self.physics.M_sun
        r_s = self.physics.mass_to_schwarzschild_radius(mass)
        
        # 在事件视界内应该返回无穷大
        inside_event_horizon = self.physics.gravitational_redshift(mass, r_s * 0.9)
        print(f"事件视界内红移: {inside_event_horizon}")
        self.assertEqual(inside_event_horizon, float('inf'), 
                        "事件视界内应该返回无穷大")
        
        # 测试零碰撞参数
        zero_deflection = self.physics.light_deflection_angle(mass, 0)
        print(f"零碰撞参数偏折: {zero_deflection}")
        self.assertEqual(zero_deflection, 0, "零碰撞参数应该返回0")
        
        # 测试负碰撞参数
        negative_deflection = self.physics.light_deflection_angle(mass, -1000)
        print(f"负碰撞参数偏折: {negative_deflection}")
        self.assertEqual(negative_deflection, 0, "负碰撞参数应该返回0")

def run_physics_accuracy_tests():
    """运行所有物理准确性测试"""
    print("开始物理计算准确性验证测试...")
    
    # 创建测试套件
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPhysicsAccuracy)
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 输出测试结果摘要
    print("\n" + "="*60)
    print("物理准确性测试结果摘要")
    print("="*60)
    print(f"总测试数: {result.testsRun}")
    print(f"成功测试数: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"失败测试数: {len(result.failures)}")
    print(f"错误测试数: {len(result.errors)}")
    
    if result.failures:
        print("\n失败的测试:")
        for test, traceback in result.failures:
            print(f"  - {test}")
    
    if result.errors:
        print("\n错误的测试:")
        for test, traceback in result.errors:
            print(f"  - {test}")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_physics_accuracy_tests()
    exit(0 if success else 1)