from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

groq = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)

mistral = ChatMistralAI(
    model="mistral-small-2603",
    temperature=0.7
)

question = """
What are the advantages of using LangChain?
Explain in simple words and give 5 practical advantages.
"""

groq_response = groq.invoke(question)
mistral_response = mistral.invoke(question)

print("\n========== GROQ RESPONSE ==========\n")
print(groq_response.content)

print("\n========== MISTRAL RESPONSE ==========\n")
print(mistral_response.content)