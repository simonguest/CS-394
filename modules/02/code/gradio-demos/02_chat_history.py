"""Example 2: Basic chat interface with conversation history.

Run with:  uv run 02_chat_history.py
Requires OPENROUTER_API_KEY in your environment or in a .env file.
"""

import os

import gradio as gr
import openai
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise SystemExit("OPENROUTER_API_KEY is not set. Add it to a .env file or your environment.")

client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)


def chat_with_history(message, history):
    # Gradio's history entries carry extra UI fields (metadata, options).
    # Keep only what the API expects: role and content.
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": message})

    # Get response from API
    response = client.chat.completions.create(
        model="openai/gpt-6-luna",
        messages=messages,
    )

    return response.choices[0].message.content


demo = gr.ChatInterface(
    fn=chat_with_history,
    title="Basic Chat with Conversation History",
)

if __name__ == "__main__":
    demo.launch()
