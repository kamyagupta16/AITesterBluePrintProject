import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

def generate_test_case(prompt: str):
    """
    Deterministic tool to call Ollama API for test case generation.
    """
    session = requests.Session()
    session.trust_env = False  # Bypasses system proxies
    
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1,
            "top_p": 0.9
        }
    }
    
    try:
        response = session.post(OLLAMA_URL, json=payload, timeout=300)
        response.raise_for_status()
        result = response.json()
        return {
            "success": True,
            "response": result.get("response", ""),
            "raw": result
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Connection Error: {str(e)}"
        }

if __name__ == "__main__":
    # Test execution
    test_prompt = "Generate a unit test for a simple sum(a, b) function."
    print(json.dumps(generate_test_case(test_prompt), indent=2))
