"""Мета-тест: клієнтський код не порівнює type(x) з типами."""
import ast
from pathlib import Path

import pytest

FOLDER = Path(__file__).parent
MODULES = sorted(
    p.name for p in FOLDER.glob("*.py")
    if not p.name.startswith("test_") and p.name != "validators.py"
)


def compares_type(source):
    """Чи є в коді порівняння, де один з операндів — виклик type(...)."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Compare):
            operands = [node.left, *node.comparators]
            if any(_is_type_call(operand) for operand in operands):
                return True
    return False


def _is_type_call(node):
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id == "type")


@pytest.mark.parametrize("module", MODULES)
def test_module_has_no_type_comparisons(module):
    source = (FOLDER / module).read_text(encoding="utf-8")
    assert not compares_type(source)


def test_the_checker_itself_detects_type_comparisons():
    assert compares_type("if type(x) == int:\n    pass")
    assert compares_type("ok = int is type(x)")
    assert not compares_type("if isinstance(x, int):\n    pass")


def test_all_task_modules_are_checked():
    assert len(MODULES) >= 12
