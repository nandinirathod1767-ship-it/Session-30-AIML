from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.2,
    max_tokens=50
)

response = llm.invoke("Introduce yourself in 3 sentences.")

print(response.content)