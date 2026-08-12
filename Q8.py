from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

chat = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)

print("AI Chatbot")
print("Type 'exit' to stop.")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Bot: Goodbye!")
        break

    answer = chat.invoke(question)
    print("Bot:", answer.content)