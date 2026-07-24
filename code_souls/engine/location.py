"""Карта мира и боссы — данные из game_data/world.json и game_data/bosses.json.

Раньше (v4) LOCATION_TREE был захардкожен в main.py. Теперь это данные,
логика (какие боссы доступны, что разблокировано) — здесь, в Python.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional


class LocationManager:
    def __init__(self, world_file: Path, bosses_file: Path):
        with open(world_file, "r", encoding="utf-8") as f:
            self.locations: Dict[str, Any] = json.load(f)["locations"]
        with open(bosses_file, "r", encoding="utf-8") as f:
            self.bosses: Dict[str, Any] = json.load(f)["bosses"]

    def get_location(self, name: str) -> Dict[str, Any]:
        return self.locations.get(name, {})

    def available_bosses(self, state: Dict) -> List[str]:
        loc = self.get_location(state["current_location"])
        return [b for b in loc.get("bosses", []) if b not in state["defeated_bosses"]]

    def unlocked_next_locations(self, state: Dict) -> List[str]:
        loc = self.get_location(state["current_location"])
        return [l for l in loc.get("next_locations", []) if l in state["unlocked_locations"]]

    def boss_criteria(self, boss_name: str) -> Optional[Dict]:
        boss = self.bosses.get(boss_name)
        return boss.get("criteria") if boss else None

    def boss_reward(self, boss_name: str) -> Dict:
        boss = self.bosses.get(boss_name)
        return boss.get("reward", {"xp": 0}) if boss else {"xp": 0}

    def forbidden_constructs(self, location_name: str) -> List[str]:
        return self.get_location(location_name).get("forbidden_constructs", [])

    def required_paradigm(self, location_name: str) -> Optional[str]:
        return self.get_location(location_name).get("required_paradigm")

    def check_new_unlocks(self, state: Dict) -> List[str]:
        """Локации, которые становятся доступны при текущем level/total_xp игрока."""
        unlocked = []
        for loc_name, loc_data in self.locations.items():
            if (loc_name not in state["unlocked_locations"]
                    and state["level"] >= loc_data["level_required"]
                    and state["total_xp"] >= loc_data["xp_to_unlock"]):
                unlocked.append(loc_name)
        return unlocked
