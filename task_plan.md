# Task Plan - Local LLM Testcase Generator

## Phase 1: B - Blueprint (Vision & Logic) 🟢
- [ ] **Discovery**: Answer the 5 North Star questions.
- [ ] **Research**: Identify resources for Ollama API and test case templates.
- [ ] **Data-First Rule**: Finalize JSON Data Schema in `gemini.md`.
- [ ] **Approve Blueprint**: Get confirmation from USER.

## Phase 2: L - Link (Connectivity) ✅
- [x] Verified Ollama is running.
- [/] Pulling `llama3.2` model.
- [x] Created minimal UI link (`web/app.js`).

## Phase 3: A - Architect (The Build) ✅
- [x] Created Layer 1: SOP (`architecture/SOP_TestCaseGeneration.md`).
- [x] Created Layer 2: Navigation (`main.py` FastAPI bridge).
- [x] Created Layer 3: Tools (`tools/ollama_generator.py`).
- [x] Unified UI with 3-layer back-end.

## Phase 4: S - Stylize (Stylize & Refine) ✅
- [x] Restructured into `backend/` and `frontend/` folders.
- [x] Implemented Premium UI refinements (loading dots, copy buttons).
- [x] Added relative path mapping in FastAPI for organized delivery.
- [ ] Implement the official user-provided prompt template.

## Phase 4: UI/UX & Styling 🎨
- [ ] Design and implement a premium web dashboard for the generator.
- [ ] Add visualizations for test case generation progress.

## Phase 5: Testing & Refinement 🧪
- [ ] Test with various input scenarios.
- [ ] Refine prompts based on output quality.
- [ ] Final documentation and workflow setup.
