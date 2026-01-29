import requests
import json

def test():
    try:
        payload = {
            "model": "llama3.2",
            "prompt": "hi",
            "stream": False
        }
        res = requests.post("http://localhost:11434/api/generate", json=payload, timeout=10)
        print(f"Status: {res.status_code}")
        print(f"Response: {res.text[:100]}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test()
