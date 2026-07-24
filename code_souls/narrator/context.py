"""Приоритетный контекст для диалога с LLM. Перенесено из main.py v4 без изменения логики
(кроме is_code, который стал публичным — им пользуется и narrator, и engine)."""

import re
from collections import deque
from datetime import datetime


class ContextManager:
    """Управление долгосрочным контекстом с приоритетами"""

    def __init__(self, max_tokens: int = 6000):
        self.max_tokens = max_tokens
        self.important_messages = deque(maxlen=10)
        self.recent_messages = deque(maxlen=15)
        self.learning_summary = ""
        self.last_code = ""

    def add_message(self, role: str, content: str, importance: int = 1):
        msg = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "importance": importance
        }

        if self.is_code(content):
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

    def is_code(self, content: str) -> bool:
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
        parts = []
        total = 0

        for msg in self.important_messages:
            text = f"{'👤' if msg['role']=='user' else '🎓'}: {msg['content'][:400]}"
            tokens = len(text) // 3
            if total + tokens > max_tokens:
                break
            parts.append(text)
            total += tokens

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
