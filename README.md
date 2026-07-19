# 🧠 Multi-Model Consensus Engine (LLM-as-a-Judge)

A production-grade CLI tool that eliminates LLM hallucinations by querying multiple AI models simultaneously (Gemini, GPT-4o-mini) and using a superior "Judge" model (GPT-4o) to evaluate their reasoning and determine the absolute truth.

Built with modern Python standards: **Concurrency (`asyncio`)**, **Data Validation (`Pydantic`)**, **Universal LLM Routing (`LiteLLM`)**, and a **Beautiful Terminal UI (`Rich` & `Typer`)**.

## 🚀 Features

- **Concurrent Execution:** Queries multiple LLMs simultaneously via `asyncio`. You wait 5 seconds total, not 15 seconds sequentially.
- **LLM-as-a-Judge Architecture:** Uses an MoE (Mixture of Experts) approach. Cheaper models generate distinct reasoning paths; a premium model evaluates them.
- **Strict Structured Outputs:** Enforces strict JSON schemas using Pydantic, ensuring the LLM always returns parsable `reasoning` and `final_answer` fields.
- **Cross-Provider Routing:** Uses LiteLLM to query Google Gemini and OpenAI models using the exact same syntax.

---

## 📋 Prerequisites

To run this engine, you will need:
1. Python 3.10 or higher.
2. [uv by Astral](https://docs.astral.sh/uv/) installed on your machine (`curl -LsSf https://astral.sh/uv/install.sh | sh`).
3. An OpenAI API Key.
4. A Google Gemini API Key.

---

## 🛠️ Installation & Setup

We use `uv` for lightning-fast virtual environment creation and package installation.

**1. Clone the repository and navigate into it**
```bash
git clone <your-repo-url>
cd selfConsistencyEngine
```
# Setup 
1. Install dependencies: uv sync
2. Create .env file  with: OPEN_API_KEY=your_openai_key_here
GEMINI_API_KEY=your_gemini_key_here
3. uv run -m cli.main " here you can ask your question "
