---
name: commit-message
description: Write a git commit message for the current changes. Use when the user asks for a commit message or to describe their changes.
---

# Commit message

1. Run `git status --short` and `git diff` (and `git diff --cached`) with the bash tool to see what changed.
2. Write the message in Spanish:
   - First line: imperative, at most 50 characters (e.g. "Añade tool para leer archivos").
   - Blank line, then 1-3 bullet points explaining *why*, not just *what*.
3. Show the message to the user. Do NOT run `git commit` yourself.
