@echo off
echo ====================================
echo 网球影片自动剪辑工具 - Windows安装脚本
echo ====================================

:: 检查Python版本
echo 正在检查Python版本...
python --version 2>nul
if %errorlevel% neq 0 (
    echo 错误: 未找到Python！请先安装Python 3.12.x
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

:: 显示Python版本
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo 当前Python版本: %PYTHON_VERSION%

:: 检查是否为推荐版本
echo %PYTHON_VERSION% | findstr /C:"3.12" >nul
if %errorlevel% neq 0 (
    echo 警告: 推荐使用Python 3.12.x以确保MediaPipe兼容性
    echo 当前版本可能导致依赖安装失败
    choice /C YN /M "是否继续安装"
    if errorlevel 2 exit /b 1
)

echo.
echo 正在安装Python依赖包...
echo ====================================

:: 升级pip
python -m pip install --upgrade pip

:: 安装依赖
python -m pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo 错误: 依赖安装失败！
    echo 常见解决方案:
    echo 1. 检查网络连接
    echo 2. 使用Python 3.12.x版本
    echo 3. 手动安装: pip install opencv-python numpy librosa moviepy lxml scipy matplotlib pydub mediapipe
    pause
    exit /b 1
)

echo.
echo ====================================
echo 安装完成！
echo ====================================
echo.
echo 使用方法:
echo   python tennis_editor.py your_video.mp4
echo.
echo 进阶选项:
echo   python tennis_editor.py your_video.mp4 -o output.mlt --min-duration 3.0
echo.
echo 配置文件: config.py
echo 说明文档: README.md
echo.
pause