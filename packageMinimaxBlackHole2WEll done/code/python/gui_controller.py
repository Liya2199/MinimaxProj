"""
图形用户界面模块
提供简单的GUI来控制光线轨迹动画系统
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import numpy as np
from typing import List, Optional
import threading
import os

from main_animation import RayAnimationSystem, create_demo_scene
from config import Config

class RayAnimationGUI:
    """光线轨迹动画GUI"""
    
    def __init__(self):
        """初始化GUI"""
        self.root = tk.Tk()
        self.root.title("黑洞光线轨迹动画系统")
        self.root.geometry("600x500")
        self.root.configure(bg='#2b2b2b')
        
        # 系统对象
        self.system = None
        self.animation_thread = None
        self.is_calculating = False
        
        # GUI变量
        self.num_rays_var = tk.IntVar(value=20)
        self.fps_var = tk.IntVar(value=20)
        self.duration_var = tk.DoubleVar(value=8.0)
        self.output_dir_var = tk.StringVar(value="./output")
        self.output_filename_var = tk.StringVar(value="ray_animation")
        
        # 光线参数变量
        self.source_distance_var = tk.DoubleVar(value=25.0)
        self.impact_param_min_var = tk.DoubleVar(value=0.5)
        self.impact_param_max_var = tk.DoubleVar(value=15.0)
        self.ray_angles_var = tk.StringVar(value="0")  # 逗号分隔的角度列表
        
        # 创建GUI
        self.create_widgets()
        
        # 状态栏
        self.create_status_bar()
    
    def create_widgets(self):
        """创建GUI组件"""
        # 创建Notebook（选项卡）
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 基础设置选项卡
        self.create_basic_settings_tab(notebook)
        
        # 光线参数选项卡
        self.create_ray_settings_tab(notebook)
        
        # 动画控制选项卡
        self.create_animation_control_tab(notebook)
        
        # 导出设置选项卡
        self.create_export_settings_tab(notebook)
        
        # 按钮框架
        self.create_button_frame()
    
    def create_basic_settings_tab(self, parent):
        """创建基础设置选项卡"""
        basic_frame = ttk.Frame(parent)
        parent.add(basic_frame, text="基础设置")
        
        # 系统信息
        info_frame = ttk.LabelFrame(basic_frame, text="系统信息", padding=10)
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(info_frame, text="史瓦西半径:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Label(info_frame, text="1.0").grid(row=0, column=1, sticky=tk.W, padx=(10,0), pady=2)
        
        ttk.Label(info_frame, text="黑洞质量:").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Label(info_frame, text="1.0").grid(row=1, column=1, sticky=tk.W, padx=(10,0), pady=2)
        
        # 光线数量
        rays_frame = ttk.LabelFrame(basic_frame, text="光线设置", padding=10)
        rays_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(rays_frame, text="光线数量:").grid(row=0, column=0, sticky=tk.W, pady=2)
        rays_spinbox = ttk.Spinbox(rays_frame, from_=1, to=100, width=10, textvariable=self.num_rays_var)
        rays_spinbox.grid(row=0, column=1, padx=(10,0), pady=2)
        
        # 预设场景
        preset_frame = ttk.LabelFrame(basic_frame, text="预设场景", padding=10)
        preset_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(preset_frame, text="演示场景", command=self.create_demo_scene).pack(side=tk.LEFT, padx=5)
        ttk.Button(preset_frame, text="多角度场景", command=self.create_multi_angle_scene).pack(side=tk.LEFT, padx=5)
        ttk.Button(preset_frame, text="密集光束", command=self.create_dense_beam).pack(side=tk.LEFT, padx=5)
    
    def create_ray_settings_tab(self, parent):
        """创建光线参数选项卡"""
        ray_frame = ttk.Frame(parent)
        parent.add(ray_frame, text="光线参数")
        
        # 光源设置
        source_frame = ttk.LabelFrame(ray_frame, text="光源设置", padding=10)
        source_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(source_frame, text="光源距离:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(source_frame, textvariable=self.source_distance_var, width=15).grid(row=0, column=1, padx=(10,0), pady=2)
        
        # 撞击参数范围
        impact_frame = ttk.LabelFrame(ray_frame, text="撞击参数", padding=10)
        impact_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(impact_frame, text="最小值:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(impact_frame, textvariable=self.impact_param_min_var, width=15).grid(row=0, column=1, padx=(10,0), pady=2)
        
        ttk.Label(impact_frame, text="最大值:").grid(row=1, column=0, sticky=tk.W, pady=2)
        ttk.Entry(impact_frame, textvariable=self.impact_param_max_var, width=15).grid(row=1, column=1, padx=(10,0), pady=2)
        
        # 自定义角度
        angle_frame = ttk.LabelFrame(ray_frame, text="自定义角度", padding=10)
        angle_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(angle_frame, text="角度列表 (度):").pack(anchor=tk.W)
        ttk.Entry(angle_frame, textvariable=self.ray_angles_var, width=50).pack(fill=tk.X, pady=2)
        ttk.Label(angle_frame, text="多个角度用逗号分隔，如: -30,-15,0,15,30").pack(anchor=tk.W)
    
    def create_animation_control_tab(self, parent):
        """创建动画控制选项卡"""
        anim_frame = ttk.Frame(parent)
        parent.add(anim_frame, text="动画控制")
        
        # 动画参数
        param_frame = ttk.LabelFrame(anim_frame, text="动画参数", padding=10)
        param_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(param_frame, text="帧率 (FPS):").grid(row=0, column=0, sticky=tk.W, pady=2)
        fps_spinbox = ttk.Spinbox(param_frame, from_=1, to=60, width=10, textvariable=self.fps_var)
        fps_spinbox.grid(row=0, column=1, padx=(10,0), pady=2)
        
        ttk.Label(param_frame, text="时长 (秒):").grid(row=1, column=0, sticky=tk.W, pady=2)
        duration_spinbox = ttk.Spinbox(param_frame, from_=1.0, to=30.0, increment=0.5, width=10, textvariable=self.duration_var)
        duration_spinbox.grid(row=1, column=1, padx=(10,0), pady=2)
        
        # 控制按钮
        control_frame = ttk.LabelFrame(anim_frame, text="动画控制", padding=10)
        control_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(control_frame, text="生成光线", command=self.generate_rays).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="播放动画", command=self.play_animation).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="静态图", command=self.show_static).pack(side=tk.LEFT, padx=5)
        
        # 进度条
        self.progress = ttk.Progressbar(anim_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, padx=5, pady=5)
    
    def create_export_settings_tab(self, parent):
        """创建导出设置选项卡"""
        export_frame = ttk.Frame(parent)
        parent.add(export_frame, text="导出设置")
        
        # 输出设置
        output_frame = ttk.LabelFrame(export_frame, text="输出设置", padding=10)
        output_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # 输出目录
        dir_frame = ttk.Frame(output_frame)
        dir_frame.pack(fill=tk.X, pady=2)
        ttk.Label(dir_frame, text="输出目录:").pack(side=tk.LEFT)
        ttk.Entry(dir_frame, textvariable=self.output_dir_var, width=40).pack(side=tk.LEFT, padx=(10,5))
        ttk.Button(dir_frame, text="浏览", command=self.browse_output_dir).pack(side=tk.LEFT)
        
        # 输出文件名
        filename_frame = ttk.Frame(output_frame)
        filename_frame.pack(fill=tk.X, pady=2)
        ttk.Label(filename_frame, text="文件名:").pack(side=tk.LEFT)
        ttk.Entry(filename_frame, textvariable=self.output_filename_var, width=50).pack(side=tk.LEFT, padx=(10,0))
        
        # 导出格式
        format_frame = ttk.LabelFrame(export_frame, text="导出格式", padding=10)
        format_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.export_vars = {
            'gif': tk.BooleanVar(value=True),
            'mp4': tk.BooleanVar(value=False),
            'png': tk.BooleanVar(value=True),
            'json': tk.BooleanVar(value=False),
            'report': tk.BooleanVar(value=True)
        }
        
        for fmt, var in self.export_vars.items():
            ttk.Checkbutton(format_frame, text=fmt.upper(), variable=var).pack(side=tk.LEFT, padx=10)
        
        # 导出按钮
        export_button_frame = ttk.Frame(export_frame)
        export_button_frame.pack(fill=tk.X, padx=5, pady=10)
        
        ttk.Button(export_button_frame, text="导出选中格式", command=self.export_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(export_button_frame, text="导出全部", command=self.export_all).pack(side=tk.LEFT, padx=5)
    
    def create_button_frame(self):
        """创建底部按钮框架"""
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(button_frame, text="初始化系统", command=self.initialize_system).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="帮助", command=self.show_help).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text="退出", command=self.root.quit).pack(side=tk.RIGHT, padx=5)
    
    def create_status_bar(self):
        """创建状态栏"""
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def update_status(self, message: str):
        """更新状态栏"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def initialize_system(self):
        """初始化系统"""
        try:
            self.update_status("初始化系统...")
            self.system = RayAnimationSystem()
            
            if self.system.initialize_system():
                self.update_status("系统初始化完成")
                messagebox.showinfo("成功", "系统初始化完成!")
            else:
                self.update_status("系统初始化失败")
                messagebox.showerror("错误", "系统初始化失败!")
        except Exception as e:
            self.update_status(f"初始化错误: {e}")
            messagebox.showerror("错误", f"初始化错误: {e}")
    
    def generate_rays(self):
        """生成光线"""
        if not self.system:
            messagebox.showerror("错误", "请先初始化系统!")
            return
        
        def generate_thread():
            try:
                self.is_calculating = True
                self.progress.start()
                self.update_status("生成光线...")
                
                # 获取参数
                num_rays = self.num_rays_var.get()
                source_distance = self.source_distance_var.get()
                impact_min = self.impact_param_min_var.get()
                impact_max = self.impact_param_max_var.get()
                
                # 生成撞击参数
                impact_parameters = np.linspace(impact_min, impact_max, num_rays)
                
                # 创建初始条件
                initial_conditions = self.system.ray_tracer.generate_initial_rays(
                    num_rays=num_rays,
                    source_distance=source_distance,
                    impact_parameters=impact_parameters
                )
                
                # 追踪光线
                self.system.create_custom_rays(initial_conditions)
                
                self.update_status(f"生成完成: {len(self.system.trajectories)} 条光线")
                messagebox.showinfo("完成", f"成功生成 {len(self.system.trajectories)} 条光线!")
                
            except Exception as e:
                self.update_status(f"生成失败: {e}")
                messagebox.showerror("错误", f"生成光线失败: {e}")
            finally:
                self.is_calculating = False
                self.progress.stop()
        
        if self.is_calculating:
            messagebox.showwarning("警告", "正在计算中，请等待...")
            return
        
        thread = threading.Thread(target=generate_thread)
        thread.daemon = True
        thread.start()
    
    def play_animation(self):
        """播放动画"""
        if not self.system or not self.system.trajectories:
            messagebox.showerror("错误", "请先生成光线!")
            return
        
        def play_thread():
            try:
                self.update_status("播放动画...")
                fps = self.fps_var.get()
                duration = self.duration_var.get()
                
                self.system.run_animation(fps, duration)
                self.update_status("动画播放完成")
                
            except Exception as e:
                self.update_status(f"播放失败: {e}")
                messagebox.showerror("错误", f"播放动画失败: {e}")
        
        thread = threading.Thread(target=play_thread)
        thread.daemon = True
        thread.start()
    
    def show_static(self):
        """显示静态图"""
        if not self.system or not self.system.trajectories:
            messagebox.showerror("错误", "请先生成光线!")
            return
        
        try:
            self.update_status("生成静态图...")
            self.system.show_static_plot()
            self.update_status("静态图显示完成")
        except Exception as e:
            self.update_status(f"显示失败: {e}")
            messagebox.showerror("错误", f"显示静态图失败: {e}")
    
    def export_selected(self):
        """导出选中格式"""
        if not self.system or not self.system.trajectories:
            messagebox.showerror("错误", "请先生成光线!")
            return
        
        try:
            # 确保输出目录存在
            output_dir = self.output_dir_var.get()
            os.makedirs(output_dir, exist_ok=True)
            
            # 准备导出格式
            export_formats = []
            if self.export_vars['gif'].get():
                export_formats.append('gif')
            if self.export_vars['mp4'].get():
                export_formats.append('mp4')
            if self.export_vars['png'].get():
                export_formats.append('png')
            if self.export_vars['json'].get():
                export_formats.append('json')
            if self.export_vars['report'].get():
                export_formats.append('md')
            
            if not export_formats:
                messagebox.showwarning("警告", "请选择至少一种导出格式!")
                return
            
            # 开始导出
            base_filename = os.path.join(output_dir, self.output_filename_var.get())
            fps = self.fps_var.get()
            duration = self.duration_var.get()
            
            self.update_status("开始导出...")
            results = self.system.export_all(base_filename, export_formats, fps, duration)
            
            # 显示结果
            success_count = sum(results.values())
            total_count = len(results)
            
            self.update_status(f"导出完成: {success_count}/{total_count} 成功")
            
            if success_count > 0:
                messagebox.showinfo("完成", f"成功导出 {success_count}/{total_count} 种格式!")
            else:
                messagebox.showerror("失败", "所有格式导出都失败了!")
                
        except Exception as e:
            self.update_status(f"导出失败: {e}")
            messagebox.showerror("错误", f"导出失败: {e}")
    
    def export_all(self):
        """导出全部格式"""
        self.export_vars['gif'].set(True)
        self.export_vars['mp4'].set(True)
        self.export_vars['png'].set(True)
        self.export_vars['json'].set(True)
        self.export_vars['report'].set(True)
        self.export_selected()
    
    def browse_output_dir(self):
        """浏览输出目录"""
        directory = filedialog.askdirectory(initialdir=self.output_dir_var.get())
        if directory:
            self.output_dir_var.set(directory)
    
    def create_demo_scene(self):
        """创建演示场景"""
        self.num_rays_var.set(25)
        self.source_distance_var.set(25.0)
        self.impact_param_min_var.set(0.8)
        self.impact_param_max_var.set(12.0)
        self.ray_angles_var.set("0")
        self.update_status("已设置为演示场景参数")
    
    def create_multi_angle_scene(self):
        """创建多角度场景"""
        self.num_rays_var.set(30)
        self.source_distance_var.set(25.0)
        self.impact_param_min_var.set(1.0)
        self.impact_param_max_var.set(10.0)
        self.ray_angles_var.set("-20,-10,0,10,20")
        self.update_status("已设置为多角度场景参数")
    
    def create_dense_beam(self):
        """创建密集光束"""
        self.num_rays_var.set(50)
        self.source_distance_var.set(30.0)
        self.impact_param_min_var.set(0.5)
        self.impact_param_max_var.set(8.0)
        self.ray_angles_var.set("0")
        self.update_status("已设置为密集光束参数")
    
    def show_help(self):
        """显示帮助信息"""
        help_text = """
黑洞光线轨迹动画系统使用说明：

基础设置：
- 光线数量：生成的光线总数（1-100）
- 预设场景：快速设置常用场景

光线参数：
- 光源距离：光源到黑洞的距离
- 撞击参数：光线到黑洞的最小距离范围
- 自定义角度：光线的入射角度

动画控制：
- 帧率：动画播放速度（FPS）
- 时长：动画总时长（秒）
- 生成光线：计算光线轨迹
- 播放动画：显示动态效果
- 静态图：显示轨迹图片

导出设置：
- 输出目录：保存文件的位置
- 导出格式：可选择GIF、MP4、PNG、JSON、报告等格式

注意事项：
- 首次使用需要初始化系统
- 生成光线可能需要一些时间
- 大数量光线可能影响性能
        """
        messagebox.showinfo("帮助", help_text)
    
    def run(self):
        """运行GUI"""
        self.root.mainloop()

def main():
    """主函数"""
    app = RayAnimationGUI()
    app.run()

if __name__ == "__main__":
    main()