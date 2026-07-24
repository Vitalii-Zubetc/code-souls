"""CLI-цикл. Перенесено из main.py v4 без изменения UX — только источник данных
теперь RPGGame вместо RPGTutorV4."""

import os
import time
from pathlib import Path

import requests

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.markdown import Markdown
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("[INFO] pip install rich — для красивого вывода")

from .config import CONFIG
from .game import RPGGame


def print_banner():
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   🎮  CODE SOULS — RPG НАСТАВНИК ПО ПРОГРАММИРОВАНИЮ  🎮                     ║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Команды:                                                                    ║
║    /status       — статус игрока                                             ║
║    /achievements — достижения                                              ║
║    /history      — история сообщений                                         ║
║    /codehistory  — история кода                                            ║
║    /export       — экспорт сессии                                          ║
║    /submit       — отправить код из файла целиком (/submit my_works/x.py)   ║
║    /boss         — установить босса                                          ║
║    /xp           — добавить XP вручную                                      ║
║    /reset        — сбросить прогресс (с бэкапом)                            ║
║    /clear        — очистить экран                                           ║
║    /quit         — выход                                                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")


def show_status(game: RPGGame):
    state = game.state
    avail_bosses = game.location_manager.available_bosses(state)
    loc_data = game.location_manager.get_location(state["current_location"])

    if RICH_AVAILABLE:
        table = Table(title="📊 Статус игрока", border_style="cyan")
        table.add_column("Параметр", style="bold")
        table.add_column("Значение", style="green")

        table.add_row("Имя", state["player_name"])
        table.add_row("Уровень", str(state["level"]))
        table.add_row("XP", str(state["xp"]))
        table.add_row("Всего XP", str(state["total_xp"]))
        table.add_row("Локация", state["current_location"])
        table.add_row("Описание", loc_data.get("description", ""))
        table.add_row("Активный босс", state["current_boss"] or "—")
        table.add_row("Доступные боссы", ", ".join(avail_bosses) or "все пройдены")
        table.add_row("Пройдено боссов", str(len(state["defeated_bosses"])))
        table.add_row("Инвентарь", ", ".join(state["inventory"]) or "пусто")
        table.add_row("Открытые локации", ", ".join(state["unlocked_locations"]))
        table.add_row("Достижений", str(len(state["achievements"])))

        Console().print(table)
    else:
        print(f"""
📊 СТАТУС ИГРОКА
  Имя:           {state['player_name']}
  Уровень:       {state['level']}
  XP:            {state['xp']} (всего {state['total_xp']})
  Локация:       {state['current_location']}
  Активный босс: {state['current_boss'] or '—'}
  Доступно:      {', '.join(avail_bosses) or 'все пройдены'}
  Пройдено:      {len(state['defeated_bosses'])} боссов
""")


def show_achievements(game: RPGGame, limit: int = 10):
    rows = game.history.get_achievements(limit)
    if RICH_AVAILABLE:
        table = Table(title="🏆 Достижения", border_style="yellow")
        table.add_column("Дата")
        table.add_column("Название", style="bold")
        table.add_column("Описание")
        table.add_column("XP", style="green")
        for row in reversed(rows):
            table.add_row(row[0][:10], row[1], row[2], str(row[3]))
        Console().print(table)
    else:
        print("\n🏆 ДОСТИЖЕНИЯ:")
        for row in reversed(rows):
            print(f"  [{row[0][:10]}] {row[1]} — {row[2]} (+{row[3]} XP)")


def show_history(game: RPGGame, limit: int = 10):
    rows = game.history.get_messages(limit)
    for row in reversed(rows):
        ts, role, content, model, xp, loc = row
        icon = "👤" if role == "user" else "🎓"
        print(f"{icon} [{ts[:19]}] [{model}] [📍{loc}] +{xp}XP")
        print(content[:200])
        print("-" * 50)


def show_code_history(game: RPGGame, limit: int = 5):
    rows = game.history.get_code_submissions(limit)
    if RICH_AVAILABLE:
        table = Table(title="💻 История кода", border_style="green")
        table.add_column("Дата")
        table.add_column("Сложность")
        table.add_column("Функций")
        table.add_column("Классов")
        table.add_column("XP", style="green")
        table.add_column("Босс")
        for row in reversed(rows):
            ts, lang, complexity, functions, classes, xp, boss, defeated = row
            boss_label = f"{boss} {'✅' if defeated else '❌'}" if boss else "—"
            table.add_row(ts[:10], str(complexity), str(functions), str(classes), str(xp), boss_label)
        Console().print(table)
    else:
        print("\n💻 ИСТОРИЯ КОДА:")
        for row in reversed(rows):
            ts, lang, complexity, functions, classes, xp, boss, defeated = row
            print(f"  [{ts[:10]}] Сложность:{complexity} | Ф:{functions} | К:{classes} | +{xp} XP | Босс: {boss or '—'}")


