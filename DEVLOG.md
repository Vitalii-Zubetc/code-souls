# DEVLOG.md — Code Souls

## 2026-07-24 — Разбор v4 и проектирование v2

**Что сделано:** полный разбор существующего `main.py` (RPG Tutor v4, гибрид v2+v3).

**Сильные стороны, которые сохраняются без изменений:**
- Двойной state-слой (JSON-снапшот + SQLite-история).
- ContextManager с приоритизацией сообщений.
- Anchor-механизм напоминания системного промпта.
- Роутер сложности + fallback API→Ollama.
- LOCATION_TREE как структура (порядок локаций соответствует реальной карте
  обучения backend-разработчика).

**Найдена и зафиксирована главная архитектурная проблема:** `_check_boss_defeat`
и `_extract_topics` определяют игровые события (победа над боссом, изученная тема)
по ключевым словам **в тексте, сгенерированном самой LLM** — прямое нарушение
принципа "LLM не управляет игрой" из CLAUDE.md.

**Решение (согласовано с автором):** переход на AST-анализ структуры кода
(`ast`-парсинг: обязательные конструкции, forbidden constructs, число
функций/классов) как способ детерминированной Python-проверки победы над боссом.
Реальный запуск кода (pytest/sandboxing) сознательно отложен до появления Docker
в проекте — не добавляем технологию заранее.

**Согласован путь внедрения:** не переписывать `main.py` целиком, а расслоить его
на модули `engine/` (state, history, xp, boss, location) и `narrator/`
(prompt, llm, context) + `cli.py`, перенося рабочую логику как есть и заменяя
только слой проверки боссов/тем.

**Созданы документы:** VISION.md, ARCHITECTURE.md, WORLD.md, ROADMAP.md,
GAME_DESIGN.md, DEVLOG.md (этот файл).

**Следующий шаг (Phase 0.5, см. ROADMAP.md):** реализация `BossValidator` и
расслоение `main.py` на модули. Ждёт подтверждения автора перед началом кода.

## 2026-07-24 — Phase 0.5 реализована: Engine/Narrator, BossValidator, тесты

Автор подтвердил план. Реализовано:

**Новая структура:**
```
code_souls/
  config.py          — CONFIG (api_key теперь из окружения, не в коде)
  engine/
    state.py          — StateStore (JSON + бэкап, как в v4)
    history.py         — HistoryStore (SQLite: messages/achievements/code_submissions
                          + новое поле boss/boss_defeated для истории побед)
    location.py         — LocationManager, данные из game_data/world.json + bosses.json
    xp.py                — add_xp: чистая функция над state, без побочных эффектов
    boss.py               — BossValidator (AST) + analyze_structure
  narrator/
    context.py            — ContextManager (перенесено без изменений, is_code стал публичным)
    prompts.py              — build_prompt (SYSTEM_PROMPT_FULL убран — статичный список
                               локаций/боссов дублировал game_data/*.json и рисковал разойтись
                               с данными; state_info и так собирается динамически)
    router.py                — detect_complexity/should_use_api (эвристика без изменений)
    llm.py                     — call_ollama/call_claude_api/call_openrouter/fallback
  game.py                     — RPGGame, оркестрирует Engine+Narrator
  cli.py                       — CLI-цикл и команды (без изменений в UX)
main.py                        — тонкий шим: from code_souls.cli import main
```

**Главное изменение поведения:** `_check_boss_defeat` (keyword-matching по тексту
LLM) и `_extract_topics` (XP за темы по regex из текста LLM) удалены полностью.
Победа над боссом теперь проверяется `BossValidator.check()` по коду игрока через
`ast` — критерии заданы в `game_data/bosses.json` (8 боссов с полными критериями:
Python Meadow ×3, OOP Castle ×3, Algorithms Cave ×2; остальные локации — черновые
данные без критериев, будут дополняться по мере приближения игрока, как решено в
WORLD.md).

**Данные:** `game_data/world.json` и `game_data/bosses.json` заполнены (перенос
`LOCATION_TREE` из v4 + forbidden_constructs/required_paradigm для Algorithms Cave
+ критерии боссов по формату из GAME_DESIGN.md).

**Тесты:** `tests/test_boss.py` (9 тестов, включая регрессионный
`test_praising_text_does_not_pass_boss` — фиксирует, что фразы вроде "победа,
прекрасно, элегантно" сами по себе больше не засчитывают босса) и
`tests/test_xp.py` (4 теста на level up/unlock). Все 13 тестов проходят
(`python3 -m pytest tests/`). Дополнительно прогнан ручной smoke-тест полной
цепочки Engine+Narrator (state → boss check → xp → save/load → SQLite →
build_prompt → router) — весь путь работает без обращения к Ollama/API.

**Не сделано намеренно (см. ARCHITECTURE.md):** sandboxed-исполнение кода,
Skill Tree как проверяемая механика, Death counter как отдельный UI-момент
(сейчас — просто строка в фидбеке при streak%5==0), веб-интерфейс. Всё это —
следующие пункты ROADMAP.md, не Phase 0.5.

**Следующий шаг:** доиграть вручную через `python3 main.py` с запущенным Ollama,
проверить, что фидбек по боссам ощущается правильно с точки зрения психологии
прогресса (не только технически корректно).
