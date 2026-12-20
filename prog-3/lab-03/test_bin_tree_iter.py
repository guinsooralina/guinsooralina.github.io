"""Тесты построения бинарного дерева без рекурсии."""

import unittest
from unittest.mock import Mock

from bin_tree_iter import Number, TreeNode, gen_bin_tree


def _leaf(value: Number) -> TreeNode:
    """Описать ожидаемый лист дерева."""
    return {"value": value, "left_leaf": None, "right_leaf": None}


class TestBinTree(unittest.TestCase):
    """Проверить структуру дерева и независимую замену параметров."""

    def test_zero_height_and_root(self) -> None:
        """Не вызывать правила для единственного узла."""
        rule = Mock()
        self.assertEqual(gen_bin_tree(0, 0, rule, rule), _leaf(0))
        rule.assert_not_called()

    def test_negative_height(self) -> None:
        """Отклонить отрицательную высоту."""
        with self.assertRaises(ValueError):
            gen_bin_tree(height=-1)

    def test_two_levels(self) -> None:
        """Сравнить обе ветви с примером из Colab."""
        tree = gen_bin_tree(2, 5, lambda x: x + 1, lambda x: x**2)
        expected = {
            "value": 5,
            "left_leaf": {"value": 6, "left_leaf": _leaf(7), "right_leaf": _leaf(36)},
            "right_leaf": {
                "value": 25,
                "left_leaf": _leaf(26),
                "right_leaf": _leaf(625),
            },
        }
        self.assertEqual(tree, expected)

    def test_defaults(self) -> None:
        """Проверить все узлы и глубину каждого листа варианта 7."""
        level = [(gen_bin_tree(), 7)]
        for _ in range(4):
            next_level: list[tuple[TreeNode, Number]] = []
            for node, value in level:
                self.assertEqual(node["value"], value)
                left, right = node["left_leaf"], node["right_leaf"]
                if left is None or right is None:
                    self.fail("Ветвь закончилась раньше четвёртого уровня")
                next_level.extend([(left, value * 3), (right, value - 4)])
            level = next_level
        self.assertEqual(len(level), 16)
        for node, value in level:
            self.assertEqual(node, _leaf(value))

    def test_override_left(self) -> None:
        """Заменить только левое правило."""
        tree = gen_bin_tree(height=1, left_leaf=lambda x: x + 100)
        self.assertEqual(tree["left_leaf"], _leaf(107))
        self.assertEqual(tree["right_leaf"], _leaf(3))

    def test_override_right(self) -> None:
        """Заменить только правое правило."""
        tree = gen_bin_tree(height=1, right_leaf=lambda x: x - 100)
        self.assertEqual(tree["left_leaf"], _leaf(21))
        self.assertEqual(tree["right_leaf"], _leaf(-93))

    def test_fraction(self) -> None:
        """Сохранить дробное значение потомка."""
        tree = gen_bin_tree(1, 5, lambda x: x / 2, lambda x: x + 1)
        self.assertEqual(tree["left_leaf"], _leaf(2.5))
        self.assertEqual(tree["right_leaf"], _leaf(6))
