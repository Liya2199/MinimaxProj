#!/bin/bash
# 黑洞光线轨迹动画系统 - 快速启动脚本

echo "=========================================="
echo "  黑洞光线轨迹动画系统"
echo "=========================================="
echo ""

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python"
    exit 1
fi

# 检查必要文件
required_files=("config.py" "ray_tracer.py" "main_animation.py")
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "错误: 缺少必要文件 $file"
        exit 1
    fi
done

echo "请选择运行模式:"
echo "1) 图形界面 (推荐)"
echo "2) 命令行模式"  
echo "3) 运行示例程序"
echo "4) 系统测试"
echo "5) 查看帮助文档"
echo "0) 退出"
echo ""

read -p "请输入选项 (0-5): " choice

case $choice in
    1)
        echo "启动图形界面..."
        python3 gui_controller.py
        ;;
    2)
        echo "启动命令行模式..."
        echo "示例命令:"
        echo "  python3 main_animation.py --rays 30 --show"
        echo "  python3 main_animation.py --rays 20 --export-all"
        echo ""
        read -p "是否现在运行示例? (y/n): " run_demo
        if [ "$run_demo" = "y" ] || [ "$run_demo" = "Y" ]; then
            read -p "光线数量 (默认20): " rays
            rays=${rays:-20}
            python3 main_animation.py --rays $rays --show
        fi
        ;;
    3)
        echo "运行示例程序..."
        python3 examples.py
        ;;
    4)
        echo "运行系统测试..."
        python3 test_system.py
        ;;
    5)
        echo "显示帮助文档..."
        cat << EOF

=== 黑洞光线轨迹动画系统帮助 ===

主要功能:
- 基于广义相对论的光线追踪
- 实时光线轨迹动画
- 四种光线类型分类显示
- 多格式动画导出

使用方式:

1. 图形界面 (最简单):
   python3 gui_controller.py

2. 命令行模式:
   python3 main_animation.py --rays 30 --show
   python3 main_animation.py --rays 25 --export-all --output demo

3. 运行示例:
   python3 examples.py

4. 系统测试:
   python3 test_system.py

参数说明:
  --rays N      : 光线数量 (1-100)
  --fps N       : 动画帧率 (1-60)
  --duration N  : 动画时长 (1-30秒)
  --show        : 显示动画
  --export-all  : 导出所有格式
  --output NAME : 输出文件名

文件说明:
- ray_tracer.py      : 光线追踪引擎
- animation_renderer.py : 动画渲染
- export_utils.py    : 导出功能
- main_animation.py  : 主程序
- gui_controller.py  : 图形界面

更多详情请查看 README_ANIMATION.md

EOF
        ;;
    0)
        echo "退出程序"
        exit 0
        ;;
    *)
        echo "无效选项"
        exit 1
        ;;
esac