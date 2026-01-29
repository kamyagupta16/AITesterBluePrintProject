import requests
import json

def test_ollama():
    url = "http://localhost:11434/api/tags"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print("Successfully connected to Ollama!")
            models = response.json().get('models', [])
            print("Available models:")
            for m in models:
                print(f"- {m['name']}")
            return True
        else:
            print(f"Ollama responded with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"Failed to connect to Ollama: {str(e)}")
        return False

if __name__ == "__main__":
    test_ollama()
