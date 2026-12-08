# Agent Instructions

Rules for AI agents working in this repository.

## Learning & Change Rules
- **Max 30 lines added per step** — never exceed 30 added lines in a single step across files.
- **One concept per step** — build incrementally so the user learns how agents work from scratch.
- **Explain before advancing** — briefly explain *why* each addition matters for agent design, then wait for the user before the next step.
- **Progress tracking:** Always read `NEXT_PROGRESS.md` at the start of every session to understand current state and next steps, and update it after each completed step.

## Environment & Stack
- **Python:** Always use `.\.venv\Scripts\python.exe` and `.\.venv\Scripts\pip.exe` (Windows Python 3.13). Do not use global `pip` or MSYS2 Python.
- **Stack:** Python + Google Gemini API (`google-genai`) + Gmail API (`google-api-python-client`).

## Security & Privacy
- **Never** read, log, or expose secrets in `credentials.json`, `token.json`, or `.env`.
- Keep those files ignored in `.gitignore`.
- Before adding any email-sending or modifying action, include a **human-in-the-loop** confirmation step.

## Repo Layout
- `README.md` — Project overview and learning roadmap.
- `AGENTS.md` — Instructions for AI agents (this file).
- `NEXT_PROGRESS.md` — Local progress tracker (gitignored).
