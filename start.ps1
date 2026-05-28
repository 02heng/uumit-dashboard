# UUMit 调试控制台启动脚本

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "UUMit 调试控制台启动脚本" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查Python环境
Write-Host "[1/3] 检查Python环境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python版本: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "错误: 未找到Python，请先安装Python" -ForegroundColor Red
    exit 1
}

# 安装依赖
Write-Host ""
Write-Host "[2/3] 安装依赖..." -ForegroundColor Yellow
pip install -r requirements.txt -q

# 启动应用
Write-Host ""
Write-Host "[3/3] 启动应用..." -ForegroundColor Yellow
Write-Host "浏览器将自动打开 http://localhost:8501" -ForegroundColor Green
Write-Host "按 Ctrl+C 停止服务" -ForegroundColor Yellow
Write-Host ""
streamlit run app.py