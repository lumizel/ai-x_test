import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# 환경 변수 로드
load_dotenv()

st.title("💬 Chatbot")

# 사이드바 설정
with st.sidebar:
    # 1순위: .env 환경변수, 2순위: 사용자 직접 입력
    api_key_from_env = os.getenv('OPENAI_API_KEY')
    
    if api_key_from_env:
        openai_api_key = api_key_from_env
        st.success("API Key loaded from environment!")
    else:
        openai_api_key = st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")
        if not openai_api_key:
            st.info("Please add your OpenAI API key to continue.")

# 세션 상태 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "How can I help you?"}]

# 기존 대화 출력
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 사용자 입력 처리
if prompt := st.chat_input():
    if not openai_api_key:
        st.warning("API 키가 필요합니다.")
        st.stop()

    # 클라이언트 생성
    client = OpenAI(api_key=openai_api_key)
    
    # 사용자 메시지 추가 및 출력
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    try:
        # AI 응답 생성
        response = client.chat.completions.create(
            model="gpt-4o", 
            messages=st.session_state.messages
        )
        msg = response.choices[0].message.content
        
        # AI 응답 추가 및 출력
        st.session_state.messages.append({"role": "assistant", "content": msg})
        st.chat_message("assistant").write(msg)
        
    except Exception as e:
        st.error(f"오류가 발생했습니다: {e}")