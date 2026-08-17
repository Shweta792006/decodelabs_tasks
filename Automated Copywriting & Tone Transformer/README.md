# Automated Copywriting & Tone Transformer

## Overview
An AI-powered application that automatically generates marketing copy from raw product descriptions. The application allows users to customize the platform, tone, and creativity parameters to create engaging content.

## Features

- Generate AI marketing copy from product descriptions
- Support for multiple platforms:
  - Instagram
  - LinkedIn
  - Email
- Tone customization:
  - Professional
  - Friendly
  - Luxury
  - Funny
  - Exciting
  - Minimal
- Dynamic prompt generation
- Temperature and Top-P control for creativity tuning
- Local LLM inference using Ollama and Gemma3:270m
- Interactive Gradio interface

## Tech Stack

- Python
- Gradio
- Ollama
- Gemma3:270m
- Prompt Engineering

## Project Structure

---

## ⚙️ How It Works

1. User provides:
   - Product name
   - Product description
   - Platform
   - Tone

2. User adjusts:
   - Temperature
   - Top-P

3. A dynamic prompt is created using the given inputs.

4. The prompt is passed to the Gemma3:270m model through Ollama.

5. The model generates customized marketing copy for the selected platform.

---

## 🚀 Running the Project

Install required libraries:

Make sure Ollama and Gemma3:270m model are installed.

Run the application:


---

## 🎯 Use Cases

- Social media caption generation
- Product marketing
- Email campaign writing
- Brand content creation

---

## 👩‍💻 Author

Shweta Chhabra
