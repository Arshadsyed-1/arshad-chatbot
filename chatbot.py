import streamlit as st
from groq import Groq

client = Groq(api_key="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")

st.set_page_config(page_title="Arshad Chatbot", page_icon="🤖")

st.title("🤖 Arshad Chatbot")
st.caption("Custom AI Assistant")

st.sidebar.title("Settings")

system_prompt = st.sidebar.selectbox(
    "Choose Assistant Type",
    ["General", "Tutor", "Friend", "Coding Assistant"]
)

prompt_map = {
    "General": "You are a helpful AI assistant.",
    "Tutor": "You are a helpful tutor who explains concepts simply.",
    "Friend": "You are a friendly and casual chatbot.",
    "Coding Assistant": "You are an expert programming assistant."
}

if st.sidebar.button("Reset Chat"):
    st.session_state.messages = []

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    messages = [{"role": "system", "content": prompt_map[system_prompt]}] + st.session_state.messages

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    bot_reply = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.markdown(bot_reply)