# Narges Bot

A lightweight Streamlit chat interface for Narges Bot, powered by Groq's OpenAI-compatible chat completions API. The page keeps a conversation in the current Streamlit session, checks prompt length, and displays token usage and an estimated cost. A custom lavender theme is included, with light and dark modes.

## Features

- Chat-style interface with persistent messages for the current browser session.
- Prompt length validation (up to 10 tokenizer tokens per prompt).
- Session-level input, output, and total token counters.
- Estimated usage cost display and a clear-conversation button.
- Light and dark themes configured in `.streamlit/config.toml`.
- Groq-compatible model endpoint using `openai/gpt-oss-20b`.

## Requirements

- Python 3.12 or newer
- A Groq API key
- Internet access on first launch to download the tokenizer

## Setup

Create and activate a virtual environment, then install the dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep `.env` private; it is excluded by `.gitignore`.

## Run

From the repository root:

```powershell
streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit. The tokenizer `EleutherAI/gpt-neo-2.7B` is downloaded and cached the first time a prompt is submitted.

## Project files

- `streamlit_app.py` — Streamlit layout, session state, prompt checks, and token metrics.
- `chat_bot.py` — Groq chat client, message history, and response generation.
- `requirements.txt` — Dependencies needed by the app.
- `.streamlit/config.toml` — Light/dark color palette and widget styling.
- `.env.example` — Environment variable template with no real credentials.

The chat history and token counters are kept in Streamlit session state and reset when the session is cleared. The displayed cost is an estimate based on the rates in `chat_bot.py`; update those rates if your provider's pricing changes.
