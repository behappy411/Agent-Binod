# Agent Binod: Production AI Assistant

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.9%2B-brightgreen.svg)

AgentBinod is a production-grade, highly modular AI Assistant built with Python, LangGraph, and Google's Gemini models. It utilizes a ReAct (Reasoning and Acting) architecture to dynamically route user requests to a suite of specialized tools.

## 🌟 Features
- **Intelligent Tool Routing**: Automatically decides when to use Web Search, Wikipedia, a Math Calculator, or a Python REPL.
- **Conversational Memory**: Maintains state across multiple interactions, allowing for natural follow-up questions.
- **Production Architecture**: Designed with SOLID principles, featuring dependency injection, centralized configuration, and robust error logging.
- **Google Gemini Powered**: Uses `gemini-2.5-flash` for high-speed, accurate reasoning.

---

## 🏗️ Architecture Diagram

```text
       [User Input]
            │
            ▼
    ┌───────────────┐
    │     app.py    │ (Entry Point & Argument Parsing)
    └───────┬───────┘
            │
            ▼
   ┌─────────────────┐       ┌───────────────────────┐
   │ agents/chatbot  │──────▶│   memory/memory.py    │ (Thread-safe state)
   └────────┬────────┘       └───────────────────────┘
            │
      ┌─────┴─────┐
      ▼           ▼
┌───────────┐ ┌───────┐
│ llms/     │ │ tools/│ 
│ gemini.py │ │       │ 
└───────────┘ └─┬─┬─┬─┘
                │ │ │
        ┌───────┘ │ └────────┐
        ▼         ▼          ▼
   [Search]  [Wikipedia] [Calculator] ...
```

---

## 📁 Folder Structure

```
project/
├── app.py                 # Main entry point
├── config.py              # Environment variable validation
├── constants.py           # Centralized configuration constants
├── logger.py              # Centralized logging setup
├── prompts.py             # System prompts and agent personas
├── requirements.txt       # Dependencies
├── .env.example           # Environment template
│
├── agents/                # Agent orchestration
│   └── chatbot.py
├── llms/                  # Model initializations
│   └── gemini.py
├── memory/                # Conversation state management
│   └── memory.py
├── tools/                 # Tool implementations
│   ├── search.py          
│   ├── wikipedia.py       
│   ├── calculator.py      
│   └── python_repl.py     
├── utils/                 # CLI and text parsing helpers
│   └── helpers.py
└── tests/                 # Unit tests (pytest)
```

---

## 🚀 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd agentbinod
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuration**:
   Copy the example environment file and add your API keys:
   ```bash
   cp .env.example .env
   ```
   *(Ensure you have a `GOOGLE_API_KEY` and a `SERPAPI_API_KEY`)*

---

## 💻 Usage

### Interactive Chat Mode (Recommended)
Chat with the agent and test its memory and tool-switching capabilities:
```bash
python app.py -i
```

### Single Query Mode
Pass a direct question via the CLI:
```bash
python app.py --query "What is the square root of 4569 divided by 2?"
```

---

## 🛠️ Tech Stack
- **Language**: Python 3.9+
- **LLM Orchestration**: LangChain, LangGraph
- **AI Models**: Google Gemini (`langchain-google-genai`)
- **Testing**: PyTest
- **Tools**: SerpAPI, Wikipedia API, NumExpr, Python REPL

---

## 🔮 Future Improvements
- Implement a persistent database for memory (e.g., PostgreSQL / pgvector).
- Add a Streamlit or FastAPI frontend.
- Implement streaming responses for faster TTFB (Time To First Byte).

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
