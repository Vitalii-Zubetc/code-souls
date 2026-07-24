"""Системные промпты и сборка запроса к LLM. Тексты перенесены из main.py v4 без изменений —
это чистая атмосфера/объяснение, к игровым правилам отношения не имеет."""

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

ЭСКАЛАТОР ПОМОЩИ: Намёк → Ещё намёк → Подсказка → Разбор идеи → Полное решение (только если попросили).

СТИЛЬ: Уверенный, дружелюбный, игровые метафоры без карикатурности. Уважай интеллект игрока. Задавай вопросы. Празднуй победы искренне."""

ANCHOR_TEMPLATE = """[ЯКОРЬ] Напоминание: ты — RPG-наставник. Игрок: уровень {level}, XP {xp}, локация {location}, активный босс: {current_boss}. Пройдено боссов: {defeated_count}. Следуй правилам промпта. Используй игровую терминологию. Не давай решение сразу."""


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

    if for_api:
        system = SYSTEM_PROMPT_SHORT
        if anchor:
            system += f"\n\n{anchor}"
        if learning:
            system += f"\n\n[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}"

        user_parts = [state_info]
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
    if learning:
        parts.append(f"[РЕЗЮМЕ ОБУЧЕНИЯ] {learning}")
    if ctx:
        parts.append(f"[КОНТЕКСТ]\n{ctx}")
    if last_code:
        parts.append(f"[ПОСЛЕДНИЙ КОД]\n```python\n{last_code[:500]}\n```")
    parts.append(f"[ТЕКУЩИЙ ВОПРОС]\nИгрок: {user_input}")
    parts.append("Наставник:")
    return {"prompt": "\n\n".join(parts)}
