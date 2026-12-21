"""Llamada a DeepSeek con urllib (sin la librería openai, que no compila bien en ARMv6)."""

import json
import os
import urllib.error
import urllib.request

from env import load_env
from skills import skills_prompt
from tools import TOOLS, TOOL_SCHEMAS

load_env()

BASE_URL = "https://api.deepseek.com"
API_KEY = os.environ["DEEPSEEK_API_KEY"]
MODEL = "deepseek-chat"

SYSTEM_PROMPT = f"""
You are a coding agent running on a Raspberry Pi Zero W (Linux, ARMv6, 512 MB RAM).
Your job is to code. Always code.
Use the bash tool to inspect files and the read_file tool to read them.
Use write_file to create files and str_replace to edit them.
Prefer light commands: this machine is slow and has little memory.
Answer back to the user once exploration is done.

Your current working directory is: {os.getcwd()}

You have skills available. Each one is a set of instructions for a task.
If a skill matches what the user wants, call read_skill first and follow it.

{skills_prompt()}
"""


def call_llm(messages):
    """Send the conversation to the model. Returns (message, usage) as plain dicts."""
    body = json.dumps({
        "model": MODEL,
        "messages": messages,
        "tools": TOOL_SCHEMAS,
    }).encode("utf-8")

    request = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            data = json.loads(response.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"API error {e.code}: {e.read().decode(errors='replace')}") from None

    message = data["choices"][0]["message"]
    raw_usage = data.get("usage") or {}
    completion_details = raw_usage.get("completion_tokens_details") or {}
    prompt_details = raw_usage.get("prompt_tokens_details") or {}

    usage = {
        "prompt_tokens": raw_usage.get("prompt_tokens"),
        "completion_tokens": raw_usage.get("completion_tokens"),
        "reasoning_tokens": completion_details.get("reasoning_tokens"),
        "cached_tokens": prompt_details.get("cached_tokens"),
    }

    return message, usage


if __name__ == "__main__":
    # Prueba rápida: una sola llamada al modelo
    user_input = input("Enter your prompt> ")

    message, usage = call_llm([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ])

    print("\nAgent: ", message.get("content"), "\n")

    if message.get("tool_calls"):
        tool_call = message["tool_calls"][0]
        args = json.loads(tool_call["function"]["arguments"])
        result = TOOLS[tool_call["function"]["name"]](**args)
        print("Tool: ", tool_call["function"]["name"], args)
        print(result, "\n")

    print(usage)
