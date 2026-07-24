"""SQLite-история: сообщения, достижения, отправки кода. Перенесено из main.py v4."""

import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple


class HistoryStore:
    def __init__(self, db_file: Path):
        self.db_file = db_file
        self._init_db()

    def _init_db(self) -> None:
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
                complexity INTEGER, functions_count INTEGER, classes_count INTEGER,
                boss TEXT, boss_defeated BOOLEAN DEFAULT 0
            )
        """)

        conn.commit()
        conn.close()

    def reset(self) -> None:
        if self.db_file.exists():
            self.db_file.unlink()
        self._init_db()

    def save_message(self, role: str, content: str, location: str, importance: int = 1,
                      xp: int = 0, is_code: bool = False, model_used: str = "local") -> None:
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO messages (timestamp, role, content, importance, xp_gained, code_submitted, location, model_used)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now().isoformat(), role, content, importance, xp, 1 if is_code else 0,
              location, model_used))
        conn.commit()
        conn.close()

    def save_achievement(self, name: str, description: str, xp: int = 0) -> Dict[str, Any]:
        ach = {"timestamp": datetime.now().isoformat(), "name": name, "description": description, "xp_gained": xp}
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO achievements (timestamp, name, description, xp_gained) VALUES (?, ?, ?, ?)",
                        (ach["timestamp"], name, description, xp))
        conn.commit()
        conn.close()
        return ach

    def save_code_submission(self, code: str, language: str, description: str, feedback: str,
                              xp: int, analysis: Dict, boss: str = None, boss_defeated: bool = False) -> None:
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO code_submissions
                (timestamp, code, language, description, feedback, xp_gained, complexity, functions_count, classes_count, boss, boss_defeated)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (datetime.now().isoformat(), code[:2000], language, description, feedback, xp,
              analysis.get("complexity", 1), analysis.get("functions", 0), analysis.get("classes", 0),
              boss, 1 if boss_defeated else 0))
        conn.commit()
        conn.close()

    def get_achievements(self, limit: int = 10) -> List[Tuple]:
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, name, description, xp_gained FROM achievements ORDER BY id DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_messages(self, limit: int = 10) -> List[Tuple]:
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, role, content, model_used, xp_gained, location
            FROM messages ORDER BY id DESC LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_code_submissions(self, limit: int = 5) -> List[Tuple]:
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT timestamp, language, complexity, functions_count, classes_count, xp_gained, boss, boss_defeated
            FROM code_submissions ORDER BY id DESC LIMIT ?
        """, (limit,))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def count_recent_failures_for_boss(self, boss: str, limit: int = 20) -> int:
        """Сколько раз подряд (в пределах limit последних попыток) игрок не побеждал этого босса — для death counter."""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT boss_defeated FROM code_submissions
            WHERE boss = ? ORDER BY id DESC LIMIT ?
        """, (boss, limit))
        rows = cursor.fetchall()
        conn.close()
        streak = 0
        for (defeated,) in rows:
            if defeated:
                break
            streak += 1
        return streak
