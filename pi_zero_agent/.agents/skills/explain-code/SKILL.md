---
name: explain-code
description: Explain how a file or piece of code works. Use when the user asks what some code does or how it works.
---

# Explain code

1. Read the file with the read_file tool. If the user did not name a file, use `ls` with the bash tool and ask which one.
2. Explain in Spanish, in this order:
   - **Qué hace**: one or two sentences.
   - **Cómo funciona**: the main steps, referring to functions by name.
   - **Detalles a tener en cuenta**: edge cases, errors or anything surprising.
3. Keep it short. Quote only the lines that matter, never the whole file.
