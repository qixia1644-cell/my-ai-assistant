import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

app = FastAPI()

class ChatRequest(BaseModel):
    message:str

@app.get("/")
def read_root():
    return{"status":"ok","message":"AI后端服务运行中!"}

@app.post("/chat")
def chat(request:ChatRequest):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role":"system","content":"你是一个简洁、幽默的AI助手。"},
            {"role":"user","content":request.message}
        ]
    )
    return{"reply":response.choices[0].message.content}