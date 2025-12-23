# -*- coding: utf-8 -*-
"""
医院导医服务智能系统 - 功能实现模块
实现科室查询、就诊流程指引、基础问答、医生排班查看、位置引导功能
"""
from data import (
    DEPARTMENT_SYMPTOM_MAP, MEDICAL_PROCESS, QA_LIBRARY,
    DOCTOR_SCHEDULE, FLOOR_DISTRIBUTION
)
import difflib


# ====================== 1. 科室查询功能 ======================
def query_department(symptom: str) -> str:
    """
    根据用户输入的症状关键字匹配推荐科室
    :param symptom: 用户输入的症状关键字
    :return: 匹配的科室推荐结果
    """
    if not symptom or symptom.strip() == "":
        return "❌ 错误：症状关键字不能为空，请重新输入！"

    # 统一转为小写，提高匹配率
    symptom = symptom.strip().lower()
    matched_departments = []

    # 遍历科室-症状映射，匹配关键字
    for dept, symptoms in DEPARTMENT_SYMPTOM_MAP.items():
        # 检查症状是否包含关键字，或关键字包含症状（模糊匹配）
        for s in symptoms:
            if symptom in s.lower() or s.lower() in symptom:
                if dept not in matched_departments:
                    matched_departments.append(dept)
                break

    # 处理匹配结果
    if not matched_departments:
        # 若无精确匹配，推荐急诊科或提示人工咨询
        return (
            "⚠️ 未匹配到对应的科室，建议：\n"
            "1. 若为紧急情况（高烧、出血、骨折等），请直接前往急诊科；\n"
            "2. 若为非紧急情况，可到门诊楼1楼导医台咨询人工导医。"
        )
    else:
        # 整理匹配结果，列出推荐科室及对应症状
        result = "✅ 为您推荐以下科室：\n"
        for idx, dept in enumerate(matched_departments, 1):
            result += f"{idx}. {dept}：{'、'.join(DEPARTMENT_SYMPTOM_MAP[dept])}\n"
        result += "\n💡 提示：可结合自身症状选择最匹配的科室，也可到导医台确认。"
        return result


# ====================== 2. 就诊流程指引功能 ======================
def guide_medical_process(process_type: str) -> str:
    """
    提供指定就诊流程的文字步骤说明
    :param process_type: 流程类型（挂号/缴费/取药/检查/住院）
    :return: 对应流程的指引说明
    """
    if not process_type or process_type.strip() == "":
        return "❌ 错误：流程类型不能为空，请重新输入！"

    # 统一转为小写，兼容不同输入形式
    process_type = process_type.strip().lower()
    # 流程类型映射（兼容别名）
    process_map = {
        "挂号": "挂号流程",
        "缴费": "缴费流程",
        "取药": "取药流程",
        "检查": "检查流程",
        "住院": "住院流程",
        "挂号流程": "挂号流程",
        "缴费流程": "缴费流程",
        "取药流程": "取药流程",
        "检查流程": "检查流程",
        "住院流程": "住院流程"
    }

    # 检查流程类型是否有效
    if process_type not in process_map:
        return (
            "❌ 错误：暂不支持该流程指引，请选择以下流程：\n"
            "挂号、缴费、取药、检查、住院"
        )

    # 获取对应流程的步骤
    process_key = process_map[process_type]
    steps = MEDICAL_PROCESS[process_key]
    result = f"✅ {process_key}指引：\n"
    for step in steps:
        result += f"{step}\n"
    return result


# ====================== 3. 基础问答库功能 ======================
def answer_question(question: str) -> str:
    """
    根据用户提问匹配预设问答库，返回自动回复
    :param question: 用户输入的问题
    :return: 对应的回答结果
    """
    if not question or question.strip() == "":
        return "❌ 错误：问题不能为空，请重新输入！"

    # 统一转为小写，提高匹配率
    question = question.strip().lower()
    # 先精确匹配
    for q, a in QA_LIBRARY.items():
        if question == q.lower():
            return f"✅ 回答：{a}"

    # 精确匹配失败，尝试模糊匹配（相似度≥0.6）
    matched_questions = difflib.get_close_matches(
        question, QA_LIBRARY.keys(), n=1, cutoff=0.6
    )
    if matched_questions:
        matched_q = matched_questions[0]
        return f"✅ 您可能想问：{matched_q}\n回答：{QA_LIBRARY[matched_q]}"
    else:
        return (
            "⚠️ 暂未找到对应的回答，建议：\n"
            "1. 到门诊楼1楼导医台咨询人工导医；\n"
            "2. 拨打医院咨询电话：010-12345678（工作日8:00-17:30）。"
        )


# ====================== 4. 医生排班查看功能 ======================
def check_doctor_schedule(department: str = None) -> str:
    """
    展示指定科室/所有科室当日医生出诊信息
    :param department: 科室名称（可选，为空则展示所有科室）
    :return: 医生排班信息
    """
    # 处理无科室参数的情况（展示所有科室）
    if not department or department.strip() == "":
        result = f"✅ 【{TODAY}】全院医生出诊信息：\n"
        for dept, doctors in DOCTOR_SCHEDULE.items():
            result += f"\n===== {dept} =====\n"
            for idx, doc in enumerate(doctors, 1):
                result += (
                    f"{idx}. 姓名：{doc['姓名']}\n"
                    f"   职称：{doc['职称']}\n"
                    f"   专长：{doc['专长']}\n"
                    f"   出诊时间：{doc['出诊时间']}\n"
                    f"   诊室：{doc['诊室']}\n"
                )
        result += "\n💡 提示：出诊信息可能临时调整，以当日医院公示为准。"
        return result

    # for doctors in DOCTOR_SCHEDULE[department]:
    #     result += f"\n===== {department} =====\n"
    #     for idx, doc in enumerate(doctors, 1):
    #         result += (
    #             f"{idx}. 姓名：{doc['姓名']}\n"
    #             f"   职称：{doc['职称']}\n"
    #             f"   专长：{doc['专长']}\n"
    #             f"   出诊时间：{doc['出诊时间']}\n"
    #             f"   诊室：{doc['诊室']}\n"
    #         )

    # 处理有科室参数的情况（展示指定科室）
    department = department.strip()
    if department not in DOCTOR_SCHEDULE:
        return (
            f"❌ 错误：未查询到{department}的出诊信息，原因可能：\n"
            "1. 该科室今日无医生出诊；\n"
            "2. 科室名称输入错误（如“呼吸科”应输入“呼吸内科”）。"
        )

    # 整理指定科室的排班信息
    doctors = DOCTOR_SCHEDULE[department]
    result = f"✅ 【{TODAY}】{department}医生出诊信息：\n"
    for idx, doc in enumerate(doctors, 1):
        result += (
            f"{idx}. 姓名：{doc['姓名']}\n"
            f"   职称：{doc['职称']}\n"
            f"   专长：{doc['专长']}\n"
            f"   出诊时间：{doc['出诊时间']}\n"
            f"   诊室：{doc['诊室']}\n"
        )
    result += "\n💡 提示：专家号数量有限，建议提前预约。"
    return result

