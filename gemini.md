# Gemini.md - Project Constitution

## Data Schemas
### ChatMessage
```json
{
  "role": "user | assistant",
  "content": "string",
  "timestamp": "ISO-8601"
}
```

### PromptTemplate
```json
{
  "templateName": "string",
  "templateText": "string",
  "variables": ["string"]
}
```

### OllamaRequest
```json
{
  "model": "llama3.2",
  "prompt": "string",
  "stream": false,
  "options": {
    "temperature": 0.2
  }
}
```

### TestCaseOutput
```json
{
  "title": "string",
  "steps": ["string"],
  "expectedResults": "string",
  "codeSnippet": "string"
}
```

## Behavioral Rules
1. **Local First**: All LLM processing must stay local via Ollama.
2. **Deterministic Output**: Prompts should be tuned to provide consistent JSON or Code structures.
3. **Self-Healing**: If generation fails or produces invalid syntax, the system should attempt a repair or flag the error clearly.

## Architectural Invariants
1. **A.N.T. 3-Layer Architecture**:
   - **Layer 1: Agentic (Logic)**: Business logic and prompt management.
   - **Layer 2: Network (Bridge)**: Ollama API interface.
   - **Layer 3: Tools/UI**: User interaction and file management.
