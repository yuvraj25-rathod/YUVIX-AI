import streamlit as st
from groq import Groq
from pathlib import Path
import base64

# Page Configuration
st.set_page_config(
    page_title="YUVIX AI",
    page_icon="🤖",
    layout="wide"
)

# Groq API Connection
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

# Background Image
image_path = Path("Yuvix AI Neon Robot Banner.png")

if image_path.exists():
    with open(image_path, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode()
else:
    encoded_image = ""

# CSS Design
st.markdown(f"""
<style>

h1, h2, h3 {{
    text-align: left !important;
}}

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

.stChatInput > div {{
    max-width: 900px !important;
    width: 100% !important;
    margin: auto !important;
}}

.stChatInput textarea {{
    min-height: 80px !important;
    max-height: 150px !important;
    font-size: 17px !important;
}}

.main .block-container {{
    padding-bottom: 120px !important;
}}

</style>
""", unsafe_allow_html=True)


# Header
st.header("Hi! I'm YUVIX 👋")
st.subheader("How can I help you?")


# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "role" not in st.session_state:

    role = st.chat_input(
        "First, enter your role for today's work"
    )

    if role:
        st.session_state.role = role

        st.session_state.messages = [
            {
                "role": "system",
                "content": role
            }
        ]

        st.rerun()


# Chat Section
else:

    # Display Previous Messages
    for message in st.session_state.messages:

        if message["role"] == "user":
            with st.chat_message("user"):
                st.write(message["content"])

        elif message["role"] == "assistant":
            with st.chat_message("assistant"):
                st.write(message["content"])

    question = st.chat_input("Ask anything.........")

    if question:

        question = " ".join(question.split())

        if "developed you" in question.lower():

            st.write(f"**{question}** ?")

            st.write(
                "I was developed by Yuvraj Rathod "
                "on 28/12/2026 using Python, "
                "Streamlit, Groq, and Llama."
            )

            st.stop()

        if question.lower() == "exit":

            st.subheader("Goodbye!")
            st.session_state.clear()
            st.rerun()

        # User Message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # AI Response
        with st.chat_message("assistant"):

            answer = ""
            response_placeholder = st.empty()

            try:

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=st.session_state.messages,
                    stream=True,
                    max_tokens=200
                )

                for chunk in response:

                    content = chunk.choices[0].delta.content

                    if content:
                        answer += content
                        response_placeholder.markdown(answer)

                # Save AI Response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"AI Error: {e}")

        st.rerun()
