import json

from llm import SYSTEM_PROMPT, call_llm
from skills import SKILLS
from tools import TOOLS
from ui import ui

ui.banner(SKILLS)

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# Chat: cada mensaje tuyo arranca un bucle de agente
while True:
    user_input = ui.ask()
    if not user_input:
        break

    messages.append({"role": "user", "content": user_input})

    # Bucle del agente: llama al modelo, ejecuta las tools y le devuelve los resultados
    while True:
        with ui.working():
            message, usage = call_llm(messages)

        # Se guarda solo lo que la API espera recibir de vuelta
        messages.append({k: v for k, v in message.items() if v is not None})
        ui.usage(usage)

        if message.get("content"):
            ui.agent(message["content"])

        if not message.get("tool_calls"):
            break

        for tool_call in message["tool_calls"]:
            name = tool_call["function"]["name"]
            args = json.loads(tool_call["function"]["arguments"] or "{}")
            if name in TOOLS:
                result = TOOLS[name](**args)
            else:
                result = f"Error: unknown tool '{name}'"
            ui.tool(name, args, result)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "content": result,
            })

ui.summary()
