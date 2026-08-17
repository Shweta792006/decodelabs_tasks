'''
chatbot.py

Main application file for AI chatbot.
'''

from memory import ChatMemory
from llm import get_AI_response
from database import (
    save_message,
    load_messages
)
memory=ChatMemory()
memory.history = load_messages()[-10:]
print('=' * 50)
print('CUSTOM AI CHATBOT WITH MEMORY')
print("Type 'exit' to quit.")
print('=' * 50)

def chat_response(user_input):
    print("USER MESSAGE RECEIVED")
    if user_input.lower()=='exit':
     print('GOODBYE')
    
    memory.add_user_message(user_input)
    save_message("user", user_input)
    print(memory.get_history())
    ai_response=get_AI_response(memory.get_history())
    print("AI RESPONSE GENERATED")
    print(f"\nAI: {ai_response}")
    memory.add_ai_message(ai_response)
    save_message("assistant", ai_response)
    return ai_response

    
