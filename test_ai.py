import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一个简洁高效的AI编程教练。"},
        {"role":"user","content":"这是我独立跑通的第一段AI工程代码，用一句话鼓励我。"}
    ]
)

print(response.choices[0].message.content)