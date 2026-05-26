# Sidekick

A personal co-worker agent with a Gradio chat UI. You describe a task and success criteria; Sidekick uses tools in a LangGraph loop until the work is done, needs your input, or meets your criteria—with a separate evaluator step that checks each answer.

## Features

- **Worker + evaluator loop** — LangGraph agent runs tools, then an evaluator judges the reply against your success criteria and can send the worker back for another pass.
- **Tools**
  - Browser automation (Playwright)
  - Web search (Google Serper)
  - Wikipedia
  - Python REPL
  - File management (writes under `sandbox/`)
  - Push notifications (Pushover)

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended)
- API keys for OpenAI, Serper, and Pushover (see below)

## Setup

```bash
git clone <your-repo-url>
cd sidekick
uv sync
playwright install chromium
cp .env.example .env
```

Edit `.env` with your keys.

## Environment variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | Powers the worker and evaluator (`gpt-4o-mini`) |
| `SERPER_API_KEY` | Yes | [Serper](https://serper.dev) search API |
| `PUSHOVER_TOKEN` | Yes | [Pushover](https://pushover.net) app token |
| `PUSHOVER_USER` | Yes | Pushover user key |
| `PUSHOVER_URL` | Yes | Pushover API URL (default in `.env.example`) |

## Run

```bash
uv run app.py
```

Gradio opens in your browser. Enter a request and optional success criteria, then click **Go!** or press Enter. Use **Reset** to start a new session (new browser agent and thread).

## Project layout

```text
app.py                 # Gradio UI entry point
src/sidekick/
  config.py            # Settings from .env
  sidekick.py          # LangGraph agent (worker, tools, evaluator)
  sidekick_tools.py    # Tool definitions
pyproject.toml
.env.example
```

## Notes

- File tools write only inside `sandbox/` (created at runtime; gitignored).
- Playwright launches Chromium in headed mode by default (`headless=False` in `sidekick_tools.py`).
- Do not commit `.env`; use `.env.example` as a template.
