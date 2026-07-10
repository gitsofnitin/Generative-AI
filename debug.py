import traceback

print("Step 1")

try:
    from dotenv import load_dotenv
    print("dotenv imported")

    from langchain_mistralai import ChatMistralAI
    print("mistralai imported")

except Exception:
    traceback.print_exc()