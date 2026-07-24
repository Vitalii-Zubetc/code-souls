"""XP, уровни, разблокировка локаций. Чистая логика над словарём состояния — без побочных
эффектов (сохранение в БД/файл — забота вызывающего кода)."""

from typing import Dict, List, Tuple

from .location import LocationManager


def xp_for_level(level: int) -> int:
    return level * 200


def add_xp(state: Dict, amount: int, config: Dict, location_manager: LocationManager) -> Tuple[bool, List[str]]:
    """Начисляет XP, поднимает уровень и разблокирует локации по порогам.

    Возвращает (leveled_up, newly_unlocked_locations). Мутирует state на месте.
    """
    if amount <= 0:
        return False, []

    state["xp"] += amount
    state["total_xp"] += amount

    leveled_up = False
    while state["xp"] >= xp_for_level(state["level"] + 1):
        state["xp"] -= xp_for_level(state["level"] + 1)
        state["level"] += 1
        leveled_up = True
        bonus = config["xp_per_level_up"]
        state["xp"] += bonus
        state["total_xp"] += bonus

    unlocked = location_manager.check_new_unlocks(state)
    for loc_name in unlocked:
        state["unlocked_locations"].append(loc_name)
        bonus = config["xp_per_location_unlocked"]
        state["xp"] += bonus
        state["total_xp"] += bonus

    return leveled_up, unlocked
