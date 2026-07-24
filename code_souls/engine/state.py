"""Снапшот состояния игрока: JSON + бэкап. Перенесено из main.py v4 без изменения логики."""

import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict


def default_state() -> Dict:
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
    }


class StateStore:
    """Загрузка/сохранение снапшота игрока с автоматическим бэкапом."""

    def __init__(self, state_file: Path, backup_file: Path):
        self.state_file = state_file
        self.backup_file = backup_file

    def load(self) -> Dict:
        if self.state_file.exists():
            try:
                with open(self.state_file, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                defaults = default_state()
                for k, v in defaults.items():
                    if k not in saved:
                        saved[k] = v
                return saved
            except (json.JSONDecodeError, IOError):
                print("⚠️  Основной файл повреждён, пробуем бэкап...")

        if self.backup_file.exists():
            try:
                with open(self.backup_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                print("⚠️  Бэкап тоже повреждён, создаём новое состояние...")

        return default_state()

    def save(self, state: Dict) -> None:
        if self.state_file.exists():
            shutil.copy2(self.state_file, self.backup_file)
        with open(self.state_file, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)

    def reset(self) -> None:
        for f in (self.state_file, self.backup_file):
            if f.exists():
                f.unlink()
