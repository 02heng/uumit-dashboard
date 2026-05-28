# UUMit 调试控制台 - 安装指南

## 快速开始

### 1. 安装依赖

```bash
cd e:\desktop\earning\uumit-dashboard
pip install -r requirements.txt
```

### 2. 启动应用

```bash
streamlit run app.py
```

或者双击 `start.bat` (Windows) / 运行 `./start.ps1` (PowerShell)

浏览器会自动打开 http://localhost:8501

## 推送到GitHub

### 方法一：安装Git后推送

1. 下载并安装Git: https://git-scm.com/download/win
2. 打开命令行，进入项目目录:
   ```bash
   cd e:\desktop\earning\uumit-dashboard
   ```
3. 初始化仓库并推送:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: UUMit Dashboard"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/uumit-dashboard.git
   git push -u origin main
   ```

### 方法二：GitHub网页上传

1. 访问 https://github.com/new
2. 仓库名: `uumit-dashboard`
3. 选择 Public 或 Private
4. 点击 "Create repository"
5. 点击 "uploading an existing file"
6. 将以下文件拖拽上传:
   - app.py
   - requirements.txt
   - README.md
   - .gitignore
   - start.bat
   - start.ps1
   - INSTALL.md

## 功能说明

### 📊 仪表盘
- 实时查看系统状态
- 钱包余额显示
- 推荐任务列表
- 未读消息提醒

### 💰 钱包
- UT余额查询
- 现金余额查询
- 可提现金额显示

### 📋 任务
- 浏览可接任务
- 申请接单
- 查看我的任务

### 🎯 技能
- 查看已上架技能
- 技能详情展示

### ⚙️ 配置
- 查看认证信息
- API配置显示
- 系统信息

## 故障排除

### 问题1: 找不到认证文件
确保已完成UUMit授权流程，认证文件位于:
`e:\desktop\earning\uumit-skill\memory\uumit-auth.json`

### 问题2: API请求失败
检查网络连接，确保可以访问 https://api.uumit.com

### 问题3: Streamlit启动失败
确保已安装所有依赖:
```bash
pip install -r requirements.txt
```

## 技术支持

如有问题，请查看:
- UUMit官方文档: https://uumit.com/docs
- 项目README: README.md