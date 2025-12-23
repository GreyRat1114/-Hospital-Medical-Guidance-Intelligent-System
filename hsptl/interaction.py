# -*- coding: utf-8 -*-
"""
医院导医服务智能系统 - 交互模块
处理用户输入/输出、菜单展示、容错校验
"""
import time

def print_welcome():
    """打印系统欢迎语"""
    print("="*50)
    print("      🏥 医院导医服务智能系统 🏥      ")
    print("="*50)
    print("✨ 功能列表：")
    print("1. 科室查询（输入症状，推荐对应科室）")
    print("2. 就诊流程指引（挂号/缴费/取药/检查/住院）")
    print("3. 基础问答库（解答常见就医问题，适合简单问题快速查询）")
    print("4. 医生排班查看（查询当日医生出诊信息）")
    print("5. 位置引导（查询楼层科室分布）")
    print("6. ai助手帮你答疑解惑（导医助手上线！更智能的助手，更强劲的答复！有这谁还要基础问答库！）")
    print("7. 自助挂号")
    print("8. 当日医学医疗新闻")
    print("9. 退出系统")
    print("="*50)

def get_user_choice() -> int:
    """
    获取用户功能选择，容错校验
    :return: 合法的功能选择（1-6）
    """
    while True:
        try:
            choice = input("请输入您要使用的功能编号（1-9）：")
            choice = int(choice.strip())
            if 1 <= choice <= 9:
                return choice
            else:
                print("❌ 错误：请输入1-9之间的数字！")
        except ValueError:
            print("❌ 错误：请输入有效的数字（1-9）！")
        time.sleep(0.5)

def get_user_input(prompt: str) -> str:
    """
    获取用户输入，去除首尾空格，容错空输入
    :param prompt: 输入提示语
    :return: 用户输入的内容（非空）
    """
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("❌ 错误：输入内容不能为空，请重新输入！")
            time.sleep(0.5)

def print_result(result: str):
    """
    格式化打印功能执行结果
    :param result: 功能执行结果字符串
    """
    print("\n" + "-"*50)
    print(result)
    print("-"*50 + "\n")
    input("按回车键返回主菜单...")  # 等待用户确认，再返回主菜单

def print_exit():
    """打印系统退出语"""
    print("="*50)
    print("      👋 感谢使用医院导医服务智能系统 👋      ")
    print("💡 温馨提示：如有其他问题，可到门诊楼1楼导医台咨询！")
    print("="*50)

    # 在 interaction.py 文件中添加以下函数

def show_login_menu():
    """显示登录菜单"""
    print("="*50)
    print("      🏥 医院导医服务智能系统 - 登录 🏥      ")
    print("="*50)
    print("1. 用户登录")
    print("2. 用户注册")
    print("3. 退出系统")
    print("="*50)

def get_login_choice() -> int:
    """获取登录选择"""
    while True:
        try:
            choice = input("请输入功能编号（1-3）：")
            choice = int(choice.strip())
            if 1 <= choice <= 3:
                return choice
            else:
                print("❌ 错误：请输入1-3之间的数字！")
        except ValueError:
            print("❌ 错误：请输入有效的数字（1-3）！")
        time.sleep(0.5)

def login_process():
    """登录流程"""
    username = get_user_input("请输入用户名：")
    password = get_user_input("请输入密码：")
    return username, password

def register_process():
    """注册流程"""
    username = get_user_input("请输入用户名：")
    password = get_user_input("请输入密码：")
    name = get_user_input("请输入姓名：")
    return username, password, name

def print_login_result(success, message, user_info=None):
    """打印登录结果"""
    if success:
        user_type = "管理员" if user_info and user_info.get("is_admin") else "普通用户"
        # 修复变量名错误，使用 user_info["name"] 而不是 name
        print(f"✅ {message}，欢迎{user_info['name']}({user_type})！")
    else:
        print(f"❌ {message}")
    time.sleep(1)

