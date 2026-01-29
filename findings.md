# Findings & Research

## Project Overview
- **Goal**: Build a local LLM Testcase generator using Ollama.
- **Protocol**: Following B.L.A.S.T. protocol.
- **Architecture**: A.N.T. 3-layer architecture.

## Research Items
### Ollama Integration
- **Endpoint**: `http://localhost:11434/api/generate` (Standard REST API) or `http://localhost:11434/api/chat`.
- **Library**: `ollama` Python package or direct HTTP requests.
- **Model Recommendation**: `codellama` (7b/13b/34b) for code generation, `llama3` for general logic and requirements parsing.
- **Format**: JSON mode can be enabled in Ollama to ensure deterministic output for parsing test cases.

## Constraints & Requirements
- **North Star**: Web-based UI (Chat style) for local LLM test case generation using a predefined template.
- **Model**: `llama3.2` (via Ollama).
- **Integrations**: Ollama API (`localhost:11434`).
- **Delivery**: UI-based output.
- **Rules**: Local only, Template-driven generation.
