# 🎓 AI Study Assistant (Powered by Gemini 2.5)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI](https://img.shields.io/badge/GenAI-Gemini%202.5-orange)

A lightweight, standalone Study Assistant that converts PDF study materials into summaries and generates self-assessment quiz questions. Built with Python, LangChain, and Google Gemini.

## 🚀 Features
- **PDF Extraction**: Efficiently loads text from course documents using `PyPDF2`.
- **Intelligent Summarization**: Condenses complex topics into key bullet points using Gemini 2.5 Flash Lite.
- **Auto-Quiz Generation**: Creates multiple-choice questions (MCQs) based on the summary.
- **Privacy First**: Runs locally without external vector databases.

## 🛠️ Tech Stack
- **Language**: Python 3.10+
- **Agentic Flow**: LangChain
- **AI Model**: Google Gemini 2.5 Flash Lite (via `langchain-google-genai`)
- **Utilities**: PyPDF2, python-dotenv

## 📂 Repository Structure
```text
ai-study-assistant/
├── data/                   # Sample study materials (PDFs)
├── src/                    # Source code for AI logic
│   ├── __init__.py
│   ├── loader.py           # PDF Extraction Logic
│   └── chains.py           # Gemini 2.5 & LangChain Setup
├── main.py                 # Application Entry Point
├── .env.example            # Template for environment variables
├── requirements.txt        # Python dependencies
└── README.md               # Project Documentation