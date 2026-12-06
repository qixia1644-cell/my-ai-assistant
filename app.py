import requests
import streamlit as st

st.title("我的专属AI助手")

session_id = st.sidebar.text_input("会话编号(Session ID)",value="xia")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("问我任何问题...")
if prompt:
    st.session_state.messages.append({"role":"user","content":prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        def get_stream():
            response = requests.post(
                "http://127.0.0.1:8000/chat/stream",
                json={"session_id":session_id,"message":prompt},
                stream=True
            )
            response.encoding="utf-8"
            for chunk in response.iter_content(chunk_size=None,decode_unicode=True):
                if chunk:
                    yield chunk
        
        full_reply = st.write_stream(get_stream())

    st.session_state.messages.append({"role":"assistant","content":full_reply}) 