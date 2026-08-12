from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3
)

def explain_topic(topic):
    prompt = f"""
Explain the topic "{topic}" in simple words.

Give the answer in this format:

Definition:
Write a short definition.

Key Points:
1. First key point
2. Second key point
3. Third key point

Real-Life Example:
Give one real-life example.
"""

    response = llm.invoke(prompt)
    return response.content

result = explain_topic("Machine Learning")

print("===== Machine Learning =====")
print(result)