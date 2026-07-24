"""Тесты XPSystem: начисление XP, level up, разблокировка локаций по порогам."""

from code_souls.engine.location import LocationManager
from code_souls.engine.state import default_state
from code_souls.engine.xp import add_xp, xp_for_level

CONFIG = {"xp_per_level_up": 50, "xp_per_location_unlocked": 100}


def make_location_manager(locations: dict) -> LocationManager:
    manager = LocationManager.__new__(LocationManager)
    manager.locations = locations
    manager.bosses = {}
    return manager


def test_xp_for_level_formula():
    assert xp_for_level(1) == 200
    assert xp_for_level(5) == 1000


def test_add_xp_below_level_threshold_does_not_level_up():
    state = default_state()
    manager = make_location_manager({})
    leveled_up, unlocked = add_xp(state, 50, CONFIG, manager)
    assert state["xp"] == 50
    assert state["total_xp"] == 50
    assert not leveled_up
    assert unlocked == []


def test_add_xp_triggers_level_up_and_bonus():
    state = default_state()
    manager = make_location_manager({})
    # xp_for_level(2) == 400 — ровно столько нужно, чтобы поднять уровень с 1 до 2
    leveled_up, unlocked = add_xp(state, 400, CONFIG, manager)
    assert leveled_up
    assert state["level"] == 2
    # После level up начисляется бонус xp_per_level_up (50), который остаётся в запасе XP
    assert state["xp"] == 50
    assert state["total_xp"] == 450


def test_add_xp_unlocks_location_when_thresholds_met():
    state = default_state()
    state["level"] = 5
    state["total_xp"] = 400
    manager = make_location_manager({
        "OOP Castle": {"level_required": 5, "xp_to_unlock": 500},
    })
    leveled_up, unlocked = add_xp(state, 200, CONFIG, manager)
    assert "OOP Castle" in unlocked
    assert "OOP Castle" in state["unlocked_locations"]


def test_add_xp_zero_or_negative_is_noop():
    state = default_state()
    manager = make_location_manager({})
    leveled_up, unlocked = add_xp(state, 0, CONFIG, manager)
    assert not leveled_up
    assert unlocked == []
    assert state["xp"] == 0
