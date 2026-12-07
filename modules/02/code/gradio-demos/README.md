# Gradio Demos (Module 2)

Three small Gradio apps that you run on your own machine.

## Setup

```bash
cd modules/02/code/gradio-demos
uv sync
```

Examples 2 and 3 call OpenRouter, so they need your API key. Put it in a `.env` file in this folder (or any parent folder):

```
OPENROUTER_API_KEY=sk-or-...
```

Never commit your `.env` file.

## Running the examples

```bash
uv run 01_basic_interface.py   # Basic Gradio interface (no API key needed)
uv run 02_chat_history.py      # Chat with conversation history
uv run 03_streaming_chat.py    # Chat with streaming responses
```

Then open the URL it prints (usually http://127.0.0.1:7860). Press `Ctrl+C` to stop the app.

**Tip:** run `uv run gradio 02_chat_history.py` to start the app in reload mode: it restarts every time you save the file.
