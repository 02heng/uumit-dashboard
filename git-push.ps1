# UUMit Dashboard - Git Push Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "UUMit Dashboard - Git Push Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 尝试查找Git
$gitPaths = @(
    "C:\Program Files\Git\cmd\git.exe",
    "C:\Program Files (x86)\Git\cmd\git.exe",
    "$env:LOCALAPPDATA\Programs\Git\cmd\git.exe",
    "C:\Program Files\Git\bin\git.exe"
)

$gitExe = $null
foreach ($path in $gitPaths) {
    if (Test-Path $path) {
        $gitExe = $path
        break
    }
}

if (-not $gitExe) {
    # 尝试直接使用git命令
    try {
        $gitExe = (Get-Command git -ErrorAction Stop).Source
    } catch {
        Write-Host "错误: 未找到Git" -ForegroundColor Red
        Write-Host "请确保Git已安装并添加到PATH" -ForegroundColor Yellow
        Write-Host "下载Git: https://git-scm.com/download/win" -ForegroundColor Yellow
        exit 1
    }
}

Write-Host "使用Git: $gitExe" -ForegroundColor Green
Write-Host ""

# 检查是否已是Git仓库
if (Test-Path ".git") {
    Write-Host "[信息] 已存在Git仓库" -ForegroundColor Yellow
} else {
    Write-Host "[1/5] 初始化Git仓库..." -ForegroundColor Yellow
    & $gitExe init
}

Write-Host ""
Write-Host "[2/5] 添加文件..." -ForegroundColor Yellow
& $gitExe add .

Write-Host ""
Write-Host "[3/5] 提交..." -ForegroundColor Yellow
& $gitExe commit -m "Initial commit: UUMit Dashboard - Streamlit调试控制台"

Write-Host ""
Write-Host "[4/5] 设置主分支..." -ForegroundColor Yellow
& $gitExe branch -M main

Write-Host ""
Write-Host "[5/5] 准备推送..." -ForegroundColor Yellow
Write-Host ""
Write-Host "请手动执行以下命令推送到GitHub:" -ForegroundColor Cyan
Write-Host ""
Write-Host "  git remote add origin https://github.com/YOUR_USERNAME/uumit-dashboard.git" -ForegroundColor White
Write-Host "  git push -u origin main" -ForegroundColor White
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "提示: 请先在GitHub上创建仓库" -ForegroundColor Yellow
Write-Host "https://github.com/new" -ForegroundColor White
Write-Host "仓库名: uumit-dashboard" -ForegroundColor White
Write-Host "========================================" -ForegroundColor Cyan