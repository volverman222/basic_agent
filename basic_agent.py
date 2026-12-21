import json
import os
import subprocess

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
You are a helpful assistant running on the user's macOS machine.
You can run bash commands with the `run_bash` tool when it helps answer the user.
Answer clearly and concisely.
"""


# ---------------------------------------------------------------------------
# Herramienta: ejecutar comandos bash (pide confirmación antes de cada uno)
# ---------------------------------------------------------------------------
def run_bash(command: str) -> str:
    ok = input(f"\n¿Ejecutar `{command}`? [y/N] ").strip().lower()
    if ok != "y":
        return "El usuario rechazó ejecutar el comando."
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=60
        )
    except subprocess.TimeoutExpired:
        return "Error: el comando tardó más de 60 segundos."
    output = (result.stdout + result.stderr).strip() or "(sin salida)"
    return f"exit code {result.returncode}\n{output[-4000:]}"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "run_bash",
            "description": "Ejecuta un comando bash en la máquina del usuario y devuelve su salida.",
            "parameters": {
                "type": "object",
                "properties": {"command": {"type": "string"}},
                "required": ["command"],
            },
        },
    }
]


# Historial de la conversación (así el bot recuerda lo anterior)
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("Agente listo. Escribe 'salir' para terminar.\n")

while True:
    user_input = input("Tú> ").strip()
    if user_input.lower() in ("salir", "exit", "quit"):
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    # Bucle del agente: el modelo puede pedir varios comandos antes de responder
    while True:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
        )
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))

        if not message.tool_calls:
            break

        for call in message.tool_calls:
            command = json.loads(call.function.arguments).get("command", "")
            print(f"[bash] {command}")
            result = run_bash(command)
            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": result}
            )

    print(f"\nBot> {message.content}\n")

    usage = {
        "prompt_tokens": response.usage.prompt_tokens,
        "completion_tokens": response.usage.completion_tokens,
    }
    print(f"[usage] {usage}\n")
