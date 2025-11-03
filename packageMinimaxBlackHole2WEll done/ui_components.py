#!/usr/bin/env python3
"""
用户界面组件
User Interface Components

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np
from pathlib import Path
import json
import threading
from typing import Dict, Any, Callable, Optional
import logging
from datetime import datetime

# 尝试导入可选的GUI库
try:
    import seaborn as sns
    sns.set_style("whitegrid")
except ImportError:
    pass


class MainWindow:
    """主窗口类"""
    
    def __init__(self, config: Dict[str, Any], simulation_callback: Callable):
        """
        初始化主窗口
        
        Args:
            config: 配置字典
            simulation_callback: 模拟回调函数
        """
        self.config = config
        self.simulation_callback = simulation_callback
        self.logger = logging.getLogger(__name__)
        
        # 创建主窗口
        self.root = tk.Tk()
        self.root.title("黑洞光线追踪系统 v1.0.0")
        self.root.geometry("1200x800")
        
        # 设置窗口图标（如果有的话）
        try:
            # self.root.iconbitmap("icon.ico")
            pass
        except:
            pass
        
        # 初始化变量
        self.current_results = None
        self.is_running = False
        self.progress_var = tk.DoubleVar()
        
        # 创建界面
        self.create_widgets()
        self.load_config_to_ui()
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_widgets(self):
        """创建界面组件"""
        # 创建主框架
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建笔记本控件（标签页）
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # 模拟参数标签页
        self.create_simulation_tab(notebook)
        
        # 可视化标签页
        self.create_visualization_tab(notebook)
        
        # 日志标签页
        self.create_log_tab(notebook)
        
        # 状态栏
        self.create_status_bar(main_frame)
        
        # 菜单栏
        self.create_menu_bar()
    
    def create_simulation_tab(self, notebook):
        """创建模拟参数标签页"""
        sim_frame = ttk.Frame(notebook)
        notebook.add(sim_frame, text="模拟参数")
        
        # 创建滚动框架
        canvas = tk.Canvas(sim_frame)
        scrollbar = ttk.Scrollbar(sim_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # 物理参数框架
        physics_frame = ttk.LabelFrame(scrollable_frame, text="物理参数", padding=10)
        physics_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # 黑洞质量
        ttk.Label(physics_frame, text="黑洞质量 (太阳质量):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.mass_var = tk.DoubleVar(value=1.0)
        mass_spinbox = ttk.Spinbox(physics_frame, from_=0.1, to=1000.0, increment=0.1, 
                                  textvariable=self.mass_var, width=15)
        mass_spinbox.grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 自旋参数
        ttk.Label(physics_frame, text="自旋参数 a:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.spin_var = tk.DoubleVar(value=0.0)
        spin_spinbox = ttk.Spinbox(physics_frame, from_=0.0, to=0.999, increment=0.001,
                                  textvariable=self.spin_var, width=15)
        spin_spinbox.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 观测距离
        ttk.Label(physics_frame, text="观测距离:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        self.distance_var = tk.DoubleVar(value=1.0)
        distance_spinbox = ttk.Spinbox(physics_frame, from_=0.1, to=100.0, increment=0.1,
                                      textvariable=self.distance_var, width=15)
        distance_spinbox.grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 模拟参数框架
        sim_params_frame = ttk.LabelFrame(scrollable_frame, text="模拟参数", padding=10)
        sim_params_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # 光线数量
        ttk.Label(sim_params_frame, text="光线数量:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.photons_var = tk.IntVar(value=1000)
        photons_spinbox = ttk.Spinbox(sim_params_frame, from_=100, to=100000, increment=100,
                                     textvariable=self.photons_var, width=15)
        photons_spinbox.grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 最大步数
        ttk.Label(sim_params_frame, text="最大积分步数:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.max_steps_var = tk.IntVar(value=10000)
        max_steps_spinbox = ttk.Spinbox(sim_params_frame, from_=1000, to=1000000, increment=1000,
                                       textvariable=self.max_steps_var, width=15)
        max_steps_spinbox.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 步长
        ttk.Label(sim_params_frame, text="积分步长:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        self.step_size_var = tk.DoubleVar(value=0.01)
        step_size_spinbox = ttk.Spinbox(sim_params_frame, from_=0.001, to=0.1, increment=0.001,
                                       textvariable=self.step_size_var, width=15)
        step_size_spinbox.grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 输出参数框架
        output_frame = ttk.LabelFrame(scrollable_frame, text="输出参数", padding=10)
        output_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # 输出格式
        ttk.Label(output_frame, text="输出格式:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.format_var = tk.StringVar(value="json")
        format_combo = ttk.Combobox(output_frame, textvariable=self.format_var,
                                   values=["json", "png", "pdf", "svg"], state="readonly", width=12)
        format_combo.grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        
        # 输出目录
        ttk.Label(output_frame, text="输出目录:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        output_frame_row1 = ttk.Frame(output_frame)
        output_frame_row1.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        
        self.output_dir_var = tk.StringVar(value="output")
        output_entry = ttk.Entry(output_frame_row1, textvariable=self.output_dir_var, width=20)
        output_entry.pack(side=tk.LEFT)
        
        ttk.Button(output_frame_row1, text="浏览", command=self.browse_output_dir).pack(side=tk.LEFT, padx=(5, 0))
        
        # 控制按钮框架
        control_frame = ttk.Frame(scrollable_frame)
        control_frame.pack(fill=tk.X, padx=5, pady=20)
        
        # 开始按钮
        self.start_button = ttk.Button(control_frame, text="开始模拟", command=self.start_simulation)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        # 停止按钮
        self.stop_button = ttk.Button(control_frame, text="停止", command=self.stop_simulation, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        # 保存配置按钮
        ttk.Button(control_frame, text="保存配置", command=self.save_config).pack(side=tk.LEFT, padx=5)
        
        # 加载配置按钮
        ttk.Button(control_frame, text="加载配置", command=self.load_config).pack(side=tk.LEFT, padx=5)
        
        # 进度条
        self.progress_bar = ttk.Progressbar(control_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(20, 0))
        
        # 打包滚动组件
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_visualization_tab(self, notebook):
        """创建可视化标签页"""
        viz_frame = ttk.Frame(notebook)
        notebook.add(viz_frame, text="可视化结果")
        
        # 创建matplotlib图形
        self.figure = Figure(figsize=(10, 8), dpi=100)
        self.subplot = self.figure.add_subplot(111)
        
        # 创建画布
        self.canvas = FigureCanvasTkAgg(self.figure, viz_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建工具栏
        toolbar_frame = ttk.Frame(viz_frame)
        toolbar_frame.pack(fill=tk.X)
        
        self.toolbar = NavigationToolbar2Tk(self.canvas, toolbar_frame)
        self.toolbar.update()
        
        # 可视化控制按钮
        control_viz_frame = ttk.Frame(viz_frame)
        control_viz_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(control_viz_frame, text="保存图像", command=self.save_visualization).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_viz_frame, text="清空图像", command=self.clear_visualization).pack(side=tk.LEFT, padx=5)
        
        # 颜色映射选择
        ttk.Label(control_viz_frame, text="颜色映射:").pack(side=tk.LEFT, padx=(20, 5))
        self.colormap_var = tk.StringVar(value="viridis")
        colormap_combo = ttk.Combobox(control_viz_frame, textvariable=self.colormap_var,
                                     values=["viridis", "plasma", "inferno", "magma", "hot", "cool", "spring"],
                                     state="readonly", width=10)
        colormap_combo.pack(side=tk.LEFT)
        colormap_combo.bind("<<ComboboxSelected>>", self.update_colormap)
    
    def create_log_tab(self, notebook):
        """创建日志标签页"""
        log_frame = ttk.Frame(notebook)
        notebook.add(log_frame, text="系统日志")
        
        # 日志文本框
        self.log_text = scrolledtext.ScrolledText(log_frame, height=20, state=tk.DISABLED)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 日志控制按钮
        log_control_frame = ttk.Frame(log_frame)
        log_control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(log_control_frame, text="清空日志", command=self.clear_log).pack(side=tk.LEFT, padx=5)
        ttk.Button(log_control_frame, text="保存日志", command=self.save_log).pack(side=tk.LEFT, padx=5)
        ttk.Button(log_control_frame, text="刷新", command=self.refresh_log).pack(side=tk.LEFT, padx=5)
        
        # 日志级别选择
        ttk.Label(log_control_frame, text="日志级别:").pack(side=tk.RIGHT, padx=(20, 5))
        self.log_level_var = tk.StringVar(value="INFO")
        log_level_combo = ttk.Combobox(log_control_frame, textvariable=self.log_level_var,
                                      values=["DEBUG", "INFO", "WARNING", "ERROR"], state="readonly", width=10)
        log_level_combo.pack(side=tk.RIGHT)
    
    def create_status_bar(self, parent):
        """创建状态栏"""
        self.status_frame = ttk.Frame(parent)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(self.status_frame, text="就绪")
        self.status_label.pack(side=tk.LEFT, padx=5, pady=2)
        
        # 进度信息
        self.progress_label = ttk.Label(self.status_frame, text="")
        self.progress_label.pack(side=tk.RIGHT, padx=5, pady=2)
    
    def create_menu_bar(self):
        """创建菜单栏"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="新建配置", command=self.new_config)
        file_menu.add_command(label="打开配置", command=self.load_config)
        file_menu.add_command(label="保存配置", command=self.save_config)
        file_menu.add_separator()
        file_menu.add_command(label="导入结果", command=self.import_results)
        file_menu.add_command(label="导出结果", command=self.export_results)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.on_closing)
        
        # 工具菜单
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="工具", menu=tools_menu)
        tools_menu.add_command(label="验证配置", command=self.validate_config)
        tools_menu.add_command(label="重置参数", command=self.reset_parameters)
        tools_menu.add_separator()
        tools_menu.add_command(label="批量处理", command=self.batch_processing)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="使用说明", command=self.show_help)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def load_config_to_ui(self):
        """将配置加载到UI控件"""
        # 物理参数
        self.mass_var.set(self.config.get('physics.mass', 1.0))
        self.spin_var.set(self.config.get('physics.spin', 0.0))
        self.distance_var.set(self.config.get('physics.distance', 1.0))
        
        # 模拟参数
        self.photons_var.set(self.config.get('simulation.photons', 1000))
        self.max_steps_var.set(self.config.get('simulation.max_steps', 10000))
        self.step_size_var.set(self.config.get('simulation.step_size', 0.01))
        
        # 输出参数
        self.format_var.set(self.config.get('output.format', 'json'))
        self.output_dir_var.set(self.config.get('output.directory', 'output'))
    
    def collect_config_from_ui(self) -> Dict[str, Any]:
        """从UI控件收集配置"""
        return {
            'physics': {
                'mass': self.mass_var.get(),
                'spin': self.spin_var.get(),
                'distance': self.distance_var.get()
            },
            'simulation': {
                'photons': self.photons_var.get(),
                'max_steps': self.max_steps_var.get(),
                'step_size': self.step_size_var.get()
            },
            'output': {
                'format': self.format_var.get(),
                'directory': self.output_dir_var.get()
            }
        }
    
    def start_simulation(self):
        """开始模拟"""
        if self.is_running:
            return
        
        # 收集配置
        config = self.collect_config_from_ui()
        
        # 验证配置
        if not self.validate_current_config(config):
            return
        
        # 更新UI状态
        self.is_running = True
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.progress_var.set(0)
        self.update_status("正在初始化模拟...")
        
        # 在新线程中运行模拟
        def run_simulation():
            try:
                self.update_progress(10)
                self.update_status("正在执行模拟...")
                
                # 调用模拟回调
                results = self.simulation_callback(config)
                
                self.update_progress(100)
                self.current_results = results
                
                # 更新UI
                self.root.after(0, self.simulation_completed, results)
                
            except Exception as e:
                self.root.after(0, self.simulation_failed, str(e))
        
        thread = threading.Thread(target=run_simulation)
        thread.daemon = True
        thread.start()
    
    def stop_simulation(self):
        """停止模拟"""
        self.is_running = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.update_status("模拟已停止")
        self.progress_var.set(0)
    
    def simulation_completed(self, results):
        """模拟完成回调"""
        self.is_running = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        
        self.update_status("模拟完成")
        self.log_message(f"模拟完成，成功追踪 {results.get('successful_rays', 0)} 条光线")
        
        # 更新可视化
        self.update_visualization(results)
        
        # 显示结果摘要
        self.show_results_summary(results)
    
    def simulation_failed(self, error_message):
        """模拟失败回调"""
        self.is_running = False
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        
        self.update_status("模拟失败")
        self.log_message(f"模拟失败: {error_message}")
        messagebox.showerror("模拟失败", f"模拟执行失败:\n{error_message}")
    
    def update_visualization(self, results):
        """更新可视化"""
        try:
            self.subplot.clear()
            
            if 'trajectories' in results and results['trajectories']:
                # 绘制轨迹
                trajectories = results['trajectories'][:10]  # 只显示前10条轨迹
                
                for i, traj in enumerate(trajectories):
                    if len(traj) > 0:
                        x_coords = [p[0] for p in traj]
                        y_coords = [p[1] for p in traj]
                        self.subplot.plot(x_coords, y_coords, alpha=0.7, linewidth=1)
                
                # 绘制黑洞
                black_hole_circle = plt.Circle((0, 0), 1.0, color='black', fill=True)
                self.subplot.add_patch(black_hole_circle)
                
                self.subplot.set_xlim(-10, 10)
                self.subplot.set_ylim(-10, 10)
                self.subplot.set_xlabel('X (史瓦西半径)')
                self.subplot.set_ylabel('Y (史瓦西半径)')
                self.subplot.set_title('黑洞光线轨迹')
                self.subplot.grid(True, alpha=0.3)
            else:
                self.subplot.text(0.5, 0.5, '暂无轨迹数据', 
                                ha='center', va='center', transform=self.subplot.transAxes)
            
            self.canvas.draw()
            
        except Exception as e:
            self.log_message(f"可视化更新失败: {e}")
    
    def update_colormap(self, event=None):
        """更新颜色映射"""
        # 这里可以实现颜色映射的更新逻辑
        pass
    
    def clear_visualization(self):
        """清空可视化"""
        self.subplot.clear()
        self.canvas.draw()
        self.current_results = None
    
    def save_visualization(self):
        """保存可视化图像"""
        if not self.current_results:
            messagebox.showwarning("警告", "请先运行模拟")
            return
        
        output_dir = Path(self.output_dir_var.get())
        output_dir.mkdir(parents=True, exist_ok=True)
        
        filename = filedialog.asksaveasfilename(
            initialdir=str(output_dir),
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("SVG files", "*.svg")]
        )
        
        if filename:
            try:
                self.figure.savefig(filename, dpi=300, bbox_inches='tight')
                self.log_message(f"图像已保存到: {filename}")
                messagebox.showinfo("成功", f"图像已保存到:\n{filename}")
            except Exception as e:
                messagebox.showerror("错误", f"保存失败:\n{e}")
    
    def log_message(self, message):
        """添加日志消息"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def clear_log(self):
        """清空日志"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def save_log(self):
        """保存日志"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.log_text.get(1.0, tk.END))
                messagebox.showinfo("成功", f"日志已保存到:\n{filename}")
            except Exception as e:
                messagebox.showerror("错误", f"保存失败:\n{e}")
    
    def refresh_log(self):
        """刷新日志"""
        # 这里可以实现从文件重新读取日志的逻辑
        pass
    
    def update_status(self, message):
        """更新状态栏"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
    
    def update_progress(self, value):
        """更新进度条"""
        self.progress_var.set(value)
        self.root.update_idletasks()
    
    def browse_output_dir(self):
        """浏览输出目录"""
        directory = filedialog.askdirectory(initialdir=self.output_dir_var.get())
        if directory:
            self.output_dir_var.set(directory)
    
    def validate_config(self):
        """验证配置"""
        config = self.collect_config_from_ui()
        
        # 基本验证
        if config['physics']['mass'] <= 0:
            messagebox.showerror("错误", "黑洞质量必须为正数")
            return False
        
        if not 0 <= config['physics']['spin'] < 1:
            messagebox.showerror("错误", "自旋参数必须在 [0, 1) 范围内")
            return False
        
        if config['simulation']['photons'] <= 0:
            messagebox.showerror("错误", "光线数量必须为正数")
            return False
        
        messagebox.showinfo("验证通过", "配置验证通过")
        return True
    
    def validate_current_config(self, config):
        """验证当前配置"""
        return self.validate_config()
    
    def reset_parameters(self):
        """重置参数"""
        self.load_config_to_ui()
        self.log_message("参数已重置为默认值")
    
    def new_config(self):
        """新建配置"""
        self.reset_parameters()
        self.log_message("新建配置")
    
    def save_config(self):
        """保存配置"""
        config = self.collect_config_from_ui()
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(config, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("成功", f"配置已保存到:\n{filename}")
                self.log_message(f"配置已保存到: {filename}")
            except Exception as e:
                messagebox.showerror("错误", f"保存失败:\n{e}")
    
    def load_config(self):
        """加载配置"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                # 更新UI
                self.config.update(config)
                self.load_config_to_ui()
                
                messagebox.showinfo("成功", f"配置已从以下文件加载:\n{filename}")
                self.log_message(f"配置已从 {filename} 加载")
            except Exception as e:
                messagebox.showerror("错误", f"加载失败:\n{e}")
    
    def import_results(self):
        """导入结果"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    results = json.load(f)
                
                self.current_results = results
                self.update_visualization(results)
                
                messagebox.showinfo("成功", f"结果已从以下文件导入:\n{filename}")
                self.log_message(f"结果已从 {filename} 导入")
            except Exception as e:
                messagebox.showerror("错误", f"导入失败:\n{e}")
    
    def export_results(self):
        """导出结果"""
        if not self.current_results:
            messagebox.showwarning("警告", "没有可导出的结果")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.current_results, f, indent=2, ensure_ascii=False)
                
                messagebox.showinfo("成功", f"结果已导出到:\n{filename}")
                self.log_message(f"结果已导出到: {filename}")
            except Exception as e:
                messagebox.showerror("错误", f"导出失败:\n{e}")
    
    def batch_processing(self):
        """批量处理"""
        messagebox.showinfo("功能开发中", "批量处理功能正在开发中...")
    
    def show_help(self):
        """显示帮助"""
        help_text = """
黑洞光线追踪系统使用说明

1. 基本操作:
   - 在"模拟参数"标签页中设置物理参数和模拟参数
   - 点击"开始模拟"按钮开始计算
   - 在"可视化结果"标签页中查看结果

2. 参数说明:
   - 黑洞质量: 以太阳质量为单位 (0.1 - 1000)
   - 自旋参数: 范围 0 - 0.999
   - 光线数量: 建议 1000-10000

3. 结果解释:
   - 蓝色线条表示光线的传播轨迹
   - 黑色圆圈表示黑洞的事件视界

4. 故障排除:
   - 如果模拟失败，请检查参数设置
   - 查看"系统日志"获取详细错误信息
        """
        
        # 创建帮助窗口
        help_window = tk.Toplevel(self.root)
        help_window.title("使用说明")
        help_window.geometry("600x400")
        
        help_text_widget = scrolledtext.ScrolledText(help_window, wrap=tk.WORD)
        help_text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        help_text_widget.insert(1.0, help_text)
        help_text_widget.config(state=tk.DISABLED)
    
    def show_about(self):
        """显示关于信息"""
        about_text = """
黑洞光线追踪系统 v1.0.0

作者: MiniMax AI
日期: 2025-10-30
许可证: MIT License

这是一个专门用于模拟黑洞周围光线传播的科学研究工具。
系统基于广义相对论和数值积分方法，能够精确计算光线在强引力场中的轨迹。

技术特性:
• 支持静态黑洞和旋转黑洞
• 多种数值积分算法
• 实时可视化显示
• 批处理模式支持
• 丰富的输出格式

感谢使用本系统！
        """
        
        messagebox.showinfo("关于", about_text.strip())
    
    def show_results_summary(self, results):
        """显示结果摘要"""
        summary = f"""
模拟结果摘要:

执行时间: {results.get('execution_time', 0):.2f} 秒
成功光线: {results.get('successful_rays', 0)}
失败光线: {results.get('failed_rays', 0)}
成功率: {(results.get('successful_rays', 0) / max(results.get('total_rays', 1), 1) * 100):.1f}%

详细信息请查看日志。
        """
        
        messagebox.showinfo("模拟完成", summary.strip())
        self.log_message("模拟完成，结果摘要已显示")
    
    def on_closing(self):
        """窗口关闭事件"""
        if self.is_running:
            if messagebox.askokcancel("退出", "模拟正在运行，确定要退出吗？"):
                self.stop_simulation()
                self.root.destroy()
        else:
            self.root.destroy()
    
    def run(self):
        """运行GUI"""
        self.root.mainloop()


