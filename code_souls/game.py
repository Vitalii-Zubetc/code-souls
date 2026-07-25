"""RPGGame — оркестрация Engine (state/history/xp/boss/location) и Narrator (LLM).

Ключевое отличие от v4 RPGTutorV4: победа над боссом проверяется BossValidator
(AST) по коду игрока, а не по ключевым словам в ответе LLM. XP за "изученные темы"
из текста ответа LLM (_extract_topics в v4) убран целиком — это был тот же
антипаттерн: LLM решает исход игры.
"""

from pathlib import Path
from typing import Dict, Tuple

from .config import CONFIG, GAME_DATA_DIR, WORLD_FILE, BOSSES_FILE
from .engine.state import StateStore
from .engine.history import HistoryStore
from .engine.location import LocationManager
from .engine.boss import BossValidator, analyze_structure
from .engine.xp import add_xp
from .narrator.context import ContextManager
from .narrator.prompts import build_prompt
from .narrator.llm import call_ollama, call_api_with_fallback
from .narrator.router import detect_complexity, should_use_api


class RPGGame:
    def __init__(self, config: Dict = None, data_dir: Path = None):
        self.config = config or CONFIG
        data_dir = data_dir or Path(GAME_DATA_DIR)

        self.state_store = StateStore(data_dir / "player.json", data_dir / "player.json.bak")
        self.history = HistoryStore(data_dir / "history.db")
        self.location_manager = LocationManager(Path(WORLD_FILE), Path(BOSSES_FILE))
        self.boss_validator = BossValidator()
        self.context = ContextManager(max_tokens=self.config["max_context_tokens"])

        self.state = self.state_store.load()
        self.message_count = self.state.get("message_count", 0)
        self.session_stats = {"messages": 0, "xp_gained": 0, "code_submissions": 0, "bosses_defeated": 0}

    def _save(self) -> None:
        self.state["message_count"] = self.message_count
        self.state_store.save(self.state)

    def _add_xp(self, amount: int) -> Tuple[bool, list]:
        leveled_up, unlocked = add_xp(self.state, amount, self.config, self.location_manager)
        self.session_stats["xp_gained"] += amount

        if leveled_up:
            self.history.save_achievement(
                f"Уровень {self.state['level']}", "Достигнут новый уровень!", self.config["xp_per_level_up"]
            )
        for loc_name in unlocked:
            self.history.save_achievement(
                f"Открыта локация: {loc_name}",
                self.location_manager.get_location(loc_name).get("description", ""),
                self.config["xp_per_location_unlocked"],
            )
        return leveled_up, unlocked

    def _process_code_submission(self, code: str) -> Tuple[str, int]:
        """XP начисляется ТОЛЬКО за реальную победу над боссом — один раз за босса.

        Раньше (баг) каждая отправка кода дополнительно получала "code_xp" за сам факт
        написания кода — это давало и двойной зачёт при победе (боссовая награда + code_xp
        за тот же код), и позволяло фармить XP, повторно отправляя один и тот же код без
        всякого прогресса. Теперь код без активного босса — это просто тренировка: разбор
        структуры показывается, но XP не начисляется.
        """
        self.session_stats["code_submissions"] += 1
        current_boss = self.state["current_boss"]
        analysis = analyze_structure(code)
        feedback_lines = [
            f"📊 Анализ кода (сложность {analysis['complexity']}/5) — "
            f"функций: {analysis['functions']}, классов: {analysis['classes']}",
        ]
        boss_defeated = False
        boss_xp = 0

        if current_boss:
            if current_boss in self.state["defeated_bosses"]:
                feedback_lines.append(
                    f"ℹ️ Босс «{current_boss}» уже повержен ранее — повторная отправка не даёт XP. "
                    f"Выбери новую цель через /boss или попробуй New Game+."
                )
            else:
                criteria = self.location_manager.boss_criteria(current_boss)
                if criteria is None:
                    feedback_lines.append(
                        f"⚠️ Для босса «{current_boss}» ещё не заданы критерии проверки в bosses.json."
                    )
                else:
                    result = self.boss_validator.check(code, criteria)
                    if result.syntax_error:
                        feedback_lines.append(f"💀 Код не компилируется: {result.syntax_error}")
                    elif result.passed:
                        boss_defeated = True
                        reward = self.location_manager.boss_reward(current_boss)
                        boss_xp = reward.get("xp", 0)
                        self.state["defeated_bosses"].append(current_boss)
                        self.state["current_boss"] = None
                        self.context.reset_help_level()
                        self.session_stats["bosses_defeated"] += 1
                        self.history.save_achievement(
                            f"🏆 Победа над {current_boss}", f"Босс {current_boss} повержен!", boss_xp
                        )
                        feedback_lines.append(f"🏆 **БОСС «{current_boss}» ПОВЕРЖЕН!** +{boss_xp} XP!")
                    else:
                        feedback_lines.append(f"💀 Босс «{current_boss}» ещё не побеждён.")
                        if result.missing_requirements:
                            feedback_lines.append(f"Не хватает: {', '.join(result.missing_requirements)}")
                        if result.forbidden_found:
                            feedback_lines.append(f"Запрещено в этой локации: {', '.join(result.forbidden_found)}")

                    death_streak = self.history.count_recent_failures_for_boss(current_boss)
                    if death_streak and death_streak % 5 == 0:
                        feedback_lines.append(
                            f"💀 Смерть #{death_streak} на этом боссе. Похоже, ты спотыкаешься на одном и том же "
                            f"месте — стоит потренировать именно недостающий навык, а не биться в лоб."
                        )
        else:
            feedback_lines.append(
                "🧭 Код принят к сведению, но XP не начисляется — он не привязан ни к одному боссу. "
                "Установи цель через /boss <имя>, чтобы отправка кода приносила награду."
            )

        total_xp = boss_xp
        leveled_up, unlocked = self._add_xp(total_xp)

        if leveled_up:
            feedback_lines.append(f"🎉 НОВЫЙ УРОВЕНЬ! Теперь ты {self.state['level']} уровня!")
        if unlocked:
            feedback_lines.append(f"🗺️ Открыты локации: {', '.join(unlocked)}")

        available = self.location_manager.available_bosses(self.state)
        if available:
            feedback_lines.append(f"🎯 Следующий босс: {available[0]}")

        feedback = "\n".join(feedback_lines)
        self.history.save_code_submission(
            code, "python", code, feedback, total_xp, analysis,
            boss=current_boss, boss_defeated=boss_defeated,
        )
        self._save()
        return feedback, total_xp

    def process_message(self, user_input: str) -> Tuple[str, str, float]:
        if not user_input.strip():
            return "[Наставник ждёт твоего вопроса...]", "none", 0.0

        self.history.save_message("user", user_input, self.state["current_location"])
        self.context.add_message("user", user_input)
        self.message_count += 1

        if self.context.is_code(user_input):
            response, xp = self._process_code_submission(user_input)
            self.history.save_message(
                "assistant", response, self.state["current_location"],
                importance=5, xp=xp, is_code=True, model_used="local",
            )
            self.context.add_message("assistant", response, importance=5)
            self.session_stats["messages"] += 1
            return response, "local", 0.5

        include_anchor = self.message_count % self.config["anchor_interval"] == 0
        complexity = detect_complexity(user_input, self.context)
        use_api = should_use_api(self.config, complexity)

        if use_api:
            prompt_data = build_prompt(
                self.state, self.context, self.location_manager, user_input, include_anchor, for_api=True
            )

            def rebuild_local(user_content: str) -> Dict:
                return build_prompt(
                    self.state, self.context, self.location_manager, user_content,
                    include_anchor=False, for_api=False,
                )

            response, source = call_api_with_fallback(self.config, prompt_data, rebuild_local)
        else:
            prompt_data = build_prompt(
                self.state, self.context, self.location_manager, user_input, include_anchor, for_api=False
            )
            response, success = call_ollama(self.config, prompt_data)
            source = "local" if success else "error"

        self.history.save_message(
            "assistant", response, self.state["current_location"],
            importance=3 if complexity > 0.5 else 2, model_used=source,
        )
        self.context.add_message("assistant", response)
        self.session_stats["messages"] += 1
        self._save()

        return response, source, complexity

    def set_boss(self, name: str) -> None:
        self.state["current_boss"] = name
        self.context.reset_help_level()
        self._save()

    def add_manual_xp(self, amount: int) -> Tuple[bool, list]:
        result = self._add_xp(amount)
        self._save()
        return result

    def export_session(self, filename: str = None) -> str:
        import json
        from datetime import datetime

        if not filename:
            filename = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        export_data = {
            "state": self.state,
            "session_stats": self.session_stats,
            "messages": self.history.get_messages(limit=10_000),
            "achievements": self.history.get_achievements(limit=10_000),
            "code_submissions": self.history.get_code_submissions(limit=10_000),
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        return filename

    def reset_progress(self) -> None:
        import shutil
        from datetime import datetime

        if self.state_store.state_file.exists():
            backup = f"player_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            shutil.copy2(self.state_store.state_file, backup)
            print(f"💾 Бэкап создан: {backup}")

        self.state_store.reset()
        self.history.reset()

        from .engine.state import default_state
        self.state = default_state()
        self.message_count = 0
        self.context = ContextManager(max_tokens=self.config["max_context_tokens"])
        print("✅ Прогресс сброшен. Начни путь заново!")
