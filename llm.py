import os
import json
import requests

OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

# DEFAULT MODEL FOR OPENROUTER
DEFAULT_OR_MODEL = "openai/gpt-4o-mini"
DEFAULT_OAI_MODEL = "gpt-4o-mini"

def _call_openrouter(messages, model=DEFAULT_OR_MODEL, temperature=0.2):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": 2000
    }

    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()


def _call_openai_rest(messages, model=DEFAULT_OAI_MODEL, temperature=0.2):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": 2000
    }

    r = requests.post(url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()


def call_llm(system_prompt: str, user_prompt: str, model=None, temperature=0.2):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})

    messages.append({"role": "user", "content": user_prompt})

    # PRIORITY 1 — OpenRouter
    if OPENROUTER_KEY:
        raw = _call_openrouter(messages, model or DEFAULT_OR_MODEL, temperature)
    # PRIORITY 2 — OpenAI
    elif OPENAI_KEY:
        raw = _call_openai_rest(messages, model or DEFAULT_OAI_MODEL, temperature)
    else:
        raise RuntimeError("No LLM API key found.")

    # Extract content safely
    content = None
    try:
        content = raw["choices"][0]["message"]["content"]
    except:
        try:
            content = raw["choices"][0].get("text")
        except:
            content = json.dumps(raw)

    return content, raw
