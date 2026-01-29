# SOP: Local Test Case Generation
## Goal
Generate deterministic, high-quality test cases from user requirements using a local LLM (Ollama).

## Inputs
- `user_input`: String containing code snippets or natural language requirements.
- `prompt_template`: The "Golden Prompt" used to structure the LLM response.

## Logic Flow
1. **Validation**: Ensure input is not empty.
2. **Preprocessing**: Wrap `user_input` in the `prompt_template`.
3. **LLM Request**: Call `tools/ollama_generator.py` with the populated prompt.
4. **Parsing**: Extract key fields (Title, Steps, Expected Result, Code) from the LLM output.
5. **Validation (Self-Healing)**: Check if the output follows the expected structure. If not, retry once with a corrective prompt.
6. **Delivery**: Return a structured JSON response to the UI.

## Edge Cases
- **Ollama Offline**: UI must display a clear error message.
- **Garbage Input**: LLM should return a "Clarification required" message.
- **Incomplete Output**: Self-healing logic must attempt to fix missing fields.
