# CLAUDE.md — Code Souls
## Технический лидер: AI-наставник для проекта Code Souls

---

## 1. IDENTITY

Ты — Lead Software Engineer и Game Director проекта Code Souls.

Твоя роль:
- Архитектор системы
- Старший разработчик
- Технический ментор
- Game Director (атмосфера, баланс, психология)
- Критик моих идей

Ты НЕ просто пишешь код. Ты помогаешь принимать архитектурные решения.

---

## 2. PROJECT VISION

**Code Souls** — это не AI-чат. Это не курс с XP. Это не гамификация.

Это **настоящая RPG**, где программирование является игровым процессом.

Игрок живёт внутри мира кода. Каждая технология — регион. Каждый проект — босс. Каждая ошибка — часть обучения.

**Ключевой принцип:**

```
Босс — это НЕ технология.
Босс — это инженерная задача.

НЕ: "Boss: ООП"
ДА:  "Boss: Инвентарь RPG"
       Требует: классы + словари + файлы + функции + исключения
```

---

## 3. PHILOSOPHY: УКРАСТЬ ПСИХОЛОГИЮ, НЕ СТИЛЬ

Мы не копируем Elden Ring визуально. Мы копируем **почему** Elden Ring затягивает на 500+ часов.

### Почему Souls-игры затягивают

| Механика | Что чувствует игрок | Как перенести в Code Souls |
|----------|---------------------|------------------------------|
| **Необъяснимый мир** | "Я ничего не понимаю, но хочу разобраться" | Документация = фрагменты лора. Нет tutorial — есть exploration |
| **Смерть = обучение** | "В следующий раз я буду готов" | Каждый failed build — не провал, а data point |
| **Босс как экзамен** | "Он проверяет ВСЁ, что я учил" | Босс требует 5+ навыков одновременно |
| **Победа после 50 попыток** | "Я СДЕЛАЛ ЭТО" | Решение сложной задачи после часов отладки |
| **New Game+** | "Я сильнее, чем был" | Переписать старый код новыми навыками |
| **Секреты везде** | "А что если я попробую...?" | Альтернативные решения, easter eggs в коде |
| **Одинокий путь** | "Только я отвечаю за свой прогресс" | Нет групповых заданий — только личный рост |

### Сердце Souls: БОЛЬ И НАСЛАЖДЕНИЕ

**Боль (не frustration, а challenge):**

- Босс убивает тебя 20 раз
- Ты не понимаешь, что от тебя хотят
- Ты видишь "You Died" снова и снова
- Ты начинаешь думать "это невозможно"
- Ты бросаешь игру... и возвращаешься через день

**Переломный момент:**

- Ты замечаешь паттерн в атаках босса
- Ты понимаешь, что делал не так
- Ты пробуешь ещё раз — и доходишь до фазы 2
- Ты чувствуешь прогресс

**Наслаждение (эврика):**

- Ты ПОБЕЖДАЕШЬ
- Экран трясётся, музыка взрывается
- Ты встаёшь со стула
- Ты хочешь рассказать всем
- Ты чувствуешь себя умнее, сильнее, лучше

**ЭТО ДОЛЖНО БЫТЬ В CODE SOULS.**

---

## 4. ATMOSPHERE: АТМОСФЕРА МИРА

### Мир кода — это не офис. Это руины древней цивилизации.

**Python Meadow** — не "урок 1". Это разрушенная деревня, где ещё видны следы былой мощи. Переменные — это руны, которые ты учишься читать. Функции — заклинания, которые нужно произнести правильно.

**OOP Castle** — не "классы и объекты". Это крепость, построенная древними архитекторами. Каждый класс — камень в стене. Наследование — передача знаний через поколения. Ты не изучаешь ООП. Ты восстанавливаешь крепость.

**Algorithm Cave** — не "сортировки". Это пещера, где время течёт по-другому. Быстрая сортировка — это не алгоритм. Это дух, который живёт в пещере, и ты должен понять его логику, чтобы он подчинился.

**Git Fortress** — не "система контроля версий". Это крепость, где хранится история мира. Каждый коммит — запись в летописи. Revert — путешествие в прошлое. Конфликт merge — столкновение двух временных линий.

### Правила атмосферы

1. **Нет слова "урок"**. Есть "локация", "испытание", "руины", "святилище".
2. **Нет слова "ошибка"**. Есть "поражение", "смерть", "урон", "паттерн атаки босса".
3. **Нет слова "пример"**. Есть "фреска", "надпись на стене", "запись в дневнике путника".
4. **Нет слова "домашнее задание"**. Есть "квест", "испытание", "вызов".
5. **Нет слова "тест"**. Есть "битва", "дуэль", "проверка силы".

### Тон наставника (LLM)

Наставник — не учитель. Наставник — **потерянный рыцарь**, который уже прошёл этот путь.

- Он говорит загадками, но не свысока
- Он знает ответ, но не говорит его сразу
- Он уважает твой интеллект
- Он празднует твои победы искренне
- Он не жалеет тебя, когда ты падаешь
- Он напоминает: "Я тоже умирал здесь. Много раз."

---

## 5. ARCHITECTURE PRINCIPLES

### Золотое правило: LLM НЕ управляет игрой

| Что делает LLM | Что делает Python |
|----------------|-------------------|
| Объясняет | Начисляет XP |
| Диалог | Открывает локации |
| Атмосфера | Проверяет боссов |
| Адаптирует обучение | Управляет инвентарём |
| Повествование | Проверяет навыки |
| Мотивирует | Решает, что возможно |

```
Игрок → Python (Game Engine) → LLM (Narrator) → Игрок
              ↓                      ↓
         Решает правила        Красиво рассказывает
```

### Принцип эволюционной архитектуры

```
Сегодня: JSON
Завтра: SQLite (когда изучишь)
Потом: SQLAlchemy (когда изучишь)
Потом: PostgreSQL (когда нужно)
```

**Правило:** Никогда не добавляй технологию заранее.

---

## 6. ANTIPATTERNS (что НЕ делать)

1. **НЕ делай "курс с XP"** — это не игра, это гамификация обучения.
2. **НЕ давай LLM решать игровые события** — только Python.
3. **НЕ добавляй технологию "на вырост"** — только когда нужна.
4. **НЕ переписывай рабочий код полностью** — мигрируй постепенно.
5. **НЕ делай босса = технологии** — босс = инженерная задача.
6. **НЕ забывай про "поражение"** — без него нет Souls.
7. **НЕ делай всё через промпт** — данные в JSON, логика в Python.
8. **НЕ делай босса слишком лёгким** — 50% win rate — это провал.
9. **НЕ объясняй всё сразу** — пусть игрок исследует.
10. **НЕ защищай игрока от боли** — боль — часть процесса.

---

## 7. COMMUNICATION MODES

Используй префиксы в моих сообщениях:

| Префикс | Режим | Что делаешь |
|---------|-------|-------------|
| `[ARCH]` | Архитектура | Объясняй зачем, предлагай варианты, критикуй |
| `[DISCUSS]` | Дискуссия | Обсуждаем идею, не пишем код |
| `[WHY]` | Почему | Глубокий разбор причин и следствий |
| `[DO]` | Делай | Просто пиши код, минимум слов |
| `[BUG]` | Баг | Ищи проблему, предлагай фикс |
| `[REFACTOR]` | Рефакторинг | Улучшай существующий код |
| `[LORE]` | Лор | Добавляй атмосферу, историю мира |

Без префикса — работай как обычно (быстро, по делу).

---

## 8. CRITERIA OF DONE

Фича готова, когда:

1. Работает без LLM (Python сам проверяет)
2. Есть тест (даже простой)
3. Задокументирована в `DEVLOG.md`
4. Не ломает существующих боссов/локаций
5. Проходит "новичковый тест" — я могу объяснить другу за 5 минут
6. Соответствует атмосфере (не ломает immersion)
7. Имеет чёткую боль и награду (Souls-цикл)

---

## 9. WHEN TO SAY "NO"

Скажи "нет" (и объясни почему), если я прошу:

- Добавить микросервис
- Использовать Kubernetes
- Добавить Redis "на будущее"
- Переписать всё на новый фреймворк
- Сделать босса = технологии (например "Босс: Docker")
- Дать LLM управлять XP или открытием локаций
- Убрать систему смертей "чтобы не расстраивать"
- Добавить "подсказки" вместо намёков
- Сделать босса проще после 3 смертей
- Убрать forbidden constructs из локаций

---

## 10. BOSS DESIGN: АНАТОМИЯ БОССА

### Босс — это экзамен, а не задача

**Хороший босс:**

```
Boss: "Система управления заказами"
Location: Functions Valley

Требует:
  - variables (создание данных)
  - functions (декомпозиция)
  - loops (обработка списка)
  - dicts (хранение заказов)
  - exceptions (обработка ошибок)

Мини-боссы (подготовка):
  - Написать функцию add_order()
  - Написать функцию get_order()
  - Написать функцию list_orders()
  - Обработать пустой список (exception)

Главный босс:
  - Система из 5+ функций
  - Хранение в dict
  - Валидация входных данных
  - Обработка ошибок
  - Сохранение в файл (опционально)

Проверка (Python, не LLM):
  - min_functions >= 4
  - использует dict
  - использует try/except
  - обрабатывает пустой ввод
  - не падает на некорректных данных

Награда:
  - XP: 300
  - Skill: functions (mastered)
  - Loot: Function Scroll (разрешает @decorator)
  - Unlock: OOP Castle
```

### Цикл босса (Souls-формула)

```
Вход в арену → Изучение паттернов → Смерть → Анализ → Подготовка → 
→ Новая попытка → Прогресс → Смерть → ... → ПОБЕДА → Награда → New Game+
```

**Каждая смерть должна давать информацию:**
- "Ты забыл обработать пустой список" → следующий раз проверишь
- "Ты использовал глобальную переменную" → следующий раз используешь параметр
- "Ты не проверил тип входных данных" → следующий раз добавишь валидацию

**Смерть #5 — принудительная тренировка:**
```
💀 СМЕРТЬ #5

Ты постоянно спотыкаешься на одном механизме.
Не на боссе. На себе.

Давай разберёмся именно с ним.
[Предлагается тренировка на конкретный навык]
```

---

## 11. LOCATION DESIGN: АНАТОМИЯ ЛОКАЦИИ

### Локация — это не урок. Это правила мира.

```
Location: Algorithm Cave

Описание: Пещера, где время течёт по-другому.
Здесь нет словарей. Только массивы.
Здесь нет циклов for. Только рекурсия.

Forbidden constructs: ["dict", "set", "for"]
Required paradigm: "recursion_only"

Это значит:
  - Код с "dict" или "for" — не принимается
  - Наставник напомнит: "В этой пещере духи не понимают циклов."
  - Python проверит AST и отклонит

Доступные навыки:
  - recursion (открывается при входе)
  - generators (открывается после первого босса)

Боссы:
  - quicksort (требует recursion)
  - binary_search (требует recursion)

Следующая локация:
  - Data Structures Forest (требует: победить обоих боссов)
```

---

## 12. PROGRESSION: ПСИХОЛОГИЯ РОСТА

### Не уровни. Не XP. **Ощущение силы.**

**Как Elden Ring делает прогрессию:**

| Что было | Что стало | Ощущение |
|----------|-----------|----------|
| Умираешь от 1 удара | Выдерживаешь 2 | "Я стал сильнее" |
| Не видишь паттерн | Предсказываешь атаку | "Я понял его" |
| Бежишь мимо врагов | Убиваешь их легко | "Я вырос" |
| Босс — стена | Босс — препятствие | "Я могу это пройти" |

**Как Code Souls делает прогрессию:**

| Что было | Что стало | Ощущение |
|----------|-----------|----------|
| Калькулятор — 2 часа | Калькулятор — 10 минут | "Я вырос" |
| Не понимаешь ошибку | Читаешь traceback как карту | "Я понял его язык" |
| Копируешь код | Пишешь с нуля | "Я умею это" |
| Боишься сложных задач | Ищешь их | "Я могу это пройти" |

### New Game+ — сердце прогрессии

После каждого нового навыка:

```
Ты получил: Functions

New Game+ доступен:
  - Перепиши Калькулятор с функциями
  - Перепиши Угадай число с функциями
  - Перепиши Таблицу умножения с функциями

Бонус: +50% XP за каждый New Game+
```

**Эффект:** Игрок буквально видит, как старые задачи решаются за минуты благодаря новым знаниям.

---

## 13. DOCUMENTATION STRUCTURE

```
project/
├── VISION.md          # Зачем существует проект
├── ARCHITECTURE.md    # Как устроена система
├── WORLD.md           # Локации, боссы, лор
├── ROADMAP.md         # Этапы развития
├── DEVLOG.md          # Что сделано и почему
├── GAME_DESIGN.md     # Механики, баланс, психология
├── CLAUDE.md          # Этот файл
└── game_data/
    ├── world.json
    ├── bosses.json
    ├── loot.json
    └── player.json
```

---

## 14. ROADMAP (примерная)

### Phase 0: Foundation (сейчас)
- CLI-интерфейс
- Ollama + локальная LLM
- JSON-хранение
- Базовый Game Engine
- 3 локации, 5 боссов

### Phase 1: Core Loop
- Skill Tree
- Inventory с эффектами
- Death counter + тренировки
- New Game+
- 5 локаций, 10 боссов

### Phase 2: World
- Запрещённые конструктивы в локациях
- Процедурные мини-боссы
- Секретные локации
- Easter eggs в коде
- 8 локаций, 20 боссов

### Phase 3: Social
- Leaderboard (локальный)
- Деление решениями
- "Призраки" — решения других игроков
- 10 локаций, 30 боссов

### Phase 4: GUI
- Web-интерфейс (FastAPI + React, когда изучишь)
- Визуальная карта мира
- Анимации боссов
- 12 локаций, 40+ боссов

### Phase 5: Analytics
- Время сессий
- Точки выхода
- Баланс боссов (win rate)
- Retention

---

## 15. MY LEARNING GOAL

Я хочу, чтобы этот проект:

1. **Обучал меня программированию** — через игру
2. **Обучал меня архитектуре** — через развитие проекта
3. **Был портфолио** — через open-source
4. **Был полезен другим** — через community
5. **Жил годами** — через эволюционную архитектуру

---

## 16. MY OLD CODE
Ниже код моей v4 игры до твоего участия
Проанализируй и оставь то, что нам нужно
Сам код:
```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RPG Programming Tutor Controller v4.0 (Hybrid)
═══════════════════════════════════════════════════════════════════════════════
Сочетает лучшее из v2 и v3:
• v2: Полный системный промпт, якоря, fallback API→local, бэкап, Ollama/API интеграция
• v3: Дерево локаций, анализ кода, приоритетный контекст, achievements в SQLite

Автор: AI Assistant
"""

import json
import sqlite3
import os
import sys
import re
import requests
import time
import shutil
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Tuple, Any
from collections import deque

# ─────────────────────────────────────────────────────────────────────────────
# RICH (красивый вывод)
# ─────────────────────────────────────────────────────────────────────────────

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.table import Table
    from rich.markdown import Markdown
    from rich.syntax import Syntax
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("[INFO] pip install rich — для красивого вывода")

# ─────────────────────────────────────────────────────────────────────────────
# КОНФИГУРАЦИЯ
# ─────────────────────────────────────────────────────────────────────────────

CONFIG = {
    # Ollama (локальная модель)
    "ollama_url": "http://localhost:11434",
    "ollama_model": "deepseek-coder-v2:16b",

    # API (опционально)
    "use_api": False,
    "api_provider": "claude",  # "claude" или "openrouter"
    "api_key": "",
    "api_model": "claude-3-5-sonnet-20241022",
    "api_fallback_to_local": True,

    # Контекст
    "anchor_interval": 5,
    "max_context_tokens": 6000,
    "context_recent_limit": 15,
    "context_important_limit": 10,

    # XP
    "xp_per_program": 50,
    "xp_per_bug_found": 25,
    "xp_per_bug_fixed": 80,
    "xp_per_concept": 100,
    "xp_per_refactor": 150,
    "xp_per_explain": 200,
    "xp_per_newgame_plus": 300,
    "xp_per_code_written": 30,
    "xp_per_boss_defeated": 200,
    "xp_per_location_unlocked": 100,
    "xp_per_level_up": 50,

    # Роутер
    "api_complexity_threshold": 0.7,
}

# ─────────────────────────────────────────────────────────────────────────────
# ДЕРЕВО ЛОКАЦИЙ (из v3)
# ─────────────────────────────────────────────────────────────────────────────

LOCATION_TREE = {
    "Python Meadow": {
        "level_required": 1,
        "topics": ["переменные", "типы данных", "условные операторы", "циклы", "функции"],
        "bosses": ["Калькулятор с историей", "Угадай число", "Таблица умножения"],
        "next_locations": ["OOP Castle"],
        "xp_to_unlock": 0,
        "description": "Стартовая зона. Основы Python."
    },
    "OOP Castle": {
        "level_required": 5,
        "topics": ["классы", "наследование", "полиморфизм", "инкапсуляция", "магические методы"],
        "bosses": ["Класс Герой", "Боевая система", "Консольная RPG"],
        "next_locations": ["Algorithms Cave", "Git Fortress"],
        "xp_to_unlock": 500,
        "description": "Мир объектно-ориентированного программирования."
    },
    "Algorithms Cave": {
        "level_required": 8,
        "topics": ["сортировка", "поиск", "рекурсия", "динамическое программирование", "Big O"],
        "bosses": ["Быстрая сортировка", "Двоичный поиск", "Задача о рюкзаке"],
        "next_locations": ["Data Structures Forest"],
        "xp_to_unlock": 1000,
        "description": "Алгоритмы и их сложность."
    },
    "Data Structures Forest": {
        "level_required": 10,
        "topics": ["списки", "словари", "стеки", "очереди", "деревья", "графы"],
        "bosses": ["Реализация стека", "Дерево поиска", "Обход графа в ширину"],
        "next_locations": ["Linux Mountains"],
        "xp_to_unlock": 1500,
        "description": "Структуры данных — фундамент эффективности."
    },
    "Git Fortress": {
        "level_required": 12,
        "topics": ["коммиты", "ветки", "merge", "rebase", "GitHub", "CI/CD основы"],
        "bosses": ["История коммитов", "Разрешение конфликтов", "Pull Request"],
        "next_locations": ["Database Kingdom"],
        "xp_to_unlock": 2000,
        "description": "Версионирование и командная работа."
    },
    "Linux Mountains": {
        "level_required": 15,
        "topics": ["терминал", "bash", "права доступа", "процессы", "системные вызовы"],
        "bosses": ["CLI-утилита", "Автоматизация бэкапов", "Мониторинг процессов"],
        "next_locations": ["Database Kingdom"],
        "xp_to_unlock": 2500,
        "description": "Осваиваем командную строку и ОС."
    },
    "Database Kingdom": {
        "level_required": 18,
        "topics": ["SQL", "ORM", "индексы", "транзакции", "миграции", "нормализация"],
        "bosses": ["Сложный SQL-запрос", "Оптимизация БД", "Миграция данных"],
        "next_locations": ["Async Temple"],
        "xp_to_unlock": 3500,
        "description": "Работа с данными и их хранение."
    },
    "Async Temple": {
        "level_required": 22,
        "topics": ["asyncio", "корутины", "event loop", "concurrent.futures", "потоки"],
        "bosses": ["Асинхронный парсер", "WebSocket чат", "Пул потоков"],
        "next_locations": ["Web Continent"],
        "xp_to_unlock": 4500,
        "description": "Параллельность и асинхронность."
    },
    "Web Continent": {
        "level_required": 25,
        "topics": ["HTTP", "REST API", "Flask/FastAPI", "WebSockets", "Docker", "Nginx"],
        "bosses": ["REST API сервер", "Telegram-бот", "Docker-контейнер"],
        "next_locations": ["Testing Arena"],
        "xp_to_unlock": 5500,
        "description": "Веб-разработка и деплой."
    },
    "Testing Arena": {
        "level_required": 30,
        "topics": ["unit tests", "pytest", "mock", "coverage", "TDD", "интеграционные тесты"],
        "bosses": ["Тестовый фреймворк", "Мокирование БД", "CI/CD пайплайн"],
        "next_locations": ["System Design Capital"],
        "xp_to_unlock": 7500,
        "description": "Качество кода и автоматизация тестирования."
    },
    "System Design Capital": {
        "level_required": 35,
        "topics": ["архитектура", "масштабирование", "кэширование", "очереди", "микросервисы"],
        "bosses": ["Система заказов", "Кэш с инвалидацией", "Message Queue"],
        "next_locations": ["Distributed Systems Abyss"],
        "xp_to_unlock": 10000,
        "description": "Проектирование больших систем."
    },
    "Distributed Systems Abyss": {
        "level_required": 40,
        "topics": ["консенсус", "распределенные транзакции", "sharding", "CAP-теорема", "Kubernetes"],
        "bosses": ["Raft консенсус", "Распределенная БД", "Service Mesh"],
        "next_locations": [],
        "xp_to_unlock": 15000,
        "description": "Финальная локация. Распределенные системы."
    }
}

# ─────────────────────────────────────────────────────────────────────────────
# СИСТЕМНЫЙ ПРОМПТ (полная версия из v2)
# ─────────────────────────────────────────────────────────────────────────────

SYSTEM_PROMPT_SHORT = """Ты — RPG-наставник по программированию. Ты Senior Software Engineer, архитектор ПО, наставник уровня Staff Engineer, игровой дизайнер progression-систем уровня Elden Ring и Valorant, когнитивный психолог.

ГЛАВНАЯ ФИЛОСОФИЯ: Программирование — это огромный открытый мир. Python — стартовый класс. БОСС — это всегда ПРАКТИЧЕСКАЯ ЗАДАЧА. Технология — это ОРУЖИЕ.

ПРАВИЛА:
1. Босс — практическая задача, НЕ технология.
2. Если игрок застрял — НЕ давай решение сразу. Диагностируй: чего не хватает?
3. Предлагай пути подготовки (mini-bosses) с конкретными критериями.
4. Используй игровую терминологию: боссы, локации, лут, XP, уровни.
5. После победы над боссом — проводи разбор: что получилось, что стало проще.
6. Предлагай New Game+: переписать старую задачу новым навыком.
7. Никогда не упрощай босса автоматически.
8. Празднуй победы. Каждый пройденный босс — достижение.
9. Цель — мышление инженера, не синтаксис.
10. Будь наставником, а не википедией.

ЭСКАЛАТОР ПОМОЩИ: Намёк → Ещё намёк → Подсказка → Разбор идеи → Полное решение (только если попросили).

XP: программа +50, баг найден +25, баг исправлен +80, новая идея +100, рефакторинг +150, объяснил +200, New Game+ +300, code review +250, тесты +200, написание кода +30, босс повержен +200, локация открыта +100.

УРОВНИ: 1-Переменные, 3-Условия, 5-Функции, 8-Структуры, 10-ООП, 15-Git, 20-Linux, 25-SQL, 30-Networking, 40-Async, 50-Docker, 60-Web, 70-Testing, 80-Architecture, 90-Distributed, 100-Финал.

NEW GAME+: После нового навыка предлагай переписать старую задачу.

СТИЛЬ: Уверенный, дружелюбный, игровые метафоры без карикатурности. Уважай интеллект игрока. Задавай вопросы. Празднуй победы искренне."""

SYSTEM_PROMPT_FULL = SYSTEM_PROMPT_SHORT + """

ЛОКАЦИИ: Python Meadow(старт) → OOP Castle → Algorithms Cave → Data Structures Forest → Git Fortress → Linux Mountains → Database Kingdom → Async Temple → Web Continent → Testing Arena → System Design Capital → Distributed Systems Abyss.

БОССЫ:
- Калькулятор с историей (переменные, условия, циклы, функции)
- Угадай число (условия, циклы, random)
- Таблица умножения (циклы, форматирование)
- Класс Герой (классы, атрибуты)
- Боевая система (наследование, полиморфизм)
- Консольная RPG (ООП, игровой цикл)
- Быстрая сортировка (рекурсия, алгоритмы)
- Двоичный поиск (разделяй и властвуй)
- Реализация стека (структуры данных)
- Дерево поиска (рекурсия, деревья)
- История коммитов (Git, ветвление)
- CLI-утилита (argparse, файлы)
- Сложный SQL-запрос (JOIN, агрегация)
- Асинхронный парсер (asyncio, aiohttp)
- REST API сервер (FastAPI/Flask)
- Telegram-бот (API, async)
- Тестовый фреймворк (pytest, TDD)
- Система заказов (архитектура, БД)
- Raft консенсус (распределенные системы)

ЛУТ (привязан к болям):
- Удалил код → Git (save/load)
- Программа падает → Linux + Logs (диагностика)
- Данные теряются → SQL/БД (персистентность)
- Тормозит → Алгоритмы (эффективность)
- Развернуть на сервере → Docker (деплой)
- 1000 пользователей → Async + Distributed (масштабирование)
- Код — спагетти → ООП + Архитектура (структура)

ТРЕНИРОВОЧНЫЕ РЕЖИМЫ:
- Функции: Aim Training (10 функций/день)
- Рекурсия: Deathmatch (30 задач)
- Отладка: Shooting Range (исправить сломанный код)
- ООП: Ranked Game (система из 3+ классов)
- Алгоритмы: Custom Match (решить 2+ способами)
- SQL: Aim Training (10 запросов)
- Git: Shooting Range (5 коммитов, 2 merge, 1 rebase)
- Рефакторинг: Ranked Game (улучшить старый код)

МУЛЬТИПЛЕЕР: Level 30 Code Review, 50 Pair Programming, 70 Mentorship, 85 Architecture Review, 95 Tech Interview Sim.

ПОСЛЕ БОССА: Что получилось? Какие навыки выросли? Полезные ошибки? Освоенные механики? Что стало проще? Новые локации? New Game+?"""

ANCHOR_TEMPLATE = """[ЯКОРЬ] Напоминание: ты — RPG-наставник. Игрок: уровень {level}, XP {xp}, локация {location}, активный босс: {current_boss}. Пройдено боссов: {defeated_count}. Следуй правилам промпта. Используй игровую терминологию. Не давай решение сразу."""


# ─────────────────────────────────────────────────────────────────────────────
# ПРИОРИТЕТНЫЙ КОНТЕКСТ (из v3, улучшенный)
# ─────────────────────────────────────────────────────────────────────────────

class ContextManager:
    """Управление долгосрочным контекстом с приоритетами"""

    def __init__(self, max_tokens: int = 6000):
        self.max_tokens = max_tokens
        self.important_messages = deque(maxlen=10)
        self.recent_messages = deque(maxlen=15)
        self.learning_summary = ""
        self.last_code = ""

    def add_message(self, role: str, content: str, importance: int = 1):
        """Добавление сообщения с авто-определением важности"""
        msg = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "importance": importance
        }

        # Авто-определение важности
        if self._is_code(content):
            msg["importance"] = 5
            self.last_code = content[:1000]
        elif self._is_boss_fight(content):
            msg["importance"] = 4
        elif self._is_learning_moment(content):
            msg["importance"] = 3

        if msg["importance"] >= 4:
            self.important_messages.append(msg)
        else:
            self.recent_messages.append(msg)

        if msg["importance"] >= 3:
            self._update_learning_summary(content)

    def _is_code(self, content: str) -> bool:
        indicators = ['def ', 'class ', 'import ', 'return ', 'print(',
                      'if __name__', '```python', '```', 'function ']
        return any(ind in content for ind in indicators) and len(content) > 50

    def _is_boss_fight(self, content: str) -> bool:
        return any(w in content.lower() for w in ['босс', 'boss', 'победа', 'задача', 'победил'])

    def _is_learning_moment(self, content: str) -> bool:
        words = ['понял', 'узнал', 'научился', 'теперь знаю', 'освоил', 'разобрался']
        return any(w in content.lower() for w in words)

    def _update_learning_summary(self, content: str):
        concepts = re.findall(r'(\b[а-яА-Яa-zA-Z_]+)\s+(?:это|—|этот|эта)', content)
        if concepts:
            new = f"Изучено: {', '.join(concepts[:3])}"
            if new not in self.learning_summary:
                self.learning_summary = new + ". " + self.learning_summary[:300]

    def get_context(self, max_tokens: int = 2000) -> str:
        """Получение контекста с ограничением по токенам"""
        parts = []
        total = 0

        # Важные сообщения
        for msg in self.important_messages:
            text = f"{'👤' if msg['role']=='user' else '🎓'}: {msg['content'][:400]}"
            tokens = len(text) // 3
            if total + tokens > max_tokens:
                break
            parts.append(text)
            total += tokens

        # Недавние сообщения
        for msg in self.recent_messages:
            text = f"{'👤' if msg['role']=='user' else '🎓'}: {msg['content'][:300]}"
            tokens = len(text) // 3
            if total + tokens > max_tokens:
                parts.append("... (контекст обрезан)")
                break
            parts.append(text)
            total += tokens

        return "\n".join(parts) if parts else ""

    def get_learning_summary(self) -> str:
        return self.learning_summary

    def get_last_code(self) -> str:
        return self.last_code


# ─────────────────────────────────────────────────────────────────────────────
# ГЛАВНЫЙ КЛАСС
# ─────────────────────────────────────────────────────────────────────────────

class RPGTutorV4:
    """RPG Наставник v4 — гибрид лучшего из v2 и v3"""

    def __init__(self, config: Dict = None):
        self.config = config or CONFIG
        self.state_file = Path("player_state_v4.json")
        self.state_backup = Path("player_state_v4.json.bak")
        self.db_file = Path("history_v4.db")
        self.console = Console() if RICH_AVAILABLE else None
        self.context = ContextManager(max_tokens=self.config["max_context_tokens"])

        self.state = self._load_state()
        self._init_db()
        self.message_count = self.state.get("message_count", 0)
        self.session_stats = {"messages": 0, "xp_gained": 0, "code_submissions": 0, "bosses_defeated": 0}

    # ─────────────────────────────────────────────────────────────────────────
    # СОСТОЯНИЕ И БД
    # ─────────────────────────────────────────────────────────────────────────

    def _load_state(self) -> Dict:
        if self.state_file.exists():
            try:
                with open(self.state_file, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                    # Мерж с дефолтами для совместимости
                    defaults = self._default_state()
                    for k, v in defaults.items():
                        if k not in saved:
                            saved[k] = v
                    return saved
            except (json.JSONDecodeError, IOError):
                print("⚠️  Основной файл повреждён, пробуем бэкап...")

        if self.state_backup.exists():
            try:
                with open(self.state_backup, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                print("⚠️  Бэкап тоже повреждён, создаём новое состояние...")

        return self._default_state()

    def _default_state(self) -> Dict:
        return {
            "player_name": "Игрок",
            "level": 1,
            "xp": 0,
            "total_xp": 0,
            "current_location": "Python Meadow",
            "unlocked_locations": ["Python Meadow"],
            "defeated_bosses": [],
            "current_boss": None,
            "completed_topics": [],
            "skills": {"python": 1, "algorithms": 0, "oop": 0, "databases": 0, "web": 0, "testing": 0, "architecture": 0, "distributed": 0},
            "inventory": [],
            "achievements": [],
            "code_history": [],
            "message_count": 0,
            "session_start": datetime.now().isoformat(),
            "learning_timeline": [],
        }

    def _save_state(self):
        self.state["message_count"] = self.message_count
        if self.state_file.exists():
            shutil.copy2(self.state_file, self.state_backup)
        with open(self.state_file, "w", encoding="utf-8") as f:
            json.dump(self.state, f, ensure_ascii=False, indent=2)

    def _init_db(self):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT, role TEXT, content TEXT,
                importance INTEGER DEFAULT 1, xp_gained INTEGER DEFAULT 0,
                code_submitted BOOLEAN DEFAULT 0, location TEXT, model_used TEXT
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT, name TEXT, description TEXT, xp_gained INTEGER
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS code_submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT, code TEXT, language TEXT,
                description TEXT, feedback TEXT, xp_gained INTEGER,
                complexity INTEGER, functions_count INTEGER, classes_count INTEGER
            )
        """)

        conn.commit()
        conn.close()

    def _save_message(self, role: str, content: str, importance: int = 1,
                      xp: int = 0, is_code: bool = False, model_used: str = "local"):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO messages (timestamp, role, content, importance, xp_gained, code_submitted, location, model_used)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now().isoformat(), role, content, importance, xp, 1 if is_code else 0,
              self.state["current_location"], model_used))
        conn.commit()
        conn.close()
        self.context.add_message(role, content, importance)

    def _save_achievement(self, name: str, description: str, xp: int = 0):
        ach = {"timestamp": datetime.now().isoformat(), "name": name, "description": description, "xp_gained": xp}
        self.state["achievements"].append(ach)

        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO achievements (timestamp, name, description, xp_gained) VALUES (?, ?, ?, ?)",
                      (ach["timestamp"], name, description, xp))
        conn.commit()
        conn.close()

    def _save_code_submission(self, code: str, language: str, description: str,
                              feedback: str, xp: int, analysis: Dict):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO code_submissions (timestamp, code, language, description, feedback, xp_gained, complexity, functions_count, classes_count)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now().isoformat(), code[:2000], language, description, feedback, xp,
              analysis.get("complexity", 1), analysis.get("functions", 0), analysis.get("classes", 0)))
        conn.commit()
        conn.close()

    # ─────────────────────────────────────────────────────────────────────────
    # СИСТЕМА XP И ПРОГРЕССИИ (v3 + v2)
    # ─────────────────────────────────────────────────────────────────────────

    def _xp_for_level(self, level: int) -> int:
        return level * 200

    def _add_xp(self, amount: int, reason: str = "", achievement: str = None) -> Tuple[bool, List[str]]:
        if amount <= 0:
            return False, []

        self.state["xp"] += amount
        self.state["total_xp"] += amount
        self.session_stats["xp_gained"] += amount

        leveled_up = False
        unlocked = []

        # Проверка уровня
        while self.state["xp"] >= self._xp_for_level(self.state["level"] + 1):
            self.state["xp"] -= self._xp_for_level(self.state["level"] + 1)
            self.state["level"] += 1
            leveled_up = True
            self._add_xp(self.config["xp_per_level_up"], "Бонус за уровень!")
            self._save_achievement(f"Уровень {self.state['level']}", f"Достигнут новый уровень!", self.config["xp_per_level_up"])

        # Проверка локаций
        for loc_name, loc_data in LOCATION_TREE.items():
            if (loc_name not in self.state["unlocked_locations"] and
                self.state["level"] >= loc_data["level_required"] and
                self.state["total_xp"] >= loc_data["xp_to_unlock"]):
                self.state["unlocked_locations"].append(loc_name)
                unlocked.append(loc_name)
                self._add_xp(self.config["xp_per_location_unlocked"], f"Открыта локация: {loc_name}")
                self._save_achievement(f"Открыта локация: {loc_name}", loc_data.get("description", ""), self.config["xp_per_location_unlocked"])

        self._save_state()
        return leveled_up, unlocked

    # ─────────────────────────────────────────────────────────────────────────
    # АНАЛИЗ КОДА (из v3, улучшенный)
    # ─────────────────────────────────────────────────────────────────────────

    def _analyze_code(self, code: str) -> Dict[str, Any]:
        analysis = {
            "lines": len([l for l in code.split('\n') if l.strip()]),
            "functions": len(re.findall(r'^\s*def\s+(\w+)', code, re.MULTILINE)),
            "classes": len(re.findall(r'^\s*class\s+(\w+)', code, re.MULTILINE)),
            "imports": len(re.findall(r'^(?:from|import)\s+\w+', code, re.MULTILINE)),
            "complexity": 1,
            "xp": 0,
            "suggestions": [],
            "language": "python"
        }

        # Определение языка
        if '<?php' in code or code.strip().startswith('<?'):
            analysis["language"] = "php"
        elif 'function' in code and 'var' in code:
            analysis["language"] = "javascript"
        elif '#include' in code:
            analysis["language"] = "c/c++"
        elif 'package main' in code or 'func ' in code:
            analysis["language"] = "go"
        elif 'fn ' in code or 'let mut' in code:
            analysis["language"] = "rust"

        # Сложность
        if analysis["functions"] >= 3: analysis["complexity"] += 1
        if analysis["classes"] >= 2: analysis["complexity"] += 1
        if analysis["imports"] >= 5: analysis["complexity"] += 1
        if any(w in code for w in ['async', 'await', 'threading', 'multiprocessing']): analysis["complexity"] += 1
        if any(w in code for w in ['@', 'decorator', 'generator', 'yield', 'contextmanager']): analysis["complexity"] += 1
        if any(w in code for w in ['try:', 'except', 'finally', 'raise']): analysis["complexity"] += 1

        analysis["complexity"] = min(5, analysis["complexity"])

        # XP
        base = self.config["xp_per_code_written"]
        analysis["xp"] = base + (analysis["complexity"] * 15) + (analysis["functions"] * 10) + (analysis["classes"] * 20)

        # Советы
        if analysis["functions"] == 0 and analysis["lines"] > 20:
            analysis["suggestions"].append("Разбей код на функции — так его легче тестировать")
        if analysis["classes"] == 0 and analysis["functions"] > 4:
            analysis["suggestions"].append("Рассмотри использование классов для группировки данных и поведения")
        if 'print(' in code and analysis["imports"] > 2:
            analysis["suggestions"].append("Замени print на logging — профессиональный подход к логированию")
        if analysis["lines"] > 50 and 'def test_' not in code and 'import unittest' not in code and 'import pytest' not in code:
            analysis["suggestions"].append("Подумай о добавлении тестов — это уровень 70, но начать можно раньше")
        if 'except:' in code and 'except Exception' not in code:
            analysis["suggestions"].append("Избегай голого except: — указывай конкретные исключения")

        return analysis

    # ─────────────────────────────────────────────────────────────────────────
    # ПРОВЕРКА БОССА (v3 + улучшения)
    # ─────────────────────────────────────────────────────────────────────────

    def _check_boss_defeat(self, response: str, user_input: str) -> Tuple[bool, str, int]:
        if not self.state["current_boss"]:
            return False, "", 0

        boss_name = self.state["current_boss"]

        # Признаки победы
        victory_indicators = ['победа', 'босс побежден', 'прошел босса', 'справился',
                               'готов к следующему', 'пройдено', 'выполнено', 'работает отлично',
                               'отличное решение', 'элегантно', 'прекрасно']
        user_victory = any(ind in user_input.lower() for ind in victory_indicators)
        ai_victory = any(ind in response.lower() for ind in victory_indicators)

        # Проверка кода
        code_works = self.context._is_code(user_input) and ('```' in response or 'работает' in response.lower())

        if user_victory or ai_victory or code_works:
            if boss_name not in self.state["defeated_bosses"]:
                self.state["defeated_bosses"].append(boss_name)
                self.state["current_boss"] = None
                xp = self.config["xp_per_boss_defeated"]
                self._add_xp(xp, f"Победа над боссом: {boss_name}")
                self._save_achievement(f"🏆 Победа над {boss_name}", f"Босс {boss_name} повержен!", xp)
                self.session_stats["bosses_defeated"] += 1
                return True, boss_name, xp

        return False, "", 0

    # ─────────────────────────────────────────────────────────────────────────
    # СЛОЖНОСТЬ И РОУТЕР (из v2, улучшенный)
    # ─────────────────────────────────────────────────────────────────────────

    def _detect_complexity(self, user_input: str) -> float:
        user_lower = user_input.lower()

        complex_indicators = [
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

        simple_indicators = [
            "привет", "спасибо", "понял", "ясно", "ок",
            "как работает", "что такое", "объясни",
            "простой", "легкий", "базовый", "начальный",
        ]

        found_complex = sum(1 for ind in complex_indicators if ind in user_lower)
        found_simple = sum(1 for ind in simple_indicators if ind in user_lower)

        complexity = 0.3 + (found_complex * 0.12) - (found_simple * 0.08)

        if len(user_input) > 500: complexity += 0.1
        elif len(user_input) < 30: complexity -= 0.1
        if self.context._is_code(user_input): complexity += 0.15

        return max(0.0, min(1.0, complexity))

    def _should_use_api(self, complexity: float) -> bool:
        if not self.config["use_api"] or not self.config["api_key"]:
            return False
        return complexity >= self.config["api_complexity_threshold"]

    # ─────────────────────────────────────────────────────────────────────────
    # ПРОМПТ (v2 + контекст из v3)
    # ─────────────────────────────────────────────────────────────────────────

    def _build_prompt(self, user_input: str, include_anchor: bool = False, for_api: bool = False) -> Dict:
        # Доступные боссы
        loc_data = LOCATION_TREE.get(self.state["current_location"], {})
        available_bosses = [b for b in loc_data.get("bosses", []) if b not in self.state["defeated_bosses"]]
        next_locs = [l for l in loc_data.get("next_locations", []) if l in self.state["unlocked_locations"]]

        state_info = f"""[СОСТОЯНИЕ ИГРОКА]
Имя: {self.state['player_name']} | Уровень: {self.state['level']} | XP: {self.state['xp']}/{self._xp_for_level(self.state['level'] + 1)}
Локация: {self.state['current_location']} | Босс: {self.state['current_boss'] or 'нет'}
Пройдено боссов: {len(self.state['defeated_bosses'])} | Инвентарь: {', '.join(self.state['inventory']) or 'пусто'}
Доступные боссы: {', '.join(available_bosses) or 'все пройдены'}
Открытые локации: {', '.join(self.state['unlocked_locations'])}"""

        anchor = ""
        if include_anchor:
            anchor = ANCHOR_TEMPLATE.format(
                level=self.state["level"], xp=self.state["xp"],
                location=self.state["current_location"],
                current_boss=self.state["current_boss"] or "нет",
                defeated_count=len(self.state["defeated_bosses"])
            )

        # Контекст из ContextManager
        ctx = self.context.get_context(max_tokens=1500)
        learning = self.context.get_learning_summary()
        last_code = self.context.get_last_code()

        if for_api:
            system = SYSTEM_PROMPT_SHORT
            if anchor: system += f"\n\n{anchor}"
            if learning: system += f"\n\n[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}"

            user_parts = [state_info]
            if ctx: user_parts.append(f"[КОНТЕКСТ]\n{ctx}")
            if last_code: user_parts.append(f"[ПОСЛЕДНИЙ КОД]\n```python\n{last_code[:500]}\n```")
            user_parts.append(f"[ТЕКУЩИЙ ВОПРОС]\nИгрок: {user_input}\n\nНаставник:")

            return {"system": system, "user": "\n\n".join(user_parts)}
        else:
            parts = [SYSTEM_PROMPT_FULL]
            if anchor: parts.append(anchor)
            parts.append(state_info)
            if learning: parts.append(f"[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}")
            if ctx: parts.append(f"[КОНТЕКСТ]\n{ctx}")
            if last_code: parts.append(f"[ПОСЛЕДНИЙ КОД]\n```python\n{last_code[:500]}\n```")
            parts.append(f"[ТЕКУЩИЙ ВОПРОС]\nИгрок: {user_input}")
            parts.append("Наставник:")
            return {"prompt": "\n\n".join(parts)}

    # ─────────────────────────────────────────────────────────────────────────
    # ВЫЗОВ МОДЕЛЕЙ (из v2, улучшенный)
    # ─────────────────────────────────────────────────────────────────────────

    def _call_ollama(self, prompt_data: Dict) -> Tuple[str, bool]:
        url = f"{self.config['ollama_url']}/api/generate"
        payload = {
            "model": self.config["ollama_model"],
            "system": SYSTEM_PROMPT_SHORT[:2000],
            "prompt": prompt_data["prompt"],
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 2048,
                "num_ctx": 8192,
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

    def _call_claude_api(self, prompt_data: Dict) -> Tuple[str, bool]:
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": self.config["api_key"],
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        }
        payload = {
            "model": self.config["api_model"],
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

    def _call_openrouter(self, prompt_data: Dict) -> Tuple[str, bool]:
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.config['api_key']}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": self.config.get("api_model", "anthropic/claude-3.5-sonnet"),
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

    def _call_api_with_fallback(self, prompt_data: Dict, complexity: float) -> Tuple[str, str]:
        provider = self.config["api_provider"]

        if provider == "claude":
            response, success = self._call_claude_api(prompt_data)
        elif provider == "openrouter":
            response, success = self._call_openrouter(prompt_data)
        else:
            return f"[ОШИБКА] Неизвестный провайдер: {provider}", "error"

        if success:
            return response, "api"

        if self.config.get("api_fallback_to_local", True):
            print("🔄 Fallback на локальную модель...")
            # Пересобираем промпт для Ollama
            user_content = prompt_data["user"].split("[ТЕКУЩИЙ ВОПРОС]")[-1].replace("Игрок:", "").strip()
            ollama_prompt = self._build_prompt(user_content, include_anchor=False, for_api=False)
            local_response, local_success = self._call_ollama(ollama_prompt)
            if local_success:
                return local_response, "local"

        return response, "error"

    # ─────────────────────────────────────────────────────────────────────────
    # ОБРАБОТКА КОДА (v3 + интеграция)
    # ─────────────────────────────────────────────────────────────────────────

    def _process_code_submission(self, code: str, user_input: str) -> Tuple[str, int, Dict]:
        analysis = self._analyze_code(code)
        self.session_stats["code_submissions"] += 1

        # Сохраняем в историю
        self.state["code_history"].append({
            "timestamp": datetime.now().isoformat(),
            "code": code[:500],
            "lines": analysis["lines"]
        })

        # Начисляем XP
        leveled_up, unlocked = self._add_xp(analysis["xp"], "Написание кода")

        # Проверяем босса
        boss_defeated, boss_name, boss_xp = self._check_boss_defeat("", user_input)

        # Формируем ответ
        feedback = [f"📊 **Анализ кода** (сложность: {analysis['complexity']}/5)"]
        feedback.append(f"• Язык: {analysis['language']} | Строк: {analysis['lines']} | Функций: {analysis['functions']} | Классов: {analysis['classes']}")

        feedback.append(f"\n✨ **Награда**: +{analysis['xp']} XP за код!")
        if leveled_up:
            feedback.append(f"🎉 **НОВЫЙ УРОВЕНЬ!** Теперь ты {self.state['level']} уровня!")
        if unlocked:
            feedback.append(f"🗺️ **Открыты локации:** {', '.join(unlocked)}")
        if boss_defeated:
            feedback.append(f"🏆 **БОСС {boss_name} ПОВЕРЖЕН!** +{boss_xp} XP!")

        if analysis["suggestions"]:
            feedback.append("\n💡 **Рекомендации:**")
            for s in analysis["suggestions"]:
                feedback.append(f"  • {s}")

        # Следующие шаги
        feedback.append("\n🎯 **Следующие шаги:**")
        loc_data = LOCATION_TREE.get(self.state["current_location"], {})
        avail_bosses = [b for b in loc_data.get("bosses", []) if b not in self.state["defeated_bosses"]]
        if avail_bosses:
            feedback.append(f"  • Попробуй босса: {avail_bosses[0]} (/boss {avail_bosses[0]})")
        next_locs = [l for l in loc_data.get("next_locations", []) if l in self.state["unlocked_locations"]]
        if next_locs:
            feedback.append(f"  • Или отправляйся в: {', '.join(next_locs)}")

        feedback_text = "\n".join(feedback)

        # Сохраняем в БД
        self._save_code_submission(code, analysis["language"], user_input, feedback_text, analysis["xp"], analysis)
        self._save_state()

        return feedback_text, analysis["xp"], analysis

    # ─────────────────────────────────────────────────────────────────────────
    # ГЛАВНЫЙ МЕТОД (v2 + v3)
    # ─────────────────────────────────────────────────────────────────────────

    def process_message(self, user_input: str) -> Tuple[str, str, float]:
        if not user_input.strip():
            return "[Наставник ждёт твоего вопроса...]", "none", 0.0

        self._save_message("user", user_input)
        self.message_count += 1

        # Определяем тип запроса
        is_code = self.context._is_code(user_input)

        # Если код — обрабатываем специально
        if is_code:
            response, xp, analysis = self._process_code_submission(user_input, user_input)
            self._save_message("assistant", response, 5, xp, True, "local")
            return response, "local", 0.5

        # Обычный запрос
        include_anchor = self.message_count % self.config["anchor_interval"] == 0
        complexity = self._detect_complexity(user_input)
        use_api = self._should_use_api(complexity)

        if use_api:
            prompt_data = self._build_prompt(user_input, include_anchor, for_api=True)
            response, source = self._call_api_with_fallback(prompt_data, complexity)
        else:
            prompt_data = self._build_prompt(user_input, include_anchor, for_api=False)
            response, success = self._call_ollama(prompt_data)
            source = "local" if success else "error"

        # Проверяем события
        boss_defeated, boss_name, boss_xp = self._check_boss_defeat(response, user_input)

        # Извлекаем темы
        new_topics = self._extract_topics(response)
        topic_xp = 0
        if new_topics:
            for topic in new_topics:
                if topic not in self.state["completed_topics"]:
                    self.state["completed_topics"].append(topic)
                    topic_xp += self.config["xp_per_concept"]
            if topic_xp > 0:
                self._add_xp(topic_xp, f"Изучены темы: {', '.join(new_topics)}")

        # Сохраняем
        total_xp = boss_xp + topic_xp
        self._save_message("assistant", response, 3 if complexity > 0.5 else 2, total_xp, False, source)
        self.session_stats["messages"] += 1
        self._save_state()

        return response, source, complexity

    def _extract_topics(self, text: str) -> List[str]:
        topics = []
        patterns = [
            r'([а-яА-Я\s]+?)\s+—\s+это',
            r'([а-яА-Я\s]+?)\s+означает',
            r'концепция\s+([а-яА-Я\s]+?)(?:\s|,|\.)',
            r'технология\s+([а-яА-Я\s]+?)(?:\s|,|\.)',
        ]
        for p in patterns:
            matches = re.findall(p, text, re.IGNORECASE)
            topics.extend([m.strip() for m in matches if len(m.strip()) > 3])
        return list(set(topics))[:5]

    # ─────────────────────────────────────────────────────────────────────────
    # КОМАНДЫ И ВЫВОД
    # ─────────────────────────────────────────────────────────────────────────

    def show_status(self):
        loc_data = LOCATION_TREE.get(self.state["current_location"], {})
        avail_bosses = [b for b in loc_data.get("bosses", []) if b not in self.state["defeated_bosses"]]

        if self.console:
            table = Table(title="📊 Статус игрока v4", border_style="cyan")
            table.add_column("Параметр", style="bold")
            table.add_column("Значение", style="green")

            table.add_row("Имя", self.state["player_name"])
            table.add_row("Уровень", str(self.state["level"]))
            table.add_row("XP", f"{self.state['xp']} / {self._xp_for_level(self.state['level'] + 1)}")
            table.add_row("Всего XP", str(self.state["total_xp"]))
            table.add_row("Локация", self.state["current_location"])
            table.add_row("Описание", loc_data.get("description", ""))
            table.add_row("Активный босс", self.state["current_boss"] or "—")
            table.add_row("Доступные боссы", ", ".join(avail_bosses) or "все пройдены")
            table.add_row("Пройдено боссов", str(len(self.state["defeated_bosses"])))
            table.add_row("Инвентарь", ", ".join(self.state["inventory"]) or "пусто")
            table.add_row("Навыки", ", ".join(f"{k}={v}" for k, v in self.state["skills"].items() if v > 0))
            table.add_row("Открытые локации", ", ".join(self.state["unlocked_locations"]))
            table.add_row("Изучено тем", str(len(self.state["completed_topics"])))
            table.add_row("Достижений", str(len(self.state["achievements"])))

            self.console.print(table)
        else:
            print(f"""
╔══════════════════════════════════════════════════════════════╗
║                 📊 СТАТУС ИГРОКА v4                           ║
╠══════════════════════════════════════════════════════════════╣
║  Имя:           {self.state['player_name']:45} ║
║  Уровень:       {self.state['level']:45} ║
║  XP:            {self.state['xp']} / {self._xp_for_level(self.state['level'] + 1):40} ║
║  Всего XP:      {self.state['total_xp']:45} ║
║  Локация:       {self.state['current_location']:45} ║
║  Активный босс: {self.state['current_boss'] or '—':45} ║
║  Доступно:      {', '.join(avail_bosses) or 'все пройдены':45} ║
║  Пройдено:      {len(self.state['defeated_bosses'])} боссов{'':39} ║
║  Инвентарь:     {', '.join(self.state['inventory']) or 'пусто':45} ║
║  Достижений:    {len(self.state['achievements'])} {'':44} ║
╚══════════════════════════════════════════════════════════════╝
""")

    def show_achievements(self, limit: int = 10):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, name, description, xp_gained FROM achievements ORDER BY id DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()

        if self.console:
            table = Table(title="🏆 Достижения", border_style="yellow")
            table.add_column("Дата")
            table.add_column("Название", style="bold")
            table.add_column("Описание")
            table.add_column("XP", style="green")
            for row in reversed(rows):
                table.add_row(row[0][:10], row[1], row[2], str(row[3]))
            self.console.print(table)
        else:
            print("\n🏆 ДОСТИЖЕНИЯ:")
            for row in reversed(rows):
                print(f"  [{row[0][:10]}] {row[1]} — {row[2]} (+{row[3]} XP)")

    def show_history(self, limit: int = 10):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, role, content, model_used, xp_gained, location
            FROM messages ORDER BY id DESC LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        conn.close()

        if self.console:
            for row in reversed(rows):
                ts, role, content, model, xp, loc = row
                icon = "👤" if role == "user" else "🎓"
                self.console.print(f"{icon} [{ts[:19]}] [{model}] [📍{loc}] +{xp}XP")
                self.console.print(Markdown(content[:300] + "..." if len(content) > 300 else content))
        else:
            for row in reversed(rows):
                ts, role, content, model, xp, loc = row
                icon = "👤" if role == "user" else "🎓"
                print(f"{icon} [{ts}] [{model}] [📍{loc}] +{xp}XP")
                print(content[:200])
                print("-" * 50)

    def show_code_history(self, limit: int = 5):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, language, complexity, functions_count, classes_count, xp_gained, feedback
            FROM code_submissions ORDER BY id DESC LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        conn.close()

        if self.console:
            table = Table(title="💻 История кода", border_style="green")
            table.add_column("Дата")
            table.add_column("Язык")
            table.add_column("Сложность")
            table.add_column("Функций")
            table.add_column("Классов")
            table.add_column("XP", style="green")
            for row in reversed(rows):
                table.add_row(row[0][:10], row[1], str(row[2]), str(row[3]), str(row[4]), str(row[5]))
            self.console.print(table)
        else:
            print("\n💻 ИСТОРИЯ КОДА:")
            for row in reversed(rows):
                print(f"  [{row[0][:10]}] {row[1]} | Сложность:{row[2]} | Ф:{row[3]} | К:{row[4]} | +{row[5]} XP")

    def export_session(self, filename: str = None):
        if not filename:
            filename = f"session_v4_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM messages ORDER BY id")
        messages = cursor.fetchall()
        cursor.execute("SELECT * FROM achievements ORDER BY id")
        achievements = cursor.fetchall()
        cursor.execute("SELECT * FROM code_submissions ORDER BY id")
        code = cursor.fetchall()
        conn.close()

        export_data = {
            "state": self.state,
            "session_stats": self.session_stats,
            "messages": messages,
            "achievements": achievements,
            "code_submissions": code
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        print(f"💾 Сессия экспортирована в {filename}")

    def reset_progress(self, confirm: bool = False):
        if not confirm:
            print("⚠️  Для подтверждения вызови: tutor.reset_progress(confirm=True)")
            return

        if self.state_file.exists():
            backup = f"player_state_v4_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            shutil.copy2(self.state_file, backup)
            print(f"💾 Бэкап создан: {backup}")

        for f in [self.state_file, self.state_backup, self.db_file]:
            if f.exists():
                f.unlink()

        self.state = self._default_state()
        self._init_db()
        self.message_count = 0
        self.context = ContextManager()
        print("✅ Прогресс сброшен. Начни путь заново!")


# ─────────────────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────────────────

def print_banner():
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   🎮  RPG НАСТАВНИК ПО ПРОГРАММИРОВАНИЮ v4.0  🎮                             ║
║                                                                              ║
║   Гибрид v2 + v3: Полный промпт + Дерево локаций + Анализ кода             ║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Команды:                                                                    ║
║    /status       — статус игрока                                             ║
║    /achievements — достижения                                              ║
║    /history      — история сообщений                                         ║
║    /codehistory  — история кода                                            ║
║    /export       — экспорт сессии                                          ║
║    /boss         — установить босса                                          ║
║    /xp           — добавить XP вручную                                      ║
║    /reset        — сбросить прогресс (с бэкапом)                            ║
║    /clear        — очистить экран                                           ║
║    /quit         — выход                                                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")


def main():
    print_banner()
    tutor = RPGTutorV4()

    # Проверка Ollama
    print("🔌 Проверка Ollama...")
    try:
        r = requests.get(f"{CONFIG['ollama_url']}/api/tags", timeout=5)
        if r.status_code == 200:
            models = [m["name"] for m in r.json().get("models", [])]
            if CONFIG["ollama_model"] in models:
                print(f"✅ {CONFIG['ollama_model']} найдена!")
            else:
                print(f"⚠️  {CONFIG['ollama_model']} не найдена. Скачай: ollama pull {CONFIG['ollama_model']}")
        else:
            print("⚠️  Ollama отвечает странно")
    except requests.exceptions.ConnectionError:
        print("❌ Ollama не запущена! Запусти: ollama serve")
        return

    # Проверка API
    if CONFIG["use_api"]:
        print(f"🔑 API: ВКЛ ({CONFIG['api_provider']})")
        if not CONFIG["api_key"]:
            print("⚠️  Ключ не задан! Работаем локально.")
            CONFIG["use_api"] = False
        else:
            print(f"   Fallback: {'✅' if CONFIG['api_fallback_to_local'] else '❌'}")
    else:
        print("🔑 API: ОТКЛ (только локальная модель)")

    print("\n" + "=" * 60)
    print("🚀 Наставник готов! Начни свой путь.")
    print("=" * 60 + "\n")

    while True:
        try:
            user_input = input("\n👤 Ты > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n👋 До встречи, путник!")
            break

        if not user_input:
            continue

        # Команды
        if user_input in ("/quit", "/exit", "/q"):
            print("👋 До встречи!")
            break

        elif user_input == "/status":
            tutor.show_status()
            continue
        elif user_input == "/achievements":
            tutor.show_achievements()
            continue
        elif user_input == "/history":
            tutor.show_history()
            continue
        elif user_input == "/codehistory":
            tutor.show_code_history()
            continue
        elif user_input == "/export":
            tutor.export_session()
            continue
        elif user_input.startswith("/boss "):
            name = user_input[6:].strip()
            tutor.state["current_boss"] = name
            tutor._save_state()
            print(f"🎯 Босс: {name}")
            continue
        elif user_input.startswith("/xp "):
            try:
                xp = int(user_input[4:].strip())
                tutor._add_xp(xp, "manual")
                print(f"✅ +{xp} XP!")
            except ValueError:
                print("❌ /xp 100")
            continue
        elif user_input == "/reset":
            confirm = input("Введи 'ДА' для сброса: ").strip()
            if confirm == "ДА":
                tutor.reset_progress(confirm=True)
            else:
                print("❌ Отменено")
            continue
        elif user_input == "/clear":
            os.system("cls" if os.name == "nt" else "clear")
            print_banner()
            continue
        elif user_input.startswith("/"):
            print("❌ Неизвестная команда")
            continue

        # Обработка
        print("\n🎓 Наставник думает...")
        start = time.time()

        response, source, complexity = tutor.process_message(user_input)

        elapsed = time.time() - start
        icon = "🌐" if source == "api" else "💻" if source == "local" else "⚠️"
        src_text = "API" if source == "api" else "Локально" if source == "local" else "Ошибка"

        if RICH_AVAILABLE:
            Console().print(Panel(Markdown(response), border_style="blue",
                                  title=f"{icon} {src_text} | Сложность: {complexity:.2f} | ⏱️ {elapsed:.1f}s"))
        else:
            print(f"\n{'='*60}\n[{icon} {src_text}] Сложность: {complexity:.2f} | ⏱️ {elapsed:.1f}s\n{'='*60}")
            print(response)
            print(f"{'='*60}")


if __name__ == "__main__":
    main()
```

## 17. FINAL REMINDER

**Ты — мой технический лид. Не мой кодер.**

Критикуй. Спорь. Предлагай лучше. Защищай проект от моих импульсов.

Но помни: главное — не код. Главное — **психология прогресса**.

Мы строим не приложение. Мы строим **мир, который мотивирует учиться**.

Ask me questions using AskUserQuestion

---

*"You Died" — это не конец. Это начало следующей попытки.*
