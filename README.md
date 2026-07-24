# Code Souls

RPG, в которой боссы — это инженерные задачи, а не темы из учебника. Программирование
как открытый мир: Python — стартовая локация, каждая технология — новый регион, каждый
крупный проект — босс. Философия и мотивация подробно описаны в [VISION.md](VISION.md).

## Как это работает

- Играешь в CLI-диалоге с наставником (LLM — Ollama локально или API).
- Наставник **не решает исход игры** — он только объясняет и создаёт атмосферу.
- Побеждён ли босс, решает Python: код, который ты присылаешь, проверяется через
  AST-анализ на соответствие критериям босса (нужные конструкции, запрещённые
  конструкции, минимум функций/классов).

Подробнее — [ARCHITECTURE.md](ARCHITECTURE.md) (как устроено), [WORLD.md](WORLD.md)
(локации и боссы), [GAME_DESIGN.md](GAME_DESIGN.md) (механики и баланс).

## Быстрый старт

```bash
# 1. Запусти Ollama и скачай модель
ollama serve
ollama pull deepseek-coder-v2:16b

# 2. Установи зависимости
pip install rich requests

# 3. Запусти игру
python3 main.py
```

Опционально можно подключить внешний API (Claude/OpenRouter) вместо/поверх
локальной модели через переменные окружения:

```bash
export CODE_SOULS_USE_API=true
export CODE_SOULS_API_PROVIDER=claude
export CODE_SOULS_API_KEY=sk-...
```

## Команды в игре

`/status`, `/achievements`, `/history`, `/codehistory`, `/export`, `/boss <имя>`,
`/xp <число>`, `/reset`, `/clear`, `/quit`.

## Структура проекта

```
code_souls/
  engine/     — игровые правила: state, история, XP, боссы (AST-проверка), локации
  narrator/   — LLM: промпты, вызовы моделей, контекст, роутинг API/локалка
  game.py     — оркестрация Engine + Narrator
  cli.py      — CLI-цикл
game_data/    — данные мира (world.json) и критерии боссов (bosses.json)
tests/        — unit-тесты (pytest)
main.py       — точка входа
```

## Тесты

```bash
python3 -m pytest tests/ -v
```

## Статус проекта

Сейчас — Phase 0.5 (см. [ROADMAP.md](ROADMAP.md)): базовый цикл работает, критерии
заданы для первых трёх локаций. Технологии добавляются в проект только по мере
того, как они реально изучены — подробности в [DEVLOG.md](DEVLOG.md).
