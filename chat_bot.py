import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

messages=[
    {"role":"system","content":"你是一个简洁、幽默的AI助手。"}
]

print("AI助手已启动！（输入quit退出对话）\n")

while True:
    user_input=input("你：")

    if user_input.strip().lower()=="quit":
        print("对话结束，拜拜！")
        break
    messages.append({"role":"user","content":user_input})

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True
    )

    print("\nAI:",end="",flush=True)
    ai_reply=""

    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            print(content,end="",flush=True)
            ai_reply += content

    print("\n")

    messages.append({"role":"assistant","content":ai_reply})