import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

app = FastAPI()

sessions = {}

class ChatRequest(BaseModel):
    session_id:str = "default"
    message:str

@app.get("/")
def read_root():
    return{"status":"ok","message":"AI后端服务运行中!"}

@app.post("/chat")
def chat(request:ChatRequest):
    if request.session_id not in sessions:
        sessions[request.session_id]=[
            {"role":"system","content":"你是一个简洁、幽默的AI助手。"}
        ]

    messages=sessions[request.session_id]
    messages.append({"role":"user","content":request.message})

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    )

    reply = response.choices[0].message.content
    messages.append({"role":"assistant","content":reply})

    return{"session_id":request.session_id,"reply":reply}

@app.post("/chat/stream")
def chat_stream(request:ChatRequest):
    if request.session_id not in sessions:
        sessions[request.session_id]=[
            {"role":"system","content":"你是一个简洁、幽默的AI助手。"}
        ]
    messages = sessions[request.session_id]
    messages.append({"role":"user","content":request.message})

    def generate():
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=True
        )
        ai_reply = ""
        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                ai_reply += content
                yield content
        messages.append({"role":"assistant","content":ai_reply})

    return StreamingResponse(generate(),media_type="text/plain;charset=utf-8")