"""Построение полного бинарного дерева и преобразование его узлов."""

from collections import namedtuple
from collections.abc import Callable
from typing import TypedDict

Number = int | float
Rule = Callable[[Number], Number]
CompactTree = dict[str, list["CompactTree"]]
Node = namedtuple("Node", ["value", "left", "right"])
Node.__doc__ = "Неизменяемый узел со строковым значением и двумя потомками."


class TreeNode(TypedDict):
    """Хранить число и ссылки на левое и правое поддеревья."""

    value: Number
    left_leaf: "TreeNode | None"
    right_leaf: "TreeNode | None"


def gen_bin_tree(
    height: int = 4,
    root: Number = 7,
    left_leaf: Rule = lambda x: x * 3,
    right_leaf: Rule = lambda x: x - 4,
) -> TreeNode:
    """Построить дерево заданной высоты с числом root в корне.

    Высота равна числу рёбер от корня до листа. При отрицательной
    высоте возникает ValueError. Каждое правило получает значение
    текущего узла и возвращает число для соответствующего потомка.
    Узел хранит число в value и поддеревья в left_leaf и right_leaf.
    У листа оба поддерева равны None.

    Вариант 7 по умолчанию задаёт высоту 4 и корень 7. Левый потомок
    равен утроенному значению узла, правый на 4 меньше значения узла.

    >>> gen_bin_tree(0, 0)
    {'value': 0, 'left_leaf': None, 'right_leaf': None}
    """
    if not isinstance(height, int):
        raise TypeError("Высота должна быть целым числом")
    if height < 0:
        raise ValueError("Высота не может быть отрицательной")

    node: TreeNode = {"value": root, "left_leaf": None, "right_leaf": None}
    if height == 0:
        return node

    node["left_leaf"] = gen_bin_tree(
        height - 1, left_leaf(root), left_leaf, right_leaf
    )
    node["right_leaf"] = gen_bin_tree(
        height - 1, right_leaf(root), left_leaf, right_leaf
    )
    return node


def to_compact_tree(tree: TreeNode) -> CompactTree:
    """Вернуть словарь из примера Colab с левым потомком перед правым.

    >>> to_compact_tree(gen_bin_tree(1, 5, lambda x: x + 1, lambda x: x**2))
    {'5': [{'6': []}, {'25': []}]}
    """
    children = [
        to_compact_tree(child)
        for child in (tree["left_leaf"], tree["right_leaf"])
        if child is not None
    ]
    return {str(tree["value"]): children}


def to_named_tree(tree: CompactTree) -> Node:
    """Преобразовать дерево из формата Colab в именованные кортежи."""
    ((value, children),) = tree.items()
    if not children:
        return Node(value, None, None)
    left, right = children
    return Node(value, to_named_tree(left), to_named_tree(right))
