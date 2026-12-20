"""Проверки деревьев, ключей кэша и совместного использования узлов."""

import unittest

from bin_tree import (
    gen_bin_tree_iterative,
    gen_bin_tree_iterative_memo,
    gen_bin_tree_recursive,
    gen_bin_tree_recursive_lru,
    gen_bin_tree_recursive_memo,
)
from memo import memoize

PERSISTENT = (gen_bin_tree_recursive_memo, gen_bin_tree_recursive_lru)
CACHED = (*PERSISTENT, gen_bin_tree_iterative_memo)
PLAIN = (gen_bin_tree_recursive, gen_bin_tree_iterative)
RULES = (lambda x: x + 1, lambda x: x - 1)


class TestMemoize(unittest.TestCase):
    """Проверить ключи, статистику и сохранение метаданных."""

    def test_keywords(self) -> None:
        """Не вычислять результат заново при перестановке ключевых аргументов."""
        calls = []

        @memoize
        def subtract(a: int, b: int) -> int:
            """Вычесть b из a."""
            calls.append((a, b))
            return a - b

        self.assertEqual(subtract(a=8, b=2), 6)
        self.assertEqual(subtract(b=2, a=8), 6)
        self.assertEqual(subtract(a=8, b=3), 5)
        self.assertEqual(calls, [(8, 2), (8, 3)])
        self.assertEqual(subtract.cache_info(), {"hits": 1, "misses": 2, "currsize": 2})
        self.assertEqual(subtract(10, b=2), 8)
        self.assertEqual(subtract(11, b=2), 9)
        subtract.cache_clear()
        self.assertEqual(subtract.cache_info(), {"hits": 0, "misses": 0, "currsize": 0})

    def test_metadata(self) -> None:
        """Сохранить имя и документацию исходной функции."""
        wrapped = memoize(gen_bin_tree_recursive)
        self.assertEqual(wrapped.__name__, gen_bin_tree_recursive.__name__)
        self.assertEqual(wrapped.__doc__, gen_bin_tree_recursive.__doc__)

    def test_argument_types(self) -> None:
        """Различать равные числа разных типов."""
        identity = memoize(lambda x: x)
        self.assertIs(type(identity(1)), int)
        self.assertIs(type(identity(1.0)), float)


class TestTrees(unittest.TestCase):
    """Сравнить содержимое деревьев и ссылки на узлы."""

    def tearDown(self) -> None:
        """Удалить в том числе изменённые деревья."""
        for build in PERSISTENT:
            build.cache_clear()

    def test_defaults(self) -> None:
        """Сверить все реализации с рекурсией варианта 7."""
        reference = gen_bin_tree_recursive(4, 7, lambda x: x * 3, lambda x: x - 4)
        for build in (*PLAIN, *CACHED):
            self.assertEqual(build(), reference)

    def test_parameters(self) -> None:
        """Проверить передачу правил и высоты по имени."""
        for h in (0, 1, 4, 6):
            expected = gen_bin_tree_recursive(h, 0, *RULES)
            for build in (*PLAIN, *CACHED):
                tree = build(root=0, height=h, right_leaf=RULES[1], left_leaf=RULES[0])
                self.assertEqual(tree, expected)

    def test_negative_height(self) -> None:
        """Отклонить отрицательную высоту."""
        for build in (*PLAIN, *CACHED):
            with self.assertRaises(ValueError):
                build(height=-1)

    def test_shared_nodes(self) -> None:
        """Проверить видимость изменения внутри дерева и между вызовами."""
        for build in (*PLAIN, *CACHED):
            with self.subTest(build=build.__name__):
                tree = build(2, 13, *RULES)
                first = tree["left"]["right"]
                second = tree["right"]["left"]
                self.assertEqual(first["value"], 13)
                self.assertEqual(first is second, build in CACHED)
                first["value"] = 99
                self.assertEqual(second["value"], 99 if build in CACHED else 13)
                again = build(2, 13, *RULES)
                self.assertEqual(again is tree, build in PERSISTENT)
                expected = 99 if build in PERSISTENT else 13
                self.assertEqual(again["left"]["right"]["value"], expected)

    def test_lambda_identity(self) -> None:
        """Измерить эффект новых объектов правил на верхний вызов."""
        build = gen_bin_tree_recursive_memo
        for _ in range(2):
            build(4, 13, *RULES)
        self.assertEqual(build.cache_info(), {"hits": 7, "misses": 15, "currsize": 15})
        build.cache_clear()
        for _ in range(2):
            build(4, 13, lambda x: x + 1, lambda x: x - 1)
        self.assertEqual(build.cache_info(), {"hits": 12, "misses": 30, "currsize": 30})

    def test_outer_wrapper(self) -> None:
        """Показать, что внешняя обёртка видит только вызов корня."""
        wrapped = memoize(gen_bin_tree_recursive)
        wrapped(4, 13, *RULES)
        self.assertEqual(wrapped.cache_info(), {"hits": 0, "misses": 1, "currsize": 1})
