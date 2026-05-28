@echo off
echo ========================================
echo UUMit Dashboard - Git Push Script
echo ========================================
echo.

echo [1/5] 初始化Git仓库...
git init

echo.
echo [2/5] 添加文件...
git add .

echo.
echo [3/5] 提交...
git commit -m "Initial commit: UUMit Dashboard - Streamlit调试控制台"

echo.
echo [4/5] 设置主分支...
git branch -M main

echo.
echo [5/5] 请手动执行以下命令推送到GitHub:
echo.
echo   git remote add origin https://github.com/YOUR_USERNAME/uumit-dashboard.git
echo   git push -u origin main
echo.
echo ========================================
echo 提示: 请先在GitHub上创建仓库: https://github.com/new
echo 仓库名: uumit-dashboard
echo ========================================
pause