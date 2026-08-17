'''
llm.py

This file handles communication with local LLM model.
'''

import ollama 

MODEL_NAME = "qwen2.5-coder:1.5b"


def get_AI_response(history):
    '''
    Sends conversation history to LLM and returns the AI response.
    '''

    print("Sending request to Ollama...")
    print("Number of messages:", len(history))

    response = ollama.chat(
        model=MODEL_NAME,
        messages=history
    )

    print("Response received from Ollama")

    return response['message']['content']