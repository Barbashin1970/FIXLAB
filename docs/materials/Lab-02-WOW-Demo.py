"""Демонстрационные реализации, не ответы реально запущенной LLM.
Цель: один успешный пример не доказывает выполнение спецификации.
Студент может отдельно заменить raw_packs результатом локальной модели
в изолированной учебной среде и прогнать тот же независимый набор.
"""
from typing import Any

def raw_packs(items, per_pack):
    return items // per_pack

def packs(items, per_pack):
    if type(items) is not int or type(per_pack) is not int:
        raise ValueError("integer inputs required")
    if items < 0 or per_pack <= 0:
        raise ValueError("invalid input")
    return (items + per_pack - 1) // per_pack

# Эталоны зафиксированы отдельно от реализации.
CASES = [
    ("Ровное деление", 24, 12, 2),
    ("Остаток", 25, 12, 3),
    ("Пустая партия", 0, 12, 0),
    ("Отрицательное количество", -1, 12, "ValueError"),
    ("Нулевая вместимость", 10, 0, "ValueError"),
    ("Логическое значение", True, 12, "ValueError"),
]

def evaluate(fn):
    rows = []
    for label, items, capacity, expected in CASES:
        try:
            actual: Any = fn(items, capacity)
        except Exception as exc:
            actual = type(exc).__name__
        rows.append((label, items, capacity, expected, actual,
                     type(actual) is type(expected) and actual == expected))
    return rows

def show(label, fn):
    results = evaluate(fn)
    print(label)
    print(f"{'Случай':30} {'Ожидание':15} {'Факт':18} Итог")
    for name, items, cap, exp, act, ok in results:
        print(f"{name:30} {str(exp):15} {str(act):18} {'PASS' if ok else 'FAIL'}")
    passed = sum(r[-1] for r in results)
    print(f"{passed}/{len(results)}; {'SUCCESS в пределах набора' if passed == len(results) else 'FAILED'}\n")
    return passed

if __name__ == "__main__":
    print("Учебный пример; код намеренно подготовлен преподавателем, LLM не запускалась.\n")
    assert show("СЫРОЙ ВАРИАНТ", raw_packs) == 2
    assert show("ПРОВЕРЕННЫЙ ВАРИАНТ", packs) == 6
