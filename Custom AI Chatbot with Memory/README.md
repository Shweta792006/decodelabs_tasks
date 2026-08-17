# 🤖 Custom AI Chatbot with Memory

## 📌 Project Overview

This project is a stateful AI chatbot that remembers previous conversations during a live session. It uses a local Large Language Model (LLM) through Ollama and stores conversation history both in memory and in a SQLite database.

The chatbot preserves context by sending previous messages along with each new user query, allowing the AI to maintain a natural conversation.

---

## 🚀 Features

- Stateful AI chatbot
- Conversation memory
- Sliding window memory management
- SQLite database for persistent chat history
- Local Qwen 2.5 Coder model using Ollama
- Gradio web interface

---

## 🛠️ Tech Stack

- Python
- Ollama
- Qwen2.5-Coder:1.5B
- SQLite
- Gradio

---

## 📂 Project Structure

custom-ai-chatbot-memory/
│
├── app.py
├── chatbot.py
├── memory.py
├── llm.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore

---

## ▶️ How to Run

### Clone the repository

```bash
git clone <repository-url>
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama run qwen2.5-coder:1.5b
```

### Run the application

```bash
python app.py
```

---

## 📖 Learning Outcomes

- Stateful AI applications
- Chat history management
- Context preservation
- Local LLM integration
- Database persistence
- Sliding window memory