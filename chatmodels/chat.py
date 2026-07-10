from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.8,
    max_tokens=51
)

response = llm.invoke("What is cricket?")

print(response.content)