import streamlit as st
from ollama import chat
from streamlit_mic_recorder import speech_to_text
import streamlit.components.v1 as components

st.title("My AI Assistant")

speak = st.checkbox("Speak answers")

if st.button("⏹ Stop speaking"):
    components.html("<script>window.speechSynthesis.cancel();</script>", height=0)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

voice_text = speech_to_text(language="en", start_prompt="🎤 Speak", stop_prompt="⏹ Stop", just_once=True, key="mic")
typed = st.chat_input("Ask me anything")
prompt = voice_text or typed

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    response = chat(model="llama3.2", messages=st.session_state.messages)
    answer = response["message"]["content"]
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)

    if speak:
        components.html(
            f"""<script>
            const u = new SpeechSynthesisUtterance({answer!r});
            window.speechSynthesis.speak(u);
            </script>""",
            height=0,
        )