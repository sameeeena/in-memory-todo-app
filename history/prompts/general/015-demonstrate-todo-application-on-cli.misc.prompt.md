---
id: 015
title: Demonstrate todo application on CLI
stage: misc
date: 2025-12-27
surface: agent
model: gemini-2.0-flash-exp
feature: none
branch: master
user: ESHOP
command: '"add ''Demo Task''", "view", "exit" | python src/main.py'
labels: [demonstration, cli]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files: []
tests: []
---

## Prompt

run the todo application on cli

## Response snapshot

Demonstrated the application by piping 'add', 'view', and 'exit' commands into the process and displaying the output.

## Outcome

- ✅ Impact: Demonstrated functional application to the user.
- 🧪 Tests: n/a
- 📁 Files: no changes.
- 🔁 Next prompts: Awaiting user instructions.
- 🧠 Reflection: Using piping to bypass interactive input limitations for demonstration purposes.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
