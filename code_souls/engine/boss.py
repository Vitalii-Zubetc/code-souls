"""BossValidator — детерминированная проверка кода игрока через AST.

Заменяет старый _check_boss_defeat (v4), который определял победу по ключевым
словам в тексте, сгенерированном LLM. Здесь Python сам разбирает структуру кода:
никакого участия LLM в решении "босс побеждён или нет".
"""

import ast
from dataclasses import dataclass, field
from typing import Dict, List, Optional


def _count_functions(tree: ast.AST) -> int:
    return sum(1 for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)))


def _count_classes(tree: ast.AST) -> int:
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.ClassDef))


def _has_dict(tree: ast.AST) -> bool:
    return any(isinstance(n, (ast.Dict, ast.DictComp)) for n in ast.walk(tree))


def _has_list(tree: ast.AST) -> bool:
    return any(isinstance(n, (ast.List, ast.ListComp)) for n in ast.walk(tree))


def _has_for(tree: ast.AST) -> bool:
    return any(isinstance(n, ast.For) for n in ast.walk(tree))


def _has_while(tree: ast.AST) -> bool:
    return any(isinstance(n, ast.While) for n in ast.walk(tree))


def _has_try_except(tree: ast.AST) -> bool:
    return any(isinstance(n, ast.Try) for n in ast.walk(tree))


def _has_class(tree: ast.AST) -> bool:
    return _count_classes(tree) > 0


def _has_inheritance(tree: ast.AST) -> bool:
    return any(isinstance(n, ast.ClassDef) and n.bases for n in ast.walk(tree))


def _has_generator(tree: ast.AST) -> bool:
    return any(isinstance(n, (ast.Yield, ast.YieldFrom)) for n in ast.walk(tree))


def _has_lambda(tree: ast.AST) -> bool:
    return any(isinstance(n, ast.Lambda) for n in ast.walk(tree))


def _has_decorator(tree: ast.AST) -> bool:
    return any(
        isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.decorator_list
        for n in ast.walk(tree)
    )


def _has_recursion(tree: ast.AST) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            name = node.name
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id == name:
                    return True
    return False


CONSTRUCT_DETECTORS = {
    "dict": _has_dict,
    "list": _has_list,
    "for": _has_for,
    "while": _has_while,
    "try_except": _has_try_except,
    "class": _has_class,
    "inheritance": _has_inheritance,
    "generator": _has_generator,
    "lambda": _has_lambda,
    "decorator": _has_decorator,
    "recursion": _has_recursion,
}


@dataclass
class BossCheckResult:
    passed: bool
    syntax_error: Optional[str] = None
    functions_count: int = 0
    classes_count: int = 0
    lines_count: int = 0
    missing_requirements: List[str] = field(default_factory=list)
    forbidden_found: List[str] = field(default_factory=list)


class BossValidator:
    """Проверяет код против критериев босса (см. GAME_DESIGN.md за форматом criteria)."""

    def check(self, code: str, criteria: Dict) -> BossCheckResult:
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return BossCheckResult(passed=False, syntax_error=str(e))

        functions_count = _count_functions(tree)
        classes_count = _count_classes(tree)
        lines_count = len([l for l in code.split("\n") if l.strip()])

        missing = []
        if functions_count < criteria.get("min_functions", 0):
            missing.append(f"min_functions>={criteria['min_functions']}")
        if classes_count < criteria.get("min_classes", 0):
            missing.append(f"min_classes>={criteria['min_classes']}")
        if lines_count < criteria.get("min_lines", 0):
            missing.append(f"min_lines>={criteria['min_lines']}")

        for construct in criteria.get("requires_construct", []):
            detector = CONSTRUCT_DETECTORS.get(construct)
            if detector is not None and not detector(tree):
                missing.append(construct)

        forbidden_found = [
            construct for construct in criteria.get("forbidden_constructs", [])
            if CONSTRUCT_DETECTORS.get(construct, lambda t: False)(tree)
        ]

        return BossCheckResult(
            passed=not missing and not forbidden_found,
            functions_count=functions_count,
            classes_count=classes_count,
            lines_count=lines_count,
            missing_requirements=missing,
            forbidden_found=forbidden_found,
        )


def analyze_structure(code: str) -> Dict:
    """Структурный анализ кода для XP за 'написание кода', не привязанного к боссу."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {"functions": 0, "classes": 0, "lines": 0, "complexity": 1, "valid": False}

    functions = _count_functions(tree)
    classes = _count_classes(tree)
    lines = len([l for l in code.split("\n") if l.strip()])

    complexity = 1
    if functions >= 3:
        complexity += 1
    if classes >= 2:
        complexity += 1
    if _has_try_except(tree):
        complexity += 1
    if _has_generator(tree) or _has_decorator(tree):
        complexity += 1
    if _has_recursion(tree):
        complexity += 1
    complexity = min(5, complexity)

    return {"functions": functions, "classes": classes, "lines": lines, "complexity": complexity, "valid": True}
