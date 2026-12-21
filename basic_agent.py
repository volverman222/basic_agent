import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Cliente compatible con OpenAI apuntando a DeepSeek Platform
client = OpenAI(
    base_url="https://api.deepseek.com",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
)

MODEL = "deepseek-chat"

SYSTEM_PROMPT = """
You are a helpful assistant. Answer clearly and concisely.
"""

# Historial de la conversación (así el bot recuerda lo anterior)
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Chatbot listo. Escribe 'salir' para terminar.\n")

while True:
    user_input = input("Tú> ").strip()
    if user_input.lower() in ("salir", "exit", "quit"):
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )

    output = response.choices[0].message.content
    messages.append({"role": "assistant", "content": output})

    print(f"\nBot> {output}\n")

    usage = {
        "prompt_tokens": response.usage.prompt_tokens,
        "completion_tokens": response.usage.completion_tokens,
    }
    print(f"[usage] {usage}\n")