def _send_to_narrator(game: RPGGame, text: str) -> None:
    """Отправляет один цельный текст (вопрос или код) наставнику и печатает ответ.
    Используется и для обычного ввода, и для /submit — код всегда уходит одним куском,
    а не построчно, как при вставке в input()."""
    print("\n🎓 Наставник думает...")
    start = time.time()

    response, source, complexity = game.process_message(text)

    elapsed = time.time() - start
    icon = "🌐" if source == "api" else "💻" if source == "local" else "⚠️"
    src_text = "API" if source == "api" else "Локально" if source == "local" else "Ошибка"

    if RICH_AVAILABLE:
        Console().print(Panel(Markdown(response), border_style="blue",
                               title=f"{icon} {src_text} | Сложность: {complexity:.2f} | ⏱️ {elapsed:.1f}s"))
    else:
        print(f"\n{'='*60}\n[{icon} {src_text}] Сложность: {complexity:.2f} | ⏱️ {elapsed:.1f}s\n{'='*60}")
        print(response)
        print(f"{'='*60}")


def main():
    print_banner()
    game = RPGGame()

    print("🔌 Проверка Ollama...")
    try:
        r = requests.get(f"{CONFIG['ollama_url']}/api/tags", timeout=5)
        if r.status_code == 200:
            models = [m["name"] for m in r.json().get("models", [])]
            if CONFIG["ollama_model"] in models:
                print(f"✅ {CONFIG['ollama_model']} найдена!")
            else:
                print(f"⚠️  {CONFIG['ollama_model']} не найдена. Скачай: ollama pull {CONFIG['ollama_model']}")
        else:
            print("⚠️  Ollama отвечает странно")
    except requests.exceptions.ConnectionError:
        print("❌ Ollama не запущена! Запусти: ollama serve")
        return

    if CONFIG["use_api"]:
        print(f"🔑 API: ВКЛ ({CONFIG['api_provider']})")
        if not CONFIG["api_key"]:
            print("⚠️  Ключ не задан! Работаем локально.")
            CONFIG["use_api"] = False
    else:
        print("🔑 API: ОТКЛ (только локальная модель)")

    print("\n" + "=" * 60)
    print("🚀 Наставник готов! Начни свой путь.")
    print("=" * 60 + "\n")

    while True:
        try:
            user_input = input("\n👤 Ты > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n👋 До встречи, путник!")
            break

        if not user_input:
            continue

        if user_input in ("/quit", "/exit", "/q"):
            print("👋 До встречи!")
            break
        elif user_input == "/status":
            show_status(game)
            continue
        elif user_input == "/achievements":
            show_achievements(game)
            continue
        elif user_input == "/history":
            show_history(game)
            continue
        elif user_input == "/codehistory":
            show_code_history(game)
            continue
        elif user_input == "/export":
            filename = game.export_session()
            print(f"💾 Сессия экспортирована в {filename}")
            continue
        elif user_input.startswith("/submit "):
            path_str = user_input[len("/submit "):].strip()
            file_path = Path(path_str)
            if not file_path.is_file():
                print(f"❌ Файл не найден: {path_str}")
                continue
            code = file_path.read_text(encoding="utf-8")
            print(f"📤 Код из {file_path} ({len(code.splitlines())} строк) уходит наставнику целиком.")
            _send_to_narrator(game, code)
            continue
        elif user_input.startswith("/boss "):
            name = user_input[6:].strip()
            game.set_boss(name)
            print(f"🎯 Босс: {name}")
            continue
        elif user_input.startswith("/xp "):
            try:
                xp = int(user_input[4:].strip())
                game.add_manual_xp(xp)
                print(f"✅ +{xp} XP!")
            except ValueError:
                print("❌ /xp 100")
            continue
        elif user_input == "/reset":
            confirm = input("Введи 'ДА' для сброса: ").strip()
            if confirm == "ДА":
                game.reset_progress()
            else:
                print("❌ Отменено")
            continue
        elif user_input == "/clear":
            os.system("cls" if os.name == "nt" else "clear")
            print_banner()
            continue
        elif user_input.startswith("/"):
            print("❌ Неизвестная команда")
            continue

        _send_to_narrator(game, user_input)


if __name__ == "__main__":
    main()
