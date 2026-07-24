"""Регрессия на найденный игроком эксплойт: раньше отправка кода начисляла XP
"за сам факт написания кода" в дополнение к награде босса, и это же начисление
повторялось при каждой повторной отправке одного и того же кода — бесконечный
фарм XP без реального прогресса."""

from code_souls.game import RPGGame

WORKING_GUESS_NUMBER_CODE = """
def guess_number():
    secret = 42
    guesses = 0
    while guesses < 3:
        guess = guesses
        if guess == secret:
            return True
        guesses += 1
    return False

print(guess_number())
"""


def make_game(tmp_path):
    return RPGGame(data_dir=tmp_path)


def test_boss_victory_awards_only_boss_reward_not_extra_code_xp(tmp_path):
    game = make_game(tmp_path)
    game.set_boss("Угадай число")

    _, xp = game._process_code_submission(WORKING_GUESS_NUMBER_CODE)

    reward = game.location_manager.boss_reward("Угадай число")
    assert xp == reward["xp"]
    assert game.state["defeated_bosses"] == ["Угадай число"]


def test_resubmitting_defeated_boss_code_gives_no_more_xp(tmp_path):
    game = make_game(tmp_path)
    game.set_boss("Угадай число")
    _, first_xp = game._process_code_submission(WORKING_GUESS_NUMBER_CODE)
    assert first_xp > 0

    # Игрок снова целится в того же (уже побеждённого) босса и шлёт тот же код
    game.set_boss("Угадай число")
    _, second_xp = game._process_code_submission(WORKING_GUESS_NUMBER_CODE)

    assert second_xp == 0
    assert game.state["defeated_bosses"] == ["Угадай число"]  # не задвоилось


def test_code_without_active_boss_gives_no_xp_even_on_repeat(tmp_path):
    game = make_game(tmp_path)
    assert game.state["current_boss"] is None

    _, xp1 = game._process_code_submission(WORKING_GUESS_NUMBER_CODE)
    _, xp2 = game._process_code_submission(WORKING_GUESS_NUMBER_CODE)

    assert xp1 == 0
    assert xp2 == 0
    assert game.state["xp"] == 0
