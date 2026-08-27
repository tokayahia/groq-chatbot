import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="Groq Chatbot",
    page_icon="💬"
)

st.title("💬 Groq Chatbot")
st.write("Chat with an AI assistant powered by Groq")

# Initialize Groq client
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# Sidebar
with st.sidebar:
    st.header("Settings")

    model = st.selectbox(
        "Choose Model",
        [
            "openai/gpt-oss-20b"
        ]
    )

    temperature = st.slider(
        "Temperature",
        0.0,
        1.0,
        0.7
    )

    if st.button("Clear Chat"):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            }
        ]
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant."
        }
    ]

# Display chat history
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Say something..."):

    # Add user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        stream = client.chat.completions.create(
            model=model,
            messages=st.session_state.messages,
            temperature=temperature,
            stream=True
        )

        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            full_response += delta
            placeholder.markdown(full_response + "▌")

        placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )