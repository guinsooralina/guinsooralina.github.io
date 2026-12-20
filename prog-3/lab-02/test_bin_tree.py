"""Проверки рекурсивного построения дерева и форматов хранения."""

import unittest

from bin_tree import Node, TreeNode, gen_bin_tree, to_compact_tree, to_named_tree


def tree_height(tree: TreeNode) -> int:
    """Измерить высоту дерева в рёбрах."""
    left, right = tree["left_leaf"], tree["right_leaf"]
    if left is None and right is None:
        return 0
    if left is None or right is None:
        raise ValueError("У внутреннего узла должно быть два потомка")
    return 1 + max(tree_height(left), tree_height(right))


class TestBinTree(unittest.TestCase):
    """Проверить структуру дерева и вычисление потомков."""

    def test_zero_height_and_root(self) -> None:
        """Сохранить нулевой корень и не вычислять потомков листа."""
        tree = gen_bin_tree(0, 0, lambda x: 1 / x, lambda x: 1 / x)
        self.assertEqual(tree, {"value": 0, "left_leaf": None, "right_leaf": None})

    def test_negative_height(self) -> None:
        """Отклонить отрицательную высоту."""
        with self.assertRaises(ValueError):
            gen_bin_tree(height=-1)

    def test_two_levels(self) -> None:
        """Применить переданные правила к каждому поддереву."""
        tree = gen_bin_tree(2, 5, lambda x: x + 1, lambda x: x**2)
        expected = {
            "5": [
                {"6": [{"7": []}, {"36": []}]},
                {"25": [{"26": []}, {"625": []}]},
            ]
        }
        self.assertEqual(to_compact_tree(tree), expected)

    def test_fraction(self) -> None:
        """Сохранить дробное значение узла без округления."""
        tree = gen_bin_tree(1, 5, lambda x: x / 2, lambda x: x + 1)
        self.assertEqual(to_compact_tree(tree), {"5": [{"2.5": []}, {"6": []}]})

    def test_named_tree(self) -> None:
        """Проверить порядок и значения полей именованного кортежа."""
        tree = gen_bin_tree(1, 10, lambda x: x * 2, lambda x: x + 3)
        expected = Node("10", Node("20", None, None), Node("13", None, None))
        self.assertEqual(to_named_tree(to_compact_tree(tree)), expected)

    def test_named_leaf(self) -> None:
        """Представить лист кортежем без потомков."""
        self.assertEqual(to_named_tree({"7": []}), Node("7", None, None))

    def test_variant_seven(self) -> None:
        """Проверить высоту, корень и первый уровень варианта 7."""
        tree = gen_bin_tree()
        self.assertEqual(tree_height(tree), 4)
        self.assertEqual(tree["value"], 7)
        left, right = tree["left_leaf"], tree["right_leaf"]
        if left is None or right is None:
            self.fail("Ожидались два потомка корня")
        self.assertEqual(left["value"], 21)
        self.assertEqual(right["value"], 3)

    def test_override_left(self) -> None:
        """Заменить левое правило с сохранением правого."""
        tree = gen_bin_tree(height=1, left_leaf=lambda x: x + 100)
        self.assertEqual(to_compact_tree(tree), {"7": [{"107": []}, {"3": []}]})

    def test_override_right(self) -> None:
        """Заменить правое правило с сохранением левого."""
        tree = gen_bin_tree(height=1, right_leaf=lambda x: x - 100)
        self.assertEqual(to_compact_tree(tree), {"7": [{"21": []}, {"-93": []}]})
