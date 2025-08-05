import streamlit as st

st.title("🤖 기분에 따라 답해주는 챗봇")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "안녕하세요! 오늘 기분은 어떠신가요?"}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("메시지를 입력하세요."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if "행복" in prompt or "기뻐" in prompt or "좋아" in prompt:
        response = "어쩌라고"
    elif "슬퍼" in prompt or "우울" in prompt or "힘들" in prompt:
        response = "내가 물어봄?"
    elif "배고파" in prompt or "음식" in prompt or "뭐 먹지" in prompt:
        response = "돈없어. 배고프면 먹지마. 뭐 먹을지 모르겠으면 먹지마"
    else:
        response = "?"

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)