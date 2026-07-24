"""Эвристика выбора между локальной моделью и API + fallback. Перенесено из main.py v4
без изменения логики (routing — не игровое правило, а эксплуатационная забота Narrator)."""

from typing import Dict

from .context import ContextManager

COMPLEX_INDICATORS = [
    "архитектура", "system design", "распределенн", "distributed",
    "микросервис", "microservice", "консенсус", "consensus",
    "оптимизация", "optimization", "производительность", "performance",
    "безопасность", "security", "шифрование", "encryption",
    "интерпретатор", "interpreter", "компилятор", "compiler",
    "операционная система", "operating system", "kernel",
    "сложный", "сложно", "непонятно совсем", "в тупике",
    "паттерн", "pattern", "design pattern",
    "рефакторинг", "refactoring", "legacy", "масштабирование"
]

SIMPLE_INDICATORS = [
    "привет", "спасибо", "понял", "ясно", "ок",
    "как работает", "что такое", "объясни",
    "простой", "легкий", "базовый", "начальный",
]


def detect_complexity(user_input: str, context: ContextManager) -> float:
    user_lower = user_input.lower()

    found_complex = sum(1 for ind in COMPLEX_INDICATORS if ind in user_lower)
    found_simple = sum(1 for ind in SIMPLE_INDICATORS if ind in user_lower)

    complexity = 0.3 + (found_complex * 0.12) - (found_simple * 0.08)

    if len(user_input) > 500:
        complexity += 0.1
    elif len(user_input) < 30:
        complexity -= 0.1
    if context.is_code(user_input):
        complexity += 0.15

    return max(0.0, min(1.0, complexity))


def should_use_api(config: Dict, complexity: float) -> bool:
    if not config["use_api"] or not config["api_key"]:
        return False
    return complexity >= config["api_complexity_threshold"]
