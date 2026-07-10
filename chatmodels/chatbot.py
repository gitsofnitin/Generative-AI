from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.8,
    max_tokens=100
)

messages = [
    SystemMessage(content="You are a funny assistant.")
]

print("Bot: Hello! I am a chatbot. How can I help you? Press 0 to exit.")

while True:
    prompt = input("You: ")

    if prompt == "0":
        break

    messages.append(HumanMessage(content=prompt))

    response = llm.invoke(messages)

    messages.append(AIMessage(content=response.content))

    print("Bot:", response.content)
print(messages)    