"""Конфигурация Code Souls. Секреты (API-ключи) берутся из окружения, не из кода."""

import os

CONFIG = {
    # Ollama (локальная модель)
    "ollama_url": os.environ.get("CODE_SOULS_OLLAMA_URL", "http://localhost:11434"),
    "ollama_model": os.environ.get("CODE_SOULS_OLLAMA_MODEL", "deepseek-coder-v2:16b"),

    # API (опционально)
    "use_api": os.environ.get("CODE_SOULS_USE_API", "").lower() in ("1", "true", "yes"),
    "api_provider": os.environ.get("CODE_SOULS_API_PROVIDER", "claude"),  # "claude" или "openrouter"
    "api_key": os.environ.get("CODE_SOULS_API_KEY", ""),
    "api_model": os.environ.get("CODE_SOULS_API_MODEL", "claude-3-5-sonnet-20241022"),
    "api_fallback_to_local": True,

    # Контекст
    "anchor_interval": 5,
    "max_context_tokens": 6000,
    "context_recent_limit": 15,
    "context_important_limit": 10,

    # XP
    "xp_per_code_written": 30,
    "xp_per_location_unlocked": 100,
    "xp_per_level_up": 50,

    # Роутер
    "api_complexity_threshold": 0.7,
}

GAME_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game_data")
WORLD_FILE = os.path.join(GAME_DATA_DIR, "world.json")
BOSSES_FILE = os.path.join(GAME_DATA_DIR, "bosses.json")
