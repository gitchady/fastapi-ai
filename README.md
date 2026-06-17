# Code Review Bot

FastAPI + Telegram bot for code review with Gemini/OpenAI.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in the keys.

## Run

```bash
python -m app.main
```

If you want only the API server:

```bash
uvicorn app.main:app --reload
```

## Notes

- Do not commit `.env` or virtual environment folders.
- If you exposed API keys or bot tokens, rotate them before publishing.
