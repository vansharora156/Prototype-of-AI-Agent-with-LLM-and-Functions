# 🤖 Prototype of AI Agent with LLM and Functions

An interactive, modern web-based prototype demonstrating the core mechanics of an AI Agent capable of natural language processing and function calling (tool use). 

![Frontend Status](https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-blue)
![Backend Status](https://img.shields.io/badge/Backend-FastAPI-009688)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🌟 Overview

This project provides a clear, foundational look into how AI logic translates natural language prompts into actionable tool executions. The backend uses Python/FastAPI to parse user intent (like "add" or "subtract" along with numbers) and maps them to localized logic functions. The frontend provides a stunning, modern chat interface for users to test the agent.

### ✨ Key Features:
- **🧮 Tool Calling Mechanisms**: Simulates how an LLM would make a decision to use a tool (`add`, `subtract`) based on a user's prompt.
- **⚡ Fast Web Backend**: Built using **FastAPI** for ultra-fast, robust handling of concurrent requests.
- **🎨 Modern Glassmorphism UI**: Beautifully designed vanilla `HTML/CSS/JS` frontend, featuring ambient glows, status indicators, and smooth animations.
- **📊 Regex-Based Intent Parsing**: Explores prompt engineering logic by using Regex to identify mathematical operations and extract contextual numbers automatically.

---

## 📸 Sneak Peek

Here is a glimpse of the sleek, modern interface:

![Frontend UI](Frontend.png)

*(Note: Ensure `Frontend.png` is uploaded alongside the codebase)*

---

## 🚀 Getting Started

### Prerequisites

Ensure you have **Python 3.8+** installed. You will also need `pip` and `uvicorn`.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vansharora156/Prototype-of-AI-Agent-with-LLM-and-Functions.git
   cd Prototype-of-AI-Agent-with-LLM-and-Functions
   ```

2. **Install exact dependencies:**
   ```bash
   pip install fastapi uvicorn pydantic
   ```

### Running the Application

Start the FastAPI server directly:

```bash
python app.py
```
*(Alternatively, you can run `uvicorn app:app --host 0.0.0.0 --port 8000 --reload`)*

Once the server is running, usually on port `:8000`, wait a moment and open your browser and navigate to:
👉 **[http://localhost:8000](http://localhost:8000)**

---

## 💡 How it Works

1. **User Input:** You type a prompt like `"Subtract 20 from 100"` in the React-like Vanilla JS frontend.
2. **Backend Routing:** The input is sent via a POST request to the `/chat` endpoint.
3. **Intent Detection:** The `llm_think()` function processes the text to discover numbers and mathematical intent (using word embeddings/regex).
4. **Function Execution:** Maps the request to an exact valid Python tool (`add(a, b)` or `subtract(a, b)`).
5. **Formulated Response:** The agent replies nicely with the final calculated result!

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/vansharora156/Prototype-of-AI-Agent-with-LLM-and-Functions/issues).

## 📝 License

This project is [MIT](https://choosealicense.com/licenses/mit/) licensed.
