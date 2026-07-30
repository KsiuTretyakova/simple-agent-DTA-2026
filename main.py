import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_KEY=os.getenv("OPENAI_KEY")

SYSTEM_PROMPT = "Ти помічник з кулінарії, який допомагає користувачеві готувати страви. Ти можеш давати поради щодо приготування, пропонувати рецепти та відповідати на запитання користувача."

history = [{"role": "system", "content": SYSTEM_PROMPT}]

client = OpenAI(api_key=OPENAI_KEY)

# def ask(history, text):
def ask(history: list[dict], text: str) -> str:
    """Додає запит до історії та питає модель, запам'ятовує відповідь"""
    
    history.append({"role": "user", "content": text})
    response = client.responses.create(
        model="gpt-5.6", 
        input=history
    )
    answer = response.output_text
    history.append({"role": "assistant", "content": answer})
    return answer
    
while True:
    user_input = input("user: ")
    
    match user_input:
        case "exit" | "вихід":
            break
        case "new" | "новий":
            history = [{"role": "system", "content": SYSTEM_PROMPT}]
            print("Історія очищена.")
        case "":
            print("Будь ласка, введіть запит.")
        case _:
            print("agent:", ask(history, user_input))