# step1: Setup Streamlit
import streamlit as st
import requests

BACKEND_URL = 'http://localhost:8000/ask'

st.set_page_config(page_title="AI Mental Health Therapist", layout='wide')
st.title("SafeSpace AI Mental Health Therapist")

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# step3: Show past chat history BEFORE the new input
# (This ensures the chat stays on screen after every message)
for msg in st.session_state.chat_history:
    with st.chat_message(msg['role']):
        st.write(msg["content"])

# step 2: User is able to ask questions
# Chat input
user_input = st.chat_input("What's on your mind today?")

if user_input:
    # 1. Show the user's message immediately on screen
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # 2. Show a loading spinner while waiting for the backend
    with st.spinner("Thinking..."):
        try:
            # Send to backend
            res = requests.post(BACKEND_URL, json={"message": user_input})
            
            # Extract the actual text from the backend response
            bot_reply = res.json()["response"]
            
        except Exception as e:
            bot_reply = f"Error connecting to backend: {e}. Please ensure the backend is running."

    # 3. Append and show the AI's response
    st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.write(bot_reply)