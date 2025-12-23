# -*- coding: utf-8 -*-
"""
医院导医服务智能系统 - 用户管理模块
处理用户登录、注册、管理员功能等
"""

import hashlib
import json
import os
from datetime import datetime

# 用户数据文件路径
USERS_FILE = "users.json"
REGISTRATIONS_FILE = "registrations.json"

# 初始化默认管理员账户
DEFAULT_ADMIN = {
    "admin": {
        "password": "123",
        "is_admin": True,
        "name": "系统管理员"
    }
}

def load_users():
    """加载用户数据"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        # 如果用户文件不存在，创建默认管理员账户
        save_users(DEFAULT_ADMIN)
        return DEFAULT_ADMIN

def save_users(users):
    """保存用户数据"""
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def load_registrations():
    """加载挂号记录"""
    if os.path.exists(REGISTRATIONS_FILE):
        with open(REGISTRATIONS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return {}

def save_registrations(registrations):
    """保存挂号记录"""
    with open(REGISTRATIONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(registrations, f, ensure_ascii=False, indent=2)

def register_user(username, password, name):
    """用户注册"""
    users = load_users()
    
    if username in users:
        return False, "用户名已存在"
    
    users[username] = {
        "password": password,
        "is_admin": False,
        "name": name
    }
    
    save_users(users)
    return True, "注册成功"

def login_user(username, password):
    """用户登录"""
    users = load_users()
    
    if username not in users:
        return False, None, "用户不存在"
    
    if users[username]["password"] == password:
        user_info = users[username].copy()
        user_info["username"] = username
        return True, user_info, "登录成功"
    else:
        return False, None, "密码错误"

def is_admin(user_info):
    """检查是否为管理员"""
    return user_info and user_info.get("is_admin", False)

def save_registration(username, registration_info):
    """保存用户的挂号信息"""
    registrations = load_registrations()
    
    if username not in registrations:
        registrations[username] = []
    
    registrations[username].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "info": registration_info
    })
    
    save_registrations(registrations)

def get_user_registrations(username):
    """获取用户的挂号记录"""
    registrations = load_registrations()
    return registrations.get(username, [])

def get_all_registrations():
    """获取所有用户的挂号记录（管理员功能）"""
    return load_registrations()