def launch_gui(config: Dict[str, Any], simulation_callback: Callable) -> MainWindow:
    """
    启动图形用户界面
    
    Args:
        config: 初始配置
        simulation_callback: 模拟回调函数
    
    Returns:
        主窗口对象
    """
    # 设置matplotlib的中文字体（如果需要）
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False
    
    # 创建并运行GUI
    app = MainWindow(config, simulation_callback)
    app.run()
    
    return app


if __name__ == '__main__':
    # 测试GUI
    import tempfile
    
    def dummy_simulation(config):
        """模拟回调函数"""
        import time
        time.sleep(2)  # 模拟计算时间
        
        return {
            'successful_rays': 850,
            'failed_rays': 150,
            'total_rays': 1000,
            'execution_time': 2.1,
            'trajectories': [
                [(10, 0), (9.5, 0.5), (9.0, 1.0), (8.5, 1.5)],
                [(10, 0), (9.0, -0.5), (8.0, -1.0), (7.0, -1.5)]
            ]
        }
    
    # 测试配置
    test_config = {
        'physics': {'mass': 1.0, 'spin': 0.0},
        'simulation': {'photons': 1000, 'max_steps': 10000},
        'output': {'format': 'json'}
    }
    
    # 启动GUI
    print("启动GUI测试...")
    app = launch_gui(test_config, dummy_simulation)