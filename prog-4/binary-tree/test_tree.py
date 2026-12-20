"""Сопоставление двух способов построения дерева для варианта 7."""

import unittest

from iterative import gen_bin_tree as iterative
from recursive import gen_bin_tree as recursive
from recursive import to_compact_tree, to_named_tree


class TestTrees(unittest.TestCase):
    """Проверить оба алгоритма на одинаковых входах."""

    def test_defaults(self) -> None:
        """Сверить все уровни с формулами варианта 7."""
        tree = recursive()
        self.assertEqual(tree, iterative())
        level = [(tree, 7)]
        for _ in range(4):
            children = []
            for node, expected in level:
                self.assertEqual(node["value"], expected)
                children.extend(
                    [
                        (node["left_leaf"], expected * 3),
                        (node["right_leaf"], expected - 4),
                    ]
                )
            level = children
        self.assertEqual(len(level), 16)
        for node, expected in level:
            self.assertEqual(
                node, {"value": expected, "left_leaf": None, "right_leaf": None}
            )

    def test_rules(self) -> None:
        """Сравнить параметры пользователя и именованный кортеж."""
        for build in (recursive, iterative):
            tree = build(2, 0, lambda x: x + 1, lambda x: x - 1)
            named = to_named_tree(to_compact_tree(tree))
            self.assertEqual((named.left.value, named.right.value), ("1", "-1"))
            self.assertEqual(named.left.right.value, "0")
            self.assertIsNot(
                tree["left_leaf"]["right_leaf"], tree["right_leaf"]["left_leaf"]
            )

    def test_boundary(self) -> None:
        """Проверить один узел и недопустимую высоту."""
        for build in (recursive, iterative):
            self.assertEqual(
                build(height=0, root=0),
                {"value": 0, "left_leaf": None, "right_leaf": None},
            )
            with self.assertRaises(ValueError):
                build(-1)
