"""Построение бинарного дерева в ширину без рекурсии."""

from collections import deque
from collections.abc import Callable
from typing import TypedDict

Number = int | float
Rule = Callable[[Number], Number]


class TreeNode(TypedDict):
    """Узел дерева с числом и двумя ссылками на потомков."""

    value: Number
    left_leaf: "TreeNode | None"
    right_leaf: "TreeNode | None"


def _leaf(value: Number) -> TreeNode:
    """Создать отдельный узел без потомков."""
    return {"value": value, "left_leaf": None, "right_leaf": None}


def gen_bin_tree(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Построить полное бинарное дерево с помощью очереди.

    Высота height измеряется в рёбрах от корня до листа. При высоте
    ноль результат содержит только корень со значением root.
    Правила left_leaf и right_leaf получают число текущего узла
    и возвращают числа для левого и правого потомков соответственно.

    Вариант 7 задаёт высоту 4, корень 7 и правила x * 3 и x - 4.
    Любой параметр можно заменить независимо от остальных.
    В словаре каждого узла value хранит число, а left_leaf и right_leaf
    содержат поддеревья или None у листа.

    Если высота нецелая, возникает TypeError, если отрицательная — ValueError.

    >>> gen_bin_tree(height=0)
    {'value': 7, 'left_leaf': None, 'right_leaf': None}
    """
    if not isinstance(height, int):
        raise TypeError("Высота должна быть целым числом")
    if height < 0:
        raise ValueError("Высота не может быть отрицательной")

    tree = _leaf(root)
    pending = deque([(tree, 0)])
    while pending:
        node, depth = pending.popleft()
        if depth == height:
            continue

        left = _leaf(left_leaf(node["value"]))
        right = _leaf(right_leaf(node["value"]))
        node["left_leaf"] = left
        node["right_leaf"] = right
        pending.append((left, depth + 1))
        pending.append((right, depth + 1))

    return tree
