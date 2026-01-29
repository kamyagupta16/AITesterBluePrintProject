# B.L.A.S.T. Local Testcase Generator 🚀

A high-performance, local LLM-powered test case generator built with the **B.L.A.S.T.** protocol and **A.N.T. 3-layer architecture**.

## ✨ Features
- **Local First**: Runs entirely on your machine via Ollama (llama3.2).
- **Premium UI**: Sleek glassmorphism dashboard.
- **3-Layer Architecture**: Separation of concerns for reliability.
- **Copy-to-Clipboard**: Quick integration for your workflow.
- **Markdown Support**: Beautifully formatted test cases.

## 🏗️ Architecture & Workflow

The project follows the **A.N.T. (Agentic, Network, Tool)** 3-layer architecture for deterministic LLM operations.

```mermaid
graph TD
    User([User]) -->|Inputs Requirements| UI[Premium Frontend - HTML/JS/CSS]
    UI -->|POST /api/generate| L2[Layer 2: Navigation - FastAPI]
    
    subgraph Architecture_Layers [B.L.A.S.T. System Design]
        L1[Layer 1: Architecture - SOPs/Logic]
        L2[Layer 2: Navigation - Server/Router]
        L3[Layer 3: Tools - Python/Ollama Bridge]
    end
    
    L2 -.->|Consults SOP| L1
    L2 -->|Wraps with Template| L3
    L3 -->|REST Request| Ollama[Local Ollama API]
    Ollama -->|Inference| Model((Llama 3.2))
    Model -->|Generated Markdown| Ollama
    Ollama --> L3
    L3 -->|Structured Response| L2
    L2 -->|JSON Output| UI
    UI -->|Stylized Test Cases| User
```

### Layer Breakdown
- **Layer 1 (Architecture)**: Standard Operating Procedures (SOPs). Defines the "Golden Rule" for how test cases must be shaped.
- **Layer 2 (Navigation)**: The decision-making brain (FastAPI). Routes user input, applies prompt templates, and handles error recovery.
- **Layer 3 (Tools)**: Deterministic, atomic Python scripts. Handles the low-level communication with the local Ollama instance.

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
