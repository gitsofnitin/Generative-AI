import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

from typing import List, Optional
from pydantic import BaseModel

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# ===================================================
# Load Environment
# ===================================================

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# ===================================================
# LLM
# ===================================================

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.3
)

# ===================================================
# Schema
# ===================================================

class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

# ===================================================
# Prompt
# ===================================================

prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
You are an expert movie information extractor.

Extract movie information from the given paragraph.

{format_instructions}
"""
),
(
"human",
"{paragraph}"
)
]
)

chain = prompt | model | parser

# ===================================================
# Page Config
# ===================================================

st.set_page_config(
    page_title="Movie Information Extractor",
    page_icon="🎬",
    layout="wide"
)

# ===================================================
# CSS
# ===================================================

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#0f172a,#1e293b,#312e81);
}

.main-title{
text-align:center;
font-size:45px;
font-weight:bold;
color:white;
}

.sub-title{
text-align:center;
font-size:18px;
color:#d1d5db;
margin-bottom:30px;
}

.output-card{
background:#111827;
padding:25px;
border-radius:18px;
border-left:8px solid #06b6d4;
color:white;
font-size:17px;
line-height:1.8;
}

.stButton>button{
width:100%;
background:linear-gradient(90deg,#2563eb,#06b6d4);
color:white;
font-size:20px;
font-weight:bold;
padding:12px;
border-radius:12px;
border:none;
}

.stButton>button:hover{
background:linear-gradient(90deg,#1d4ed8,#0891b2);
}

textarea{
font-size:17px !important;
}

</style>
""",unsafe_allow_html=True)

# ===================================================
# Header
# ===================================================

st.markdown(
"""
<div class="main-title">
🎬 AI Movie Information Extractor
</div>

<div class="sub-title">
Extract structured movie information using <b>LangChain + Mistral AI</b>
</div>
""",
unsafe_allow_html=True
)

# ===================================================
# Input
# ===================================================

paragraph = st.text_area(
    "📄 Movie Description",
    height=250,
    placeholder="Paste any movie paragraph here..."
)

# ===================================================
# Button
# ===================================================

if st.button("🚀 Extract Movie Information"):

    if paragraph.strip() == "":

        st.warning("Please enter a movie description.")

    else:

        with st.spinner("Analyzing movie... 🎬"):

            movie = chain.invoke(
                {
                    "paragraph": paragraph,
                    "format_instructions": parser.get_format_instructions()
                }
            )

        st.success("Extraction Completed Successfully!")

        st.markdown("## 🎥 Extracted Details")

        st.markdown(
        f"""
<div class="output-card">

<b>🎬 Title</b><br>
{movie.title}

<hr>

<b>📅 Release Year</b><br>
{movie.release_year}

<hr>

<b>🎭 Genre</b><br>
{", ".join(movie.genre)}

<hr>

<b>🎬 Director</b><br>
{movie.director}

<hr>

<b>⭐ Rating</b><br>
{movie.rating}

<hr>

<b>👨‍👩‍👧‍👦 Cast</b><br>
{"<br>".join(movie.cast)}

<hr>

<b>📝 Summary</b><br>
{movie.summary}

</div>
""",
unsafe_allow_html=True
)