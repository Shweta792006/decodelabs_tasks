"""
app.py

Gradio interface for Custom AI Chatbot.
"""


import gradio as gr
from chatbot import chat_response
demo = gr.Interface(
    fn=chat_response,
    inputs="text",
    outputs="text",
    title="Custom AI Chatbot With Memory",
    description="A stateful AI chatbot using Gemma/Qwen and memory management."
)
demo.launch()