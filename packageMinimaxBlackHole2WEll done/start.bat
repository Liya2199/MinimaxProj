@echo off
echo ========================================
echo    黑洞光线追踪系统 (Black Hole Ray Tracing System)
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.7或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查是否需要安装依赖
if not exist "requirements.txt" (
    echo 错误: 未找到requirements.txt文件
    pause
    exit /b 1
)

echo 检查依赖包...
python -c "import numpy, matplotlib, scipy, tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装依赖包...
    python install.py
    if %errorlevel% neq 0 (
        echo 安装失败，请手动运行: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

echo 启动黑洞光线追踪系统...
echo.

REM 启动主程序
python main_launcher.py %*

if %errorlevel% neq 0 (
    echo.
    echo 程序执行出错，请检查错误信息
    pause
)