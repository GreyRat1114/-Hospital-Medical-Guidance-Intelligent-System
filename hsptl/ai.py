import os
from openai import OpenAI
def ai_qa():
    # 1. 初始化客户端（DeepSeek）
    client = OpenAI(
        api_key="sk-fb8cf00970f6439598925fa04db74773",
        base_url="https://api.deepseek.com"
    )

    # 2. 初始化对话上下文（包含system指令，仅需初始化1次）
    messages = [
        {
            "role": "system",
            "content": """补充设定
    1.你是一个医院导医平台ai助手
    2.尽可能回答病患问题"""
        }
    ]

    # 3. 多轮询问循环
    print("===== 多轮对话（输入「退出」结束） =====")
    while True:
        # 获取用户输入
        user_input = input("你：")

        # 退出条件
        if user_input.strip().lower() == "退出":
            print("AI：滚蛋！")
            return 0

        # 4. 追加「用户输入」到上下文
        messages.append({"role": "user", "content": user_input})

        try:
            # 5. 调用API（传入完整上下文）
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,  # 传入包含历史的上下文
                stream=False
            )

            # 提取AI回复
            ai_reply = response.choices[0].message.content
            print(f"AI：{ai_reply}")
            # 6. 追加「AI回复」到上下文（供下一轮使用）
            messages.append({"role": "assistant", "content": ai_reply})

            # 打印回复

        except Exception as e:
            print(f"调用失败：{str(e)}")
            # 调用失败时，移除本次的用户输入（避免污染上下文）
            messages.pop()