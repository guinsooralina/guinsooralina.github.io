"""Пять способов построения бинарного дерева для варианта 7."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from functools import lru_cache
from typing import Protocol, TypedDict

from memo import memoize

Number = int | float
Rule = Callable[[Number], Number]


class TreeNode(TypedDict):
    """Узел с числом и двумя поддеревьями. У листа оба потомка равны None."""

    value: Number
    left: TreeNode | None
    right: TreeNode | None


Builder = Callable[[int, Number, Rule, Rule], TreeNode]


def _check(height: int) -> None:
    if not isinstance(height, int):
        raise TypeError("Высота должна быть целым числом")
    if height < 0:
        raise ValueError("Высота не может быть отрицательной")


def _leaf(value: Number) -> TreeNode:
    return {"value": value, "left": None, "right": None}


def _branch(
    build: Builder, height: int, root: Number, left_leaf: Rule, right_leaf: Rule
) -> TreeNode:
    _check(height)
    if height == 0:
        return _leaf(root)
    return {
        "value": root,
        "left": build(height - 1, left_leaf(root), left_leaf, right_leaf),
        "right": build(height - 1, right_leaf(root), left_leaf, right_leaf),
    }


def gen_bin_tree_recursive(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Вернуть дерево из словарей без кэша, применяя правила к каждому узлу.

    Корень root находится на глубине 0. Высота height измеряется в рёбрах.
    Отрицательная высота вызывает ValueError.
    """
    return _branch(gen_bin_tree_recursive, height, root, left_leaf, right_leaf)


@memoize
def gen_bin_tree_recursive_memo(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Вернуть дерево словарей для заданной высоты, корня и правил.

    Поддеревья сохраняются между вызовами до cache_clear().
    Отрицательная высота вызывает ValueError.
    """
    return _branch(gen_bin_tree_recursive_memo, height, root, left_leaf, right_leaf)


class LruBuilder(Protocol):
    """Генератор дерева с доступом к статистике LRU."""

    def __call__(
        self,
        height: int = ...,
        root: Number = ...,
        left_leaf: Rule = ...,
        right_leaf: Rule = ...,
    ) -> TreeNode:
        """Построить дерево с заданными параметрами."""
        ...

    def cache_clear(self) -> None:
        """Очистить кэш."""
        ...

    def cache_info(self) -> tuple[int, int, int | None, int]:
        """Вернуть статистику стандартного кэша."""
        ...


def make_lru(maxsize: int | None) -> LruBuilder:
    """Создать рекурсивный генератор с отдельным LRU-кэшем ёмкости maxsize."""

    @lru_cache(maxsize=maxsize, typed=True)
    def gen_bin_tree_recursive_lru(
        height: int = 4,
        root: Number = 7,
        left_leaf: Rule = lambda x: x * 3,
        right_leaf: Rule = lambda x: x - 4,
    ) -> TreeNode:
        """Вернуть дерево словарей для заданной высоты, корня и правил.

        Кэш сохраняется между вызовами. Для отрицательной высоты
        возникает ValueError.
        """
        return _branch(gen_bin_tree_recursive_lru, height, root, left_leaf, right_leaf)

    return gen_bin_tree_recursive_lru


gen_bin_tree_recursive_lru = make_lru(None)


def gen_bin_tree_iterative(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Построить дерево словарей от root по уровням без кэша.

    Правила задают потомков до глубины height. При height < 0
    возникает ValueError.
    """
    _check(height)
    tree = _leaf(root)
    pending = deque([(tree, height)])
    while pending:
        node, remaining = pending.popleft()
        if remaining:
            left = _leaf(left_leaf(node["value"]))
            right = _leaf(right_leaf(node["value"]))
            node["left"], node["right"] = left, right
            pending.append((left, remaining - 1))
            pending.append((right, remaining - 1))
    return tree


def gen_bin_tree_iterative_memo(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Построить дерево словарей от root по правилам до глубины height.

    Словарь узлов действует только в этом вызове. Каждая новая пара
    значения и высоты ставится в очередь один раз. Тип числа учитывается
    отдельно. При отрицательной высоте возникает ValueError.
    """
    _check(height)
    tree = _leaf(root)
    nodes = {(type(root), root, height): tree}
    pending = deque([(tree, height)])

    def child(value: Number, remaining: int) -> TreeNode:
        key = (type(value), value, remaining)
        if key not in nodes:
            nodes[key] = _leaf(value)
            pending.append((nodes[key], remaining))
        return nodes[key]

    while pending:
        node, remaining = pending.popleft()
        if remaining:
            node["left"] = child(left_leaf(node["value"]), remaining - 1)
            node["right"] = child(right_leaf(node["value"]), remaining - 1)
    return tree
