import math
import json
import os
from datetime import datetime
import streamlit as st
from ollama import chat, embeddings
from streamlit_mic_recorder import speech_to_text
import streamlit.components.v1 as components
from sentiment import get_sentiment

HISTORY_FILE = "history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

def get_embedding(text):
    return embeddings(model="nomic-embed-text", prompt=text)["embedding"]

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

def get_context(question):
    with open("notes.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    q_emb = get_embedding(question)
    ranked = sorted(lines, key=lambda l: cosine_similarity(q_emb, get_embedding(l)), reverse=True)
    return "\n".join(ranked[:2])

def calculator(question):
    response = chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "Reply with only a Python math expression, nothing else. Example: 25 * 4"},
            {"role": "user", "content": question},
        ],
    )
    expression = response["message"]["content"].strip()
    return str(eval(expression, {"__builtins__": {}}, {"sqrt": math.sqrt}))

def get_time():
    return datetime.now().strftime("%H:%M")

def pick_tool(question):
    response = chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "Reply with only one word: calculator if the question needs math, time if it asks the current time, or none."},
            {"role": "user", "content": question},
        ],
    )
    return response["message"]["content"].strip().lower()

st.title("Nova")

speak = st.checkbox("Speak answers")

if st.button("⏹ Stop speaking"):
    components.html("<script>window.speechSynthesis.cancel();</script>", height=0)

if "messages" not in st.session_state:
    st.session_state.messages = load_history()

if st.button("🗑 Clear history"):
    st.session_state.messages = []
    save_history([])

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

voice_text = speech_to_text(language="en", start_prompt="🎤 Speak", stop_prompt="⏹ Stop", just_once=True, key="mic")
typed = st.chat_input("Ask me anything")
prompt = voice_text or typed

if prompt:
    mood = get_sentiment(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
        st.caption(f"Mood: {mood}")

    tool = pick_tool(prompt)
    if tool == "time":
        answer = f"The current time is {get_time()}."
    elif tool == "calculator":
        answer = f"Result: {calculator(prompt)}"
    else:
        context = get_context(prompt)
        response = chat(
            model="llama3.2",
            messages=[
                {"role": "system", "content": "Answer using these notes when relevant:\n" + context},
                {"role": "user", "content": prompt},
            ],
        )
        answer = response["message"]["content"]

    st.session_state.messages.append({"role": "assistant", "content": answer})
    save_history(st.session_state.messages)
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