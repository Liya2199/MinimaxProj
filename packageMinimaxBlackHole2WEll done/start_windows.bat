@echo off
chcp 65001 >nul
title 黑洞模拟系统 - Windows启动器

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║              🕳️  黑洞模拟系统 - Windows启动器               ║
echo ║              Black Hole Simulation System - Windows Launcher ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未检测到Python，请先安装Python 3.7或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python环境检测通过

REM 检查依赖包
echo 🔍 检查依赖包...
python -c "import numpy, matplotlib, tkinter" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  缺少必要的依赖包，正在自动安装...
    python -m pip install numpy matplotlib scipy
    if errorlevel 1 (
        echo ❌ 依赖包安装失败，请手动运行: pip install numpy matplotlib scipy
        pause
        exit /b 1
    )
    echo ✅ 依赖包安装完成
) else (
    echo ✅ 依赖包检查通过
)

REM 显示启动菜单
:menu
echo.
echo 请选择启动模式:
echo 1. 图形界面 (推荐)
echo 2. 命令行模式
echo 3. 演示模式
echo 4. 系统环境检查
echo 5. 快速启动向导
echo 6. 退出
echo.

set /p choice="请输入选择 (1-6): "

if "%choice%"=="1" goto gui_mode
if "%choice%"=="2" goto cli_mode
if "%choice%"=="3" goto demo_mode
if "%choice%"=="4" goto check_env
if "%choice%"=="5" goto quick_start
if "%choice%"=="6" goto exit
goto invalid_choice

:gui_mode
echo 🖥️  启动图形界面...
python blackhole_system_launcher.py --mode gui
if errorlevel 1 (
    echo ❌ 图形界面启动失败
    pause
)
goto menu

:cli_mode
echo 💻 启动命令行模式
set /p mass="请输入黑洞质量 (太阳质量，默认 1.0): "
if "%mass%"=="" set mass=1.0
python blackhole_system_launcher.py --mode cli --mass %mass%
if errorlevel 1 (
    echo ❌ 命令行模式启动失败
    pause
)
goto menu

:demo_mode
echo 🎭 启动演示模式...
python blackhole_system_launcher.py --demo
if errorlevel 1 (
    echo ❌ 演示模式启动失败
    pause
)
goto menu

:check_env
echo 🔍 启动系统环境检查...
python blackhole_system_launcher.py --check-env
pause
goto menu

:quick_start
echo 🚀 启动快速启动向导...
python quick_start.py
if errorlevel 1 (
    echo ❌ 快速启动失败
    pause
)
goto menu

:invalid_choice
echo ❌ 无效选择，请重新输入
goto menu

:exit
echo.
echo 👋 感谢使用黑洞模拟系统！
echo.
pause
exit /b 0