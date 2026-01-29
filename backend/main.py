from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
import os
from tools.ollama_generator import generate_test_case

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="B.L.A.S.T. Testcase Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Assuming we run from the backend directory or project root
frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/web", StaticFiles(directory=frontend_dir), name="web")

class GenerationRequest(BaseModel):
    user_input: str
    template: str = ""

@app.get("/")
async def read_index():
    return {"message": "B.L.A.S.T. API is running. Visit /web/index.html"}

@app.post("/api/generate")
async def handle_generate(request: GenerationRequest):
    try:
        if not request.user_input:
            raise HTTPException(status_code=400, detail="Input cannot be empty")

        # Use the template provided or a default one
        full_prompt = request.template.replace("{input}", request.user_input) if "{input}" in request.template else f"Generate test cases for: {request.user_input}"
        
        print(f"DEBUG: Generating test cases for: {request.user_input[:50]}...")
        result = generate_test_case(full_prompt)
        
        if not result["success"]:
            print(f"ERROR in generate_test_case: {result.get('error')}")
            raise HTTPException(status_code=500, detail=result["error"])
        
        return {
            "output": result["response"],
            "status": "success"
        }
    except Exception as e:
        import traceback
        print(f"CRITICAL ERROR: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8001))
    uvicorn.run(app, host="127.0.0.1", port=port)
