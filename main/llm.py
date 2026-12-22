import os
import requests

PROVIDERS = {
    "ollama": {
        "url": "http://localhost:11434/v1/chat/completions",
        "key": "ollama",
        "model": "llama3.2",
    },
    "groq": {
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "key": os.environ.get("GROQ_API_KEY"),
        "model": "llama-3.3-70b-versatile",
    },
}

# Ask Model

def ask_model(system_prompt, history):
    p = PROVIDERS[os.environ.get("LLM_PROVIDER", "ollama")]
    r = requests.post(
        p["url"],
        headers={"Authorization": f"Bearer {p['key']}"},
        json={
            "model": p["model"],
            "messages": [{"role": "system", "content": system_prompt}] + history,
            "max_tokens": 500,
        },
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


