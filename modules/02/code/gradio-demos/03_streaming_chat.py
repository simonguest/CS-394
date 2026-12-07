"""Example 3: Streaming chat interface.

Run with:  uv run 03_streaming_chat.py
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


def chat_with_streaming(message, history):
    # Gradio's history entries carry extra UI fields (metadata, options).
    # Keep only what the API expects: role and content.
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": message})

    # Stream the response
    stream = client.chat.completions.create(
        model="openai/gpt-6-luna",
        messages=messages,
        stream=True,
    )

    # Yield the growing response so Gradio updates the chat as tokens arrive
    response_text = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content is not None:
            response_text += chunk.choices[0].delta.content
            yield response_text


demo = gr.ChatInterface(
    fn=chat_with_streaming,
    title="AI Chat with Streaming",
)

if __name__ == "__main__":
    demo.launch()
