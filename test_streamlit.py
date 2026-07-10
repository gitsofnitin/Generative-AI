import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

st.title("Testing")

llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.8,
    max_tokens=100
)

st.success("LLM Created Successfully!")