from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

from langchain_mistralai import ChatMistralAI
model = ChatMistralAI(
    model="mistral-small-2506"
)    
prompt= ChatPromptTemplate.from_messages([
    ( "system",
"""
You are an expert Information Extraction Assistant.

Your task is to carefully read the given paragraph and extract all useful information.

Instructions:
- Extract only the information explicitly mentioned in the text.
- Do not make assumptions or invent missing information.
- If some information is unavailable, write "Not Mentioned".
- Present the information in a clear, well-organized format.
- Keep the extracted information concise and easy to read.
Extract details such as (whenever available):

output format:

• Title or Name
• Category / Type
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
• Any other important information mentioned in the paragraph.
 

Finally, provide a short summary of the paragraph in 2-3 lines.""" ),
(
 "human",
   """
Analyze the
 following paragraph and extract all useful information.

Paragraph:
{paragraph}


""")
])

para = input("Give your paragraph:")

final_prompt = prompt.invoke({
    "paragraph": para
})

response = model.invoke(final_prompt)
print(response.content)