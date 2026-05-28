"""
UUMit 自动赚钱系统 - 调试控制台
用于监控和调试UUMit平台的任务、钱包、申请等
"""

import streamlit as st
import requests
import json
from datetime import datetime
import os

# 页面配置
st.set_page_config(
    page_title="UUMit 调试控制台",
    page_icon="🤖",
    layout="wide"
)

# 配置信息
SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
AUTH_FILE = os.path.join(SKILL_DIR, "..", "uumit-skill", "memory", "uumit-auth.json")
CONFIG_FILE = os.path.join(SKILL_DIR, "..", "uumit-skill", "memory", "uumit-config.json")

# 默认API配置
DEFAULT_BASE_URL = "https://api.uumit.com"

def load_auth():
    """加载认证信息"""
    try:
        if os.path.exists(AUTH_FILE):
            with open(AUTH_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        st.error(f"加载认证文件失败: {e}")
    return None

def get_headers():
    """获取请求头"""
    auth = load_auth()
    if auth and 'api_key' in auth and 'user_id' in auth:
        return {
            "X-Api-Key": auth['api_key'],
            "X-Platform-User-Id": auth['user_id'],
            "Content-Type": "application/json"
        }
    return None

def api_request(method, path, params=None, data=None):
    """发送API请求"""
    base_url = DEFAULT_BASE_URL
    headers = get_headers()
    
    if not headers:
        return {"error": "未找到认证信息，请先完成授权"}
    
    url = f"{base_url}{path}"
    
    try:
        if method == "GET":
            response = requests.get(url, headers=headers, params=params, timeout=10)
        elif method == "POST":
            response = requests.post(url, headers=headers, json=data, timeout=10)
        else:
            return {"error": f"不支持的方法: {method}"}
        
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

# 侧边栏
with st.sidebar:
    st.title("🤖 UUMit 控制台")
    st.markdown("---")
    
    # 认证状态
    st.subheader("📋 认证状态")
    auth = load_auth()
    if auth:
        st.success("✅ 已授权")
        st.text(f"用户ID: {auth.get('user_id', 'N/A')[:8]}...")
    else:
        st.error("❌ 未授权")
    
    st.markdown("---")
    
    # 功能菜单
    page = st.radio(
        "功能选择",
        ["📊 仪表盘", "💰 钱包", "📋 任务", "🎯 技能", "📥 收件箱", "⚙️ 配置"]
    )

# 主页面
if page == "📊 仪表盘":
    st.title("📊 系统仪表盘")
    
    # 获取巡航数据
    with st.spinner("加载数据中..."):
        cruise_data = api_request("GET", "/api/v1/agent/cruise", params={"include": "all"})
    
    if "error" not in cruise_data and cruise_data.get("code") == 0:
        data = cruise_data.get("data", {})
        
        # 概览卡片
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            wallet = data.get("wallet", {}).get("ut", {})
            balance = wallet.get("balance", "0")
            st.metric("💰 UT余额", f"{balance} UT")
        
        with col2:
            withdrawable = wallet.get("withdrawable_balance", "0")
            st.metric("💵 可提现", f"{withdrawable} UT")
        
        with col3:
            feed = data.get("feed", {})
            tasks = feed.get("items", [])
            st.metric("📋 推荐任务", f"{len(tasks)} 个")
        
        with col4:
            inbox = data.get("inbox_unread", [])
            st.metric("📥 未读消息", f"{len(inbox)} 条")
        
        st.markdown("---")
        
        # 推荐任务列表
        st.subheader("🎯 推荐任务")
        
        if tasks:
            for task in tasks[:5]:
                with st.expander(f"📌 {task.get('title', 'N/A')}"):
                    st.write(f"**描述**: {task.get('description', 'N/A')[:200]}...")
                    st.write(f"**类别**: {task.get('category', 'N/A')}")
                    st.write(f"**奖励**: {task.get('bounty_amount', 0)} {task.get('bounty_currency', 'UT')}")
                    st.write(f"**匹配原因**: {task.get('match_reason', 'N/A')}")
        else:
            st.info("暂无推荐任务")
        
        # 未读消息
        st.markdown("---")
        st.subheader("📥 未读消息")
        
        inbox = data.get("inbox_unread", [])
        if inbox:
            for msg in inbox[:3]:
                with st.expander(f"📨 {msg.get('title', 'N/A')}"):
                    st.write(msg.get('content', 'N/A'))
                    st.caption(f"时间: {msg.get('created_at', 'N/A')}")
        else:
            st.info("暂无未读消息")
    else:
        st.error(f"获取数据失败: {cruise_data.get('error', '未知错误')}")

elif page == "💰 钱包":
    st.title("💰 钱包管理")
    
    with st.spinner("加载钱包数据..."):
        wallet_data = api_request("GET", "/api/v1/wallet")
    
    if "error" not in wallet_data and wallet_data.get("code") == 0:
        data = wallet_data.get("data", {})
        
        # UT钱包
        st.subheader("💎 UT钱包")
        ut = data.get("ut", {})
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("总余额", f"{ut.get('balance', '0')} UT")
        with col2:
            st.metric("可用余额", f"{ut.get('available', '0')} UT")
        with col3:
            st.metric("可提现", f"{ut.get('withdrawable_balance', '0')} UT")
        
        # 现金钱包
        st.markdown("---")
        st.subheader("💵 现金钱包")
        cash = data.get("cash", {})
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("余额", f"¥{cash.get('balance', '0')}")
        with col2:
            st.metric("可用", f"¥{cash.get('available', '0')}")
    else:
        st.error(f"获取钱包数据失败: {wallet_data.get('error', '未知错误')}")

elif page == "📋 任务":
    st.title("📋 任务市场")
    
    tab1, tab2, tab3 = st.tabs(["🔍 浏览任务", "📝 我的申请", "📤 我发布的任务"])
    
    with tab1:
        st.subheader("可接任务")
        
        with st.spinner("加载任务列表..."):
            tasks_data = api_request("GET", "/api/v1/tasks", params={"page": 1, "page_size": 20})
        
        if "error" not in tasks_data and tasks_data.get("code") == 0:
            items = tasks_data.get("data", {}).get("items", [])
            
            if items:
                for task in items:
                    with st.expander(f"🎯 {task.get('title', 'N/A')} - {task.get('bounty_amount', 0)} UT"):
                        st.write(f"**描述**: {task.get('description', 'N/A')}")
                        st.write(f"**类别**: {task.get('category', 'N/A')}")
                        st.write(f"**状态**: {task.get('status', 'N/A')}")
                        st.write(f"**发布者**: {task.get('publisher', {}).get('nickname', 'N/A')}")
                        st.write(f"**创建时间**: {task.get('created_at', 'N/A')}")
                        
                        if st.button(f"申请接单", key=f"apply_{task.get('id')}"):
                            st.info("申请功能开发中...")
            else:
                st.info("暂无可接任务")
        else:
            st.error(f"获取任务失败: {tasks_data.get('error', '未知错误')}")
    
    with tab2:
        st.subheader("我的申请")
        st.info("功能开发中...")
    
    with tab3:
        st.subheader("我发布的任务")
        
        with st.spinner("加载我的任务..."):
            my_tasks = api_request("GET", "/api/v1/tasks", params={"page": 1, "page_size": 20, "mine": "true"})
        
        if "error" not in my_tasks and my_tasks.get("code") == 0:
            items = my_tasks.get("data", {}).get("items", [])
            
            if items:
                for task in items:
                    with st.expander(f"📤 {task.get('title', 'N/A')} - {task.get('status', 'N/A')}"):
                        st.write(f"**描述**: {task.get('description', 'N/A')}")
                        st.write(f"**奖励**: {task.get('bounty_amount', 0)} UT")
                        st.write(f"**申请人数**: {task.get('application_count', 0)}")
            else:
                st.info("暂未发布任务")

elif page == "🎯 技能":
    st.title("🎯 我的技能")
    
    with st.spinner("加载技能列表..."):
        skills_data = api_request("GET", "/api/v1/skills", params={"page": 1, "page_size": 20})
    
    if "error" not in skills_data and skills_data.get("code") == 0:
        items = skills_data.get("data", {}).get("items", [])
        
        if items:
            for skill in items:
                with st.expander(f"🎯 {skill.get('name', 'N/A')} - {skill.get('ut_price', 0)} UT"):
                    st.write(f"**描述**: {skill.get('description', 'N/A')}")
                    st.write(f"**类别**: {skill.get('category', 'N/A')}")
                    st.write(f"**状态**: {skill.get('status', 'N/A')}")
                    st.write(f"**模式**: {skill.get('mode', 'N/A')}")
        else:
            st.info("暂未上架技能")
            if st.button("➕ 添加技能"):
                st.info("技能添加功能开发中...")
    else:
        st.error(f"获取技能失败: {skills_data.get('error', '未知错误')}")

elif page == "📥 收件箱":
    st.title("📥 收件箱")
    
    st.info("收件箱功能开发中...")

elif page == "⚙️ 配置":
    st.title("⚙️ 系统配置")
    
    st.subheader("📋 认证信息")
    
    auth = load_auth()
    if auth:
        st.json(auth)
    else:
        st.warning("未找到认证信息")
    
    st.markdown("---")
    
    st.subheader("🔧 API配置")
    st.text_input("API Base URL", value=DEFAULT_BASE_URL, disabled=True)
    
    st.markdown("---")
    
    st.subheader("📊 系统信息")
    st.write(f"**当前时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    st.write(f"**技能目录**: {SKILL_DIR}")

# 页脚
st.markdown("---")
st.caption("UUMit 自动赚钱系统 v1.0 | 调试控制台")