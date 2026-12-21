import json

from llm import SYSTEM_PROMPT, call_llm
from tools import TOOLS

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# Chat: cada mensaje tuyo arranca un bucle de agente
while True:
    user_input = input("Enter your prompt> ").strip()
    if user_input.lower() in ("salir", "exit", "quit"):
        break
    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    # Bucle del agente: llama al modelo, ejecuta las tools y le devuelve los resultados
    while True:
        message, usage = call_llm(messages)
        messages.append(message.model_dump(exclude_none=True))

        if message.content:
            print("\nAgent: ", message.content, "\n")

        if not message.tool_calls:
            break

        for tool_call in message.tool_calls:
            args = json.loads(tool_call.function.arguments)
            result = TOOLS[tool_call.function.name](**args)
            print("Tool: ", tool_call.function.name, args)
            print(result, "\n")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })

        print(usage)
