@echo off
echo ========================================
echo UUMit 调试控制台启动脚本
echo ========================================
echo.

echo [1/3] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python
    pause
    exit /b 1
)

echo.
echo [2/3] 安装依赖...
pip install -r requirements.txt -q

echo.
echo [3/3] 启动应用...
echo 浏览器将自动打开 http://localhost:8501
echo 按 Ctrl+C 停止服务
echo.
streamlit run app.py

pause