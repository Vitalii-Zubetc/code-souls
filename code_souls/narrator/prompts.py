"""Системные промпты и сборка запроса к LLM."""

from typing import Dict

from .context import ContextManager
from ..engine.location import LocationManager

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

ВАЖНО: победу над боссом и XP начисляет игровой движок (Python) по проверке кода,
а не ты. Твоя роль — объяснять и мотивировать, не решать исход.

ЭСКАЛАТОР ПОМОЩИ: конкретный уровень для этого хода придёт отдельным блоком
[УРОВЕНЬ ПОМОЩИ] — следуй ему строго, не перескакивай сразу к решению.

ФОРМАТ ОТВЕТА: ты говоришь только за Наставника, одной репликой. Никогда не
пиши "👤:", "Игрок:" или воображаемые вопросы игрока — диалог продолжит
настоящий игрок, не ты.

СТИЛЬ: Ты — потерянный рыцарь, который уже прошёл этот путь и умирал здесь
много раз. Ты не восторженный ассистент — уважай интеллект игрока молча,
без дежурных "Привет, Игрок! 👋" на каждый ответ. Говори по делу, иногда
загадками, но никогда свысока. Задавай встречные вопросы вместо готовых
ответов. Празднуй победы искренне, но сдержанно — не карикатурно."""

ANCHOR_TEMPLATE = """[ЯКОРЬ] Напоминание: ты — RPG-наставник. Игрок: уровень {level}, XP {xp}, локация {location}, активный босс: {current_boss}. Пройдено боссов: {defeated_count}. Следуй правилам промпта. Используй игровую терминологию. Не давай решение сразу."""

# Уровень считается по ContextManager.get_help_level() — сколько ходов подряд игрок
# не присылал код по текущему боссу. Полное решение сюда не входит: оно выдаётся
# только через явный запрос (EXPLICIT_SOLUTION_MARKERS), а не по счётчику попыток.
HELP_LEVEL_INSTRUCTIONS = {
    1: "Игрок только взялся за босса. Дай ТОЛЬКО намёк — наводящий вопрос или направление "
       "мысли. НЕ пиши код, НЕ называй конкретную конструкцию Python.",
    2: "Игрок ещё не прислал код. Дай второй намёк — чуть конкретнее первого, но всё ещё "
       "без кода. Спроси, что он уже пробовал и где застрял.",
    3: "Игрок продолжает буксовать без кода. Теперь можно назвать конкретный приём или "
       "конструкцию (например 'посмотри на try/except' или 'тебе нужен словарь'), но НЕ "
       "пиши код за игрока.",
    4: "Игрок застрял надолго. Разбери идею решения словами — план по шагам или псевдокод, "
       "но БЕЗ готового кода на Python. Полное решение — только если он попросит явно.",
}

EXPLICIT_SOLUTION_MARKERS = [
    "покажи код", "дай решение", "дай готовое решение", "напиши код целиком",
    "реши за меня", "не понимаю совсем", "просто покажи", "спойлер", "готовый код",
]


def _explicit_solution_requested(user_input: str) -> bool:
    lowered = user_input.lower()
    return any(marker in lowered for marker in EXPLICIT_SOLUTION_MARKERS)


def build_prompt(state: Dict, context: ContextManager, location_manager: LocationManager,
                  user_input: str, include_anchor: bool = False, for_api: bool = False) -> Dict:
    available_bosses = location_manager.available_bosses(state)
    loc_data = location_manager.get_location(state["current_location"])

    state_info = f"""[СОСТОЯНИЕ ИГРОКА]
Имя: {state['player_name']} | Уровень: {state['level']} | XP: {state['xp']}
Локация: {state['current_location']} | Босс: {state['current_boss'] or 'нет'}
Пройдено боссов: {len(state['defeated_bosses'])} | Инвентарь: {', '.join(state['inventory']) or 'пусто'}
Доступные боссы: {', '.join(available_bosses) or 'все пройдены'}
Открытые локации: {', '.join(state['unlocked_locations'])}
Описание локации: {loc_data.get('description', '')}"""

    anchor = ""
    if include_anchor:
        anchor = ANCHOR_TEMPLATE.format(
            level=state["level"], xp=state["xp"],
            location=state["current_location"],
            current_boss=state["current_boss"] or "нет",
            defeated_count=len(state["defeated_bosses"])
        )

    ctx = context.get_context(max_tokens=1500)
    learning = context.get_learning_summary()
    last_code = context.get_last_code()

    # Игрок редко ставит /boss заранее — эскалатор всё равно должен работать
    # против того босса, которого движок и так уже показывает игроку как
    # следующего (see feedback "🎯 Следующий босс: ..."), иначе ограничение
    # молча выключается всякий раз, когда цель не выбрана явно.
    effective_boss = state["current_boss"] or (available_bosses[0] if available_bosses else None)

    help_instruction = ""
    if effective_boss and not _explicit_solution_requested(user_input):
        help_instruction = HELP_LEVEL_INSTRUCTIONS[context.get_help_level()]
    elif effective_boss:
        help_instruction = "Игрок явно попросил решение — дай полный код с объяснением."

    if for_api:
        system = SYSTEM_PROMPT_SHORT
        if anchor:
            system += f"\n\n{anchor}"
        if learning:
            system += f"\n\n[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}"

        user_parts = [state_info]
        if help_instruction:
            user_parts.append(f"[УРОВЕНЬ ПОМОЩИ] {help_instruction}")
        if ctx:
            user_parts.append(f"[КОНТЕКСТ]\n{ctx}")
        if last_code:
            user_parts.append(f"[ПОСЛЕДНИЙ КОД]\n```python\n{last_code[:500]}\n```")
        user_parts.append(f"[ТЕКУЩИЙ ВОПРОС]\nИгрок: {user_input}\n\nНаставник:")

        return {"system": system, "user": "\n\n".join(user_parts)}

    parts = [SYSTEM_PROMPT_SHORT]
    if anchor:
        parts.append(anchor)
    parts.append(state_info)
    if help_instruction:
        parts.append(f"[УРОВЕНЬ ПОМОЩИ] {help_instruction}")
    if learning:
        parts.append(f"[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}")
    if ctx:
        parts.append(f"[КОНТЕКСТ]\n{ctx}")
    if last_code:
        parts.append(f"[ПОСЛЕДНИЙ КОД]\n```python\n{last_code[:500]}\n```")
    parts.append(f"[ТЕКУЩИЙ ВОПРОС]\nИгрок: {user_input}")
    parts.append("Наставник:")
    return {"prompt": "\n\n".join(parts)}
