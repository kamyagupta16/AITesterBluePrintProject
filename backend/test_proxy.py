import requests
import json
import os

def test_no_proxy():
    session = requests.Session()
    session.trust_env = False  # Bypasses proxies
    url = "http://127.0.0.1:11434/api/generate"
    payload = {
        "model": "llama3.2:latest",
        "prompt": "hi",
        "stream": False
    }
    try:
        print("Testing connection with trust_env=False...")
        res = session.post(url, json=payload, timeout=30)
        print(f"Status: {res.status_code}")
        print(f"Response: {res.json()['response']}")
    except Exception as e:
        print(f"Failed: {e}")

if __name__ == "__main__":
    test_no_proxy()
