import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

# ==========================================
# Load Environment Variables
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# ==========================================
# LLM
# ==========================================

llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7,
    max_tokens=300,
)

# ==========================================
# Prompt
# ==========================================

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert Information Extraction Assistant.

Your task is to carefully read the given paragraph and extract all useful information.

Rules:
- Extract only explicitly mentioned information.
- Never guess or hallucinate.
- If something is missing, write "Not Mentioned".
- Present the answer in a clean and readable format.

Extract the following:

• Title / Name
• Category
• Genre
• Release Year
• Director
• Cast
• Writer
• Producer
• Music Composer
• Budget
• Box Office Collection
• IMDb Rating
• Awards
• Main Plot
• Important Characters
• Locations
• Themes
• Notable Features
• Keywords
• Any Other Important Information

Finally provide a short summary in 2–3 lines.
"""
        ),
        (
            "human",
            """
Analyze the following paragraph.

Paragraph:
{paragraph}
"""
        ),
    ]
)

chain = prompt | llm

# ==========================================
# Page Config
# ==========================================

st.set_page_config(
    page_title="AI Information Extractor",
    page_icon="🤖",
    layout="wide",
)

# ==========================================
# CSS
# ==========================================

st.markdown(
    """
<style>

.stApp{
background: linear-gradient(135deg,#0f172a,#1e293b,#312e81);
}

h1{
text-align:center;
color:white;
}

textarea{
font-size:17px !important;
}

.stButton>button{
width:100%;
background:linear-gradient(90deg,#2563eb,#06b6d4);
color:white;
font-size:18px;
font-weight:bold;
border-radius:12px;
padding:12px;
border:none;
}

.stButton>button:hover{
background:linear-gradient(90deg,#1d4ed8,#0891b2);
}

.result{
background:#111827;
padding:20px;
border-radius:15px;
border-left:6px solid #06b6d4;
color:white;
font-size:17px;
}

</style>
""",
    unsafe_allow_html=True,
)

# ==========================================
# Header
# ==========================================

st.title("🤖 AI Information Extractor")

st.markdown(
    """
<center>
Extract useful information from any paragraph using <b>LangChain + Mistral AI</b>.
</center>
""",
    unsafe_allow_html=True,
)

st.divider()

# ==========================================
# Input
# ==========================================

paragraph = st.text_area(
    "📄 Enter Paragraph",
    height=250,
    placeholder="Paste any paragraph here...",
)

# ==========================================
# Button
# ==========================================

if st.button("🚀 Extract Information"):

    if not paragraph.strip():

        st.warning("Please enter a paragraph.")

    else:

        with st.spinner("🔍 Extracting information..."):

            response = chain.invoke(
                {
                    "paragraph": paragraph
                }
            )

        st.success("Extraction Complete!")

        st.markdown("## 📑 Extracted Information")

        st.markdown(
            f"""
<div class="result">
{response.content.replace(chr(10),"<br>")}
</div>
""",
            unsafe_allow_html=True,
        )