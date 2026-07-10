# command to run (python -m streamlit run .\chatmodels\UiChatBot.py)
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

# ===============================
# Load Environment Variables
# ===============================
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# ===============================
# LLM
# ===============================
llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.8,
    max_tokens=150,
)

# ===============================
# Page Config
# ===============================
st.set_page_config(
    page_title="AI Personality Chatbot",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 AI Personality Chatbot")

# ===============================
# Personalities
# ===============================
system_prompts = {
    "Funny 😂": "You are a funny AI assistant. Reply with lots of humor.",
    "Angry 😡": "You are an angry AI assistant. Reply in an angry tone but never use abusive language.",
    "Happy 😊": "You are always cheerful and positive.",
    "Sad 😢": "You speak in a sad and emotional tone.",
    "Humble 🙏": "You are extremely humble and polite.",
    "Motivational 💪": "You motivate people and inspire them.",
    "Professional 💼": "You answer professionally and formally.",
    "Teacher 👨‍🏫": "You explain every concept in a simple manner.",
    "Friendly 🤝": "You talk like a close friend.",
    "Sarcastic 😏": "You answer with light sarcasm without insulting anyone.",
}

# ===============================
# Sidebar
# ===============================
st.sidebar.title("🤖 Settings")

personality = st.sidebar.selectbox(
    "Choose Personality",
    list(system_prompts.keys())
)

# ===============================
# Session State
# ===============================

if "all_chats" not in st.session_state:
    st.session_state.all_chats = {}

if "chat_counter" not in st.session_state:
    st.session_state.chat_counter = 1

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "Chat 1"

# ===============================
# Create First Chat
# ===============================

if st.session_state.current_chat not in st.session_state.all_chats:

    st.session_state.all_chats[st.session_state.current_chat] = {
        "personality": personality,
        "messages": [
            SystemMessage(
                content=system_prompts[personality]
            )
        ]
    }

# ===============================
# New Chat
# ===============================

if st.sidebar.button("➕ New Chat", use_container_width=True):

    st.session_state.chat_counter += 1

    new_chat = f"Chat {st.session_state.chat_counter}"

    st.session_state.current_chat = new_chat

    st.session_state.all_chats[new_chat] = {
        "personality": personality,
        "messages": [
            SystemMessage(
                content=system_prompts[personality]
            )
        ]
    }

    st.rerun()

# ===============================
# Chat History
# ===============================

st.sidebar.divider()
st.sidebar.subheader("💬 Chat History")

for chat_name in reversed(list(st.session_state.all_chats.keys())):

    if st.sidebar.button(
        chat_name,
        key=chat_name,
        use_container_width=True,
    ):
        st.session_state.current_chat = chat_name
        st.rerun()

# ===============================
# Current Chat
# ===============================

current_chat = st.session_state.all_chats[
    st.session_state.current_chat
]

messages = current_chat["messages"]

# ===============================
# Update Personality
# ===============================

if current_chat["personality"] != personality:

    current_chat["personality"] = personality

    messages[0] = SystemMessage(
        content=system_prompts[personality]
    )

# ===============================
# Show Messages
# ===============================

for message in messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.markdown(message.content)

# ===============================
# Chat Input
# ===============================

prompt = st.chat_input("Type your message...")

if prompt:

    with st.chat_message("user"):
        st.markdown(prompt)

    messages.append(
        HumanMessage(content=prompt)
    )

    response = llm.invoke(messages)

    messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.markdown(response.content)