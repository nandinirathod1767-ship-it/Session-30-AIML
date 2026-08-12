from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatMistralAI(
    model="mistral-small-2603",
    temperature=0
)

response = llm.invoke(
    "Explain what is Artificial Intelligence in simple words."
)

print(response.content)