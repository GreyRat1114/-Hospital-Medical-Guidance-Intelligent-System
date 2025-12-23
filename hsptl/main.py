# -*- coding: utf-8 -*-
"""
医院导医服务智能系统 - 主程序
整合所有模块，提供系统入口
"""
from random import choice

from interaction import (
    print_welcome, get_user_choice, get_user_input,
    print_result, print_exit, show_login_menu, get_login_choice,
    login_process, register_process, print_login_result
)
from functions import (
    query_department, guide_medical_process,
    answer_question, check_doctor_schedule, guide_location, register_patient
)
from ai import ai_qa
from user_management import (
    login_user, register_user, is_admin,
    get_user_registrations, get_all_registrations
)
from pa_new import (
    pa_news
)
import time


def show_admin_menu():
    """显示管理员菜单"""
    print("=" * 50)
    print("      👨‍💻 管理员功能菜单 👨‍💻      ")
    print("=" * 50)
    print("✨ 功能列表：")
    print("1. 查看所有用户挂号记录")
    print("2. 查看特定用户挂号记录")
    print("3. 返回主菜单")
    print("=" * 50)


def admin_functions(current_user):
    """管理员功能"""
    while True:
        show_admin_menu()
        try:
            choice = int(input("请输入功能编号（1-3）："))
            if choice == 1:
                # 查看所有用户挂号记录
                all_regs = get_all_registrations()
                result = "📋 所有用户挂号记录：\n"
                if not all_regs:
                    result += "暂无挂号记录"
                else:
                    for username, regs in all_regs.items():
                        result += f"\n用户：{username}\n"
                        for reg in regs:
                            result += f"  时间：{reg['time']}\n"
                            result += f"  详情：{reg['info']}\n"
                print_result(result)

            elif choice == 2:
                # 查看特定用户挂号记录
                username = get_user_input("请输入要查询的用户名：")
                user_regs = get_user_registrations(username)
                result = f"📋 用户 {username} 的挂号记录：\n"
                if not user_regs:
                    result += "暂无挂号记录"
                else:
                    for reg in user_regs:
                        result += f"时间：{reg['time']}\n"
                        result += f"详情：{reg['info']}\n\n"
                print_result(result)

            elif choice == 3:
                break
            else:
                print("❌ 错误：请输入1-3之间的数字！")
        except ValueError:
            print("❌ 错误：请输入有效的数字！")
        time.sleep(0.5)


def user_session(current_user):
    """用户会话"""
    print_welcome()
    while True:
        # 获取用户功能选择
        choice = get_user_choice()

        # 根据选择调用对应功能
        if choice == 1:
            # 科室查询
            print("\n📌 科室查询功能")
            symptom = get_user_input("请输入您的症状关键字（如“咳嗽”“胃痛”）：")
            result = query_department(symptom)
            print_result(result)

        elif choice == 2:
            # 就诊流程指引
            print("\n📌 就诊流程指引功能")
            print("可选流程：挂号、缴费、取药、检查、住院")
            process_type = get_user_input("请输入您想查询的流程名称：")
            result = guide_medical_process(process_type)
            print_result(result)

        elif choice == 3:
            # 基础问答库
            print("\n📌 基础问答库功能")
            question = get_user_input("请输入您的问题（如“医院上班时间”“医保能报销吗”）：")
            result = answer_question(question)
            print_result(result)

        elif choice == 4:
            # 医生排班查看
            print("\n📌 医生排班查看功能")
            print("提示：直接回车可查看所有科室排班，输入科室名称可查看指定科室（如“呼吸内科”）")
            department = input("请输入科室名称（可选）：").strip()
            result = check_doctor_schedule(department)
            print_result(result)

        elif choice == 5:
            # 位置引导
            print("\n📌 位置引导功能")
            print("提示：直接回车可查看所有楼层分布，输入楼层名称可查看指定楼层（如“门诊楼2楼”）")
            floor = input("请输入楼层名称（可选）：").strip()
            result = guide_location(floor)
            print_result(result)

        elif choice == 6:
            # ai导医
            print("\n📌 ai助手导医功能")
            print("请输入您的问题（可随意提问）：")
            ai_qa()

        elif choice == 7:
            # 挂号功能
            print("\n📌 在线挂号功能")
            print("提示：请输入您要挂号的科室名称（如“呼吸内科”）")
            department = get_user_input("请输入科室名称：")
            result = register_patient(department)
            # 保存挂号记录
            from user_management import save_registration
            save_registration(current_user["username"], result)
            print_result(result)
        elif choice == 8:
            print("\n📌 阅读医学领域新闻，拓宽健康视野")
            print("📌提示：将会展示当日top5医学领域新闻📌")
            pa_news()
            input("按回车键返回主菜单...")
        elif choice == 9:
            # 退出系统
            print_exit()
            time.sleep(1)
            break


def main():
    """系统主函数"""
    while True:
        show_login_menu()
        choice = get_login_choice()

        if choice == 1:
            # 用户登录
            username, password = login_process()
            success, user_info, message = login_user(username, password)
            print_login_result(success, message, user_info)

            if success:
                if is_admin(user_info):
                    # 管理员功能
                    admin_functions(user_info)
                else:
                    # 普通用户功能
                    user_session(user_info)

        elif choice == 2:
            # 用户注册
            username, password, name = register_process()
            success, message = register_user(username, password, name)
            if success:
                print(f"✅ {message}，请登录使用系统")
            else:
                print(f"❌ {message}")
            time.sleep(1)
        elif choice == 3:
            # 退出系统
            print_exit()
            break

if __name__ == "__main__":
    main()