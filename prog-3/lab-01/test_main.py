"""Тесты для лабораторной работы «Сумма двух»."""

import unittest

from main import add


class TestAdd(unittest.TestCase):
    """Проверить поиск пары индексов."""

    def test_examples(self):
        """Проверить все три примера из задания."""
        cases = [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([3, 3], 6, [0, 1]),
        ]
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(sorted(add(nums, target)), expected)

    def test_negative_number(self):
        """Найти пару с отрицательным числом и нулевой суммой."""
        self.assertEqual(sorted(add([-4, 0, 4], 0)), [0, 2])

    def test_no_pair(self):
        """Исключить повторное использование одного индекса."""
        for nums in ([], [3], [1, 3, 7]):
            with self.subTest(nums=nums):
                self.assertEqual(add(nums, 6), [])


if __name__ == "__main__":
    unittest.main()
