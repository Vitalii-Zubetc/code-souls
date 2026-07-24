"""Тесты BossValidator — ключевая гарантия, что победу над боссом решает Python, а не LLM."""

from code_souls.engine.boss import BossValidator, analyze_structure

CALC_CRITERIA = {
    "min_functions": 2,
    "min_classes": 0,
    "requires_construct": ["list"],
    "forbidden_constructs": [],
    "min_lines": 15,
}

RECURSION_ONLY_CRITERIA = {
    "min_functions": 1,
    "min_classes": 0,
    "requires_construct": ["recursion"],
    "forbidden_constructs": ["dict", "for"],
    "min_lines": 5,
}


def test_boss_passes_when_all_criteria_met():
    code = """
def add(history, value):
    history.append(value)
    return history

def show(history):
    for item in history:
        print(item)

history = []
add(history, 1)
add(history, 2)
add(history, 3)
add(history, 4)
add(history, 5)
show(history)
print("done")
print("history feature complete")
"""
    result = BossValidator().check(code, CALC_CRITERIA)
    assert result.passed
    assert not result.missing_requirements


def test_boss_fails_when_construct_missing():
    code = """
def add(x, y):
    return x + y
"""
    result = BossValidator().check(code, CALC_CRITERIA)
    assert not result.passed
    assert "list" in result.missing_requirements


def test_boss_fails_on_syntax_error():
    code = "def broken(:\n    pass"
    result = BossValidator().check(code, CALC_CRITERIA)
    assert not result.passed
    assert result.syntax_error is not None


def test_praising_text_does_not_pass_boss():
    """Регрессия на антипаттерн v4: раньше 'победа'/'прекрасно' в тексте засчитывали босса.
    Теперь на входе только код, слова не имеют значения — критерии должны реально не выполняться."""
    code_disguised_as_victory = "победа прекрасно элегантно"
    result = BossValidator().check(code_disguised_as_victory, CALC_CRITERIA)
    assert not result.passed


def test_recursion_required_and_forbidden_constructs_enforced():
    good_code = """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
"""
    result = BossValidator().check(good_code, RECURSION_ONLY_CRITERIA)
    assert result.passed

    code_with_for_loop = """
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
"""
    result = BossValidator().check(code_with_for_loop, RECURSION_ONLY_CRITERIA)
    assert not result.passed
    assert "for" in result.forbidden_found
    assert "recursion" in result.missing_requirements


def test_inheritance_detector():
    from code_souls.engine.boss import _has_inheritance
    import ast

    tree_with = ast.parse("class Hero(Character):\n    pass")
    tree_without = ast.parse("class Hero:\n    pass")
    assert _has_inheritance(tree_with)
    assert not _has_inheritance(tree_without)


def test_analyze_structure_counts_functions_and_classes():
    code = """
class A:
    def method(self):
        pass

def standalone():
    pass
"""
    analysis = analyze_structure(code)
    assert analysis["classes"] == 1
    assert analysis["functions"] == 2
    assert analysis["valid"] is True


def test_analyze_structure_handles_syntax_error():
    analysis = analyze_structure("def broken(:")
    assert analysis["valid"] is False
