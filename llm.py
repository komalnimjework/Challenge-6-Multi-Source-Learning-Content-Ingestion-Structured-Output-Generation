import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def run_llm(prompt):
    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )
    return res.json()["response"]
