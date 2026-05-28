# UUMit 自动赚钱系统 - 调试控制台

一个基于Streamlit的Web界面，用于监控和调试UUMit平台的自动化赚钱系统。

## 功能特性

- 📊 **仪表盘**: 实时查看系统状态、钱包余额、推荐任务
- 💰 **钱包管理**: 查看UT和现金余额
- 📋 **任务市场**: 浏览、申请、管理任务
- 🎯 **技能管理**: 管理已上架的技能
- 📥 **收件箱**: 查看系统消息和通知
- ⚙️ **系统配置**: 查看和修改系统配置

## 安装

```bash
# 克隆项目
git clone https://github.com/yourusername/uumit-dashboard.git
cd uumit-dashboard

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

## 运行

```bash
streamlit run app.py
```

浏览器会自动打开 http://localhost:8501

## 项目结构

```
uumit-dashboard/
├── app.py              # 主应用
├── requirements.txt    # 依赖列表
└── README.md           # 项目说明
```

## 配置

系统会自动读取 `../uumit-skill/memory/uumit-auth.json` 中的认证信息。

如果未找到认证信息，请先完成UUMit授权流程。

## 使用说明

1. **仪表盘**: 启动后默认显示，可查看系统概览
2. **钱包**: 查看UT和现金余额
3. **任务**: 浏览可接任务、查看申请状态
4. **技能**: 管理已上架的技能
5. **收件箱**: 查看系统消息
6. **配置**: 查看系统配置信息

## 开发

```bash
# 安装开发依赖
pip install -r requirements.txt
pip install black flake8 pytest

# 代码格式化
black app.py

# 代码检查
flake8 app.py

# 运行测试
pytest
```

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

- 项目主页: https://github.com/yourusername/uumit-dashboard
- 问题反馈: https://github.com/yourusername/uumit-dashboard/issues