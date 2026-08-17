import ollama

response = ollama.chat(
    model="gemma3:270m",
    messages=[
        {
            "role": "user",
            "content": "Write a short tagline for a coffee brand."
        }
    ]
)

print(response["message"]["content"])