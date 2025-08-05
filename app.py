import streamlit as st
from openai import OpenAI
import os

# API 키를 환경 변수로 설정 (보안을 위해 권장)
# st.secrets를 사용하거나, 터미널에서 export OPENAI_API_KEY='your-api-key'
# 저는 보안을 위해 환경 변수로 설정하는 것을 추천합니다.
# 직접 코드에 API 키를 넣을 경우, 아래 주석을 해제하고 사용하세요.
# openai_api_key = st.secrets["OPENAI_API_KEY"]
# base_url = "https://api.upstage.ai/v1"

# 환경 변수에서 API 키와 Base URL 불러오기
openai_api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("UPSTAGE_BASE_URL")

# OpenAI 클라이언트 초기화 (API 키가 설정된 경우에만)
if openai_api_key and base_url:
    client = OpenAI(
        api_key=openai_api_key,
        base_url=base_url
    )
    model_name = "solar-pro2"
else:
    st.error("API 키를 설정해주세요. 환경 변수(OPENAI_API_KEY, UPSTAGE_BASE_URL)를 확인하세요.")
    st.stop()

st.title("Streamlit 챗봇")
st.caption("powered by Upstage Solar-Pro2")

# 대화 기록 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 대화 기록 표시
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 사용자 입력 받기
if prompt := st.chat_input("무엇을 도와드릴까요?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # ChatCompletion API 호출
        stream = client.chat.completions.create(
            model=model_name,
            messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            stream=True,
        )

        for chunk in stream:
            full_response += (chunk.choices[0].delta.content or "")
            message_placeholder.markdown(full_response + "▌")
        
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
