"""Вызовы моделей (Ollama/Claude/OpenRouter) + fallback. Перенесено из main.py v4
без изменения логики."""

from typing import Dict, Tuple

import requests

from .prompts import SYSTEM_PROMPT_SHORT


def call_ollama(config: Dict, prompt_data: Dict) -> Tuple[str, bool]:
    url = f"{config['ollama_url']}/api/generate"
    payload = {
        "model": config["ollama_model"],
        "system": SYSTEM_PROMPT_SHORT[:2000],
        "prompt": prompt_data["prompt"],
        "stream": False,
        "options": {
            "temperature": 0.7,
            "num_predict": 2048,
            "num_ctx": 8192,
            # /api/generate — это raw-completion, не chat: без стоп-строк модель не
            # видит границы своей реплики и дописывает выдуманные ходы игрока.
            "stop": ["\n👤", "\nИгрок:", "\n🎓", "\nНаставник:"],
        }
    }
    try:
        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json().get("response", "")
        return (result, True) if result else ("[Ошибка: пустой ответ]", False)
    except requests.exceptions.ConnectionError:
        return "[ОШИБКА] Не могу подключиться к Ollama. Запусти: ollama serve", False
    except requests.exceptions.Timeout:
        return "[ОШИБКА] Модель слишком долго думает. Попробуй упростить вопрос.", False
    except Exception as e:
        return f"[ОШИБКА] {str(e)}", False


def call_claude_api(config: Dict, prompt_data: Dict) -> Tuple[str, bool]:
    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "x-api-key": config["api_key"],
        "Content-Type": "application/json",
        "anthropic-version": "2023-06-01"
    }
    payload = {
        "model": config["api_model"],
        "max_tokens": 4096,
        "system": prompt_data["system"],
        "messages": [{"role": "user", "content": prompt_data["user"]}]
    }
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=60)
        response.raise_for_status()
        return response.json()["content"][0]["text"], True
    except Exception as e:
        return f"[ОШИБКА Claude API] {str(e)}", False


def call_openrouter(config: Dict, prompt_data: Dict) -> Tuple[str, bool]:
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {config['api_key']}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": config.get("api_model", "anthropic/claude-3.5-sonnet"),
        "messages": [
            {"role": "system", "content": prompt_data["system"]},
            {"role": "user", "content": prompt_data["user"]}
        ]
    }
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=60)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"], True
    except Exception as e:
        return f"[ОШИБКА OpenRouter] {str(e)}", False


def call_api_with_fallback(config: Dict, prompt_data: Dict, rebuild_local_prompt) -> Tuple[str, str]:
    """rebuild_local_prompt: callable(user_content) -> prompt_data для Ollama, используется
    только если API упал и включён fallback."""
    provider = config["api_provider"]

    if provider == "claude":
        response, success = call_claude_api(config, prompt_data)
    elif provider == "openrouter":
        response, success = call_openrouter(config, prompt_data)
    else:
        return f"[ОШИБКА] Неизвестный провайдер: {provider}", "error"

    if success:
        return response, "api"

    if config.get("api_fallback_to_local", True):
        print("🔄 Fallback на локальную модель...")
        user_content = prompt_data["user"].split("[ТЕКУЩИЙ ВОПРОС]")[-1].replace("Игрок:", "").strip()
        ollama_prompt = rebuild_local_prompt(user_content)
        local_response, local_success = call_ollama(config, ollama_prompt)
        if local_success:
            return local_response, "local"

    return response, "error"