def register_patient(department: str) -> str:
    """
    模拟挂号功能
    :param department: 用户选择的科室
    :return: 挂号结果信息
    """
    if not department or department.strip() == "":
        return "❌ 错误：科室名称不能为空，请重新输入！"

    department = department.strip()

    # 检查科室是否存在
    if department not in DEPARTMENT_SYMPTOM_MAP:
        return (
            f"❌ 错误：未找到{department}科室，原因可能：\n"
            "1. 科室名称输入错误；\n"
            "2. 该科室不在服务范围内。\n"
            "💡 提示：请检查科室名称或咨询导医台。"
        )

    # 检查该科室是否有医生出诊
    if department not in DOCTOR_SCHEDULE or not DOCTOR_SCHEDULE[department]:
        return f"❌ 错误：{department}今日无医生出诊，请选择其他科室或改日就诊。"

    # 显示该科室的医生列表供用户选择
    doctors = DOCTOR_SCHEDULE[department]
    result = f"✅ {department}今日出诊医生：\n"
    for idx, doc in enumerate(doctors, 1):
        result += (
            f"{idx}. {doc['姓名']} ({doc['职称']})\n"
            f"   专长：{doc['专长']}\n"
            f"   出诊时间：{doc['出诊时间']}\n"
            f"   诊室：{doc['诊室']}\n\n"
        )

    result += "💡 提示：请选择您希望挂号的医生编号（输入数字）："
    print(result)

    # 获取用户选择的医生
    while True:
        try:

            choice = input("请输入医生编号：").strip()
            choice = int(choice)
            if 1 <= choice <= len(doctors):
                selected_doctor = doctors[choice - 1]
                break
            else:
                print(f"❌ 错误：请输入1-{len(doctors)}之间的数字！")
        except ValueError:
            print("❌ 错误：请输入有效的数字！")

    # 模拟挂号成功
    import random
    import datetime

    # 生成挂号号码
    registration_number = f"GH{datetime.datetime.now().strftime('%Y%m%d')}{random.randint(1000, 9999)}"

    # 确定就诊时间（如果是上午号源已过，则只能挂下午的号）
    current_time = datetime.datetime.now()
    visit_time = selected_doctor['出诊时间']

    return (
        f"🎉 挂号成功！\n\n"
        f"挂号号码：{registration_number}\n"
        f"科室：{department}\n"
        f"医生：{selected_doctor['姓名']} ({selected_doctor['职称']})\n"
        f"就诊时间：{visit_time}\n"
        f"诊室：{selected_doctor['诊室']}\n\n"
        f"💰 挂号费：¥10.00 (普通号)\n"
        f"💳 缴费方式：现场缴费/线上支付\n\n"
        f"📌 注意事项：\n"
        f"1. 请提前30分钟到诊室报到\n"
        f"2. 携带身份证/就诊卡\n"
        f"3. 保存好此挂号信息"
    )





# ====================== 5. 位置引导功能 ======================
def guide_location(floor: str = None) -> str:
    """
    提供指定楼层/所有楼层的科室分布文字指引
    :param floor: 楼层名称（可选，为空则展示所有楼层）
    :return: 位置引导信息
    """
    # 处理无楼层参数的情况（展示所有楼层）
    if not floor or floor.strip() == "":
        result = "✅ 医院楼层科室分布指引：\n"
        for fl, depts in FLOOR_DISTRIBUTION.items():
            result += f"\n===== {fl} =====\n"
            for idx, dept in enumerate(depts, 1):
                result += f"{idx}. {dept}\n"
        result += "\n💡 提示：可到各楼层导医台获取纸质版楼层分布图。"
        return result

    # 处理有楼层参数的情况（展示指定楼层）
    floor = floor.strip()
    # 兼容不同输入形式（如“1楼”“门诊楼1楼”“门诊1楼”）
    floor_variants = [
        floor,
        f"门诊楼{floor}",
        f"住院楼{floor}",
        floor.replace("门诊", "").replace("住院", "")
    ]
    matched_floor = None
    for fl in FLOOR_DISTRIBUTION.keys():
        if any(v in fl for v in floor_variants):
            matched_floor = fl
            break

    if not matched_floor:
        return (
            f"❌ 错误：未查询到{floor}的科室分布信息，原因可能：\n"
            "1. 楼层名称输入错误（如“6楼”应输入“门诊楼6楼”）；\n"
            "2. 该楼层无对外科室（如住院楼11楼为办公区）。"
        )

    # 整理指定楼层的分布信息
    depts = FLOOR_DISTRIBUTION[matched_floor]
    result = f"✅ {matched_floor}科室分布指引：\n"
    for idx, dept in enumerate(depts, 1):
        result += f"{idx}. {dept}\n"
    result += "\n💡 提示：可跟随医院内的指示牌前往对应科室。"
    return result









# 补充：TODAY变量（从data模块导入）
from data import TODAY