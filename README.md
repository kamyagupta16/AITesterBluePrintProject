# B.L.A.S.T. Local Testcase Generator 🚀

A high-performance, local LLM-powered test case generator built with the **B.L.A.S.T.** protocol and **A.N.T. 3-layer architecture**.

## ✨ Features
- **Local First**: Runs entirely on your machine via Ollama (llama3.2).
- **Premium UI**: Sleek glassmorphism dashboard.
- **3-Layer Architecture**: Separation of concerns for reliability.
- **Copy-to-Clipboard**: Quick integration for your workflow.
- **Markdown Support**: Beautifully formatted test cases.

## 🏗️ Architecture
- **Layer 1 (Architecture)**: SOPs and technical descriptors.
- **Layer 2 (Navigation)**: FastAPI backend routing logic.
- **Layer 3 (Tools)**: Deterministic Python scripts for LLM interaction.

## 🚀 Getting Started

### Prerequisites
1.  **Ollama**: [Download & Install](https://ollama.com/)
2.  **Model**: `ollama pull llama3.2`
3.  **Python**: 3.10+

### Setup
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install fastapi uvicorn requests python-dotenv
    ```
3.  Set up environment variables in `backend/.env`.

### Running the App
1.  **Start Ollama** (with CORS enabled):
    ```powershell
    $env:OLLAMA_ORIGINS="*"; ollama serve
    ```
2.  **Start Backend**:
    ```bash
    cd backend
    python main.py
    ```
3.  **Access UI**:
    Open `http://127.0.0.1:8001/web/index.html` in your browser.

## 🛠️ Built With
- **FastAPI**: Backend API.
- **Ollama**: Local LLM execution.
- **Vanilla JS/CSS**: Premium Frontend.

## 📜 License
MIT
