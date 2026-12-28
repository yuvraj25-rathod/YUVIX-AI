from ollama import chat
import streamlit as st
from pathlib import Path
import base64

image_path = Path("Yuvix AI Neon Robot Banner.png")

with open(image_path, "rb") as image_file:
    encoded_image = base64.b64encode(
        image_file.read()
    ).decode()

st.markdown(f"""
<style>

/* Heading Alignment */
h1, h2, h3 {{
    text-align: left !important;
}}

/* Background Image */
.stApp {{
    background-image:
        linear-gradient(
            rgba(255,255,255,0.78),
            rgba(255,255,255,0.78)
        ),
        url("data:image/png;base64,{encoded_image}");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

/* Chat Input Fixed at Bottom */
.stChatInput {{
    position: fixed !important;
    bottom: 0 !important;
    left: 0 !important;
    width: 100% !important;
    padding: 10px 20px !important;
    background: transparent !important;
    z-index: 999 !important;
    box-sizing: border-box !important;
}}

/* Chat Input Container */
.stChatInput > div {{
    max-width: 900px !important;
    width: 100% !important;
    margin: auto !important;
}}

/* Input Height */
.stChatInput textarea {{
    min-height: 80px !important;
    max-height: 150px !important;
    font-size: 17px !important;
}}

/* Bottom Spacing */
.main .block-container {{
    padding-bottom: 120px !important;
}}

</style>
""", unsafe_allow_html=True)

st.header("Hi! I'm YUVIX 👋")
st.subheader("How can I help you?")

# Role Input
if "role" not in st.session_state:

    role = st.chat_input("First, enter your role for today's work")

    if role:
        st.session_state.role = role

        st.session_state.messages = [{
            "role": "system",
            "content": role
        }]

        st.rerun()

# Chat Section
else:

    # Display Previous Messages
    for message in st.session_state.messages:

        if message["role"] == "user":
            with st.chat_message("user", avatar=None):
                st.write(message["content"])

        elif message["role"] == "assistant":
            with st.chat_message("assistant", avatar=None):
                st.write(message["content"])

    question = st.chat_input("Ask anything.........")

    if question:
        question = " ".join(question.split())
    
        if "developed you" in question.lower():
            st.write(f"**{question}** ?")
            st.write("I was developed by Yuvraj Rathod on 28/12/2026 using Python, Streamlit, Ollama, and Llama 3.2.")
            st.stop()
            
        if question.lower() == "exit":
            st.subheader("Goodbye!")
            st.session_state.clear()
            st.stop()

        # User Message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # AI Response
        with st.chat_message("assistant", avatar=None):

            response = chat(
                model="llama3.2:3b",
                messages=st.session_state.messages,
                stream=True,
                options={"num_predict": 200},
                keep_alive="5m"
            )

            answer = ""

            response_placeholder = st.empty()

            for chunk in response:
                answer += chunk["message"]["content"]
                response_placeholder.markdown(answer)

        # Save AI Response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()
