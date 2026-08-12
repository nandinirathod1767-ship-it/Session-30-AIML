import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")

if not groq_key and not mistral_key:
    print("Error: No API key found in .env file.")
    exit()

print("===== Multi-Model Assistant =====")
print("Choose a model:")
print("1. Groq")
print("2. Mistral")
print("Type 'quit' to exit.")

while True:
    choice = input("\nChoose model (1/2): ").strip()

    if choice.lower() == "quit":
        print("Goodbye!")
        break

    if choice == "1":
        if not groq_key:
            print("Error: GROQ_API_KEY is missing.")
            continue

        try:
            llm = ChatGroq(
                model="llama-3.1-8b-instant",
                temperature=0.5
            )
        except Exception as e:
            print("Groq initialization failed:", e)
            continue

        model_name = "Groq"

    elif choice == "2":
        if not mistral_key:
            print("Error: MISTRAL_API_KEY is missing.")
            continue

        try:
            llm = ChatMistralAI(
                model="mistral-small-2603",
                temperature=0.5
            )
        except Exception as e:
            print("Mistral initialization failed:", e)
            continue

        model_name = "Mistral"

    else:
        print("Invalid choice. Please select 1 or 2.")
        continue

    question = input("Enter your question: ").strip()

    if question.lower() == "quit":
        print("Goodbye!")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:
        response = llm.invoke(question)
        print(f"\n===== {model_name} Response =====")
        print(response.content)
    except Exception as e:
        print(f"\n{model_name} model failed:", e)