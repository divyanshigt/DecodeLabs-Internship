import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.set_page_config(
    page_title="AI Chatbot with Memory",
    page_icon="🤖"
)

st.title(" AI Chatbot with Memory")
st.write("Powered by Groq + Llama")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input(
    "Enter your message:",
    placeholder="Ask me anything..."
)

if st.button("Send"):

    if user_input.strip():

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]

        for msg in st.session_state.chat_history:

            if msg["role"] == "user":
                messages.append({
                    "role": "user",
                    "content": msg["content"]
                })

            else:
                messages.append({
                    "role": "assistant",
                    "content": msg["content"]
                })

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        bot_reply = response.choices[0].message.content

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": bot_reply
        })

st.subheader("Conversation")

for msg in st.session_state.chat_history:

    if msg["role"] == "user":
        st.markdown(
            f"""
            <div style="
            background: linear-gradient(
        135deg,
        #1A102C,
        #2D1B4E,
        #3B0764
    );
            padding:10px;
            border-radius:10px;
            margin:5px;">
            🧑 <b>You:</b> {msg["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f"""
            <div style="
            background: #202123;
            padding:10px;
            border-radius:10px;
            margin:5px;">
            🤖 <b>Bot:</b> {msg["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

if st.button("🗑️ Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()