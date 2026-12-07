"""Example 1: Basic Gradio interface.

Run with:  uv run 01_basic_interface.py
"""

import gradio as gr


def image_classifier(inp):
    # A stub classifier: always returns the same (fake) confidences
    return {"cat": 0.3, "dog": 0.7}


demo = gr.Interface(fn=image_classifier, inputs="image", outputs="label")

if __name__ == "__main__":
    demo.launch()
