"""Тесты ряда Фибоначчи."""

import unittest

from gen_fib import FibonacchiLst, FibonacciSequence, my_genn


class TestFibonacci(unittest.TestCase):
    """Сверить оба обхода и последовательные запросы сопрограммы."""

    def test_send(self) -> None:
        """Повторно запрашивать список у одной сопрограммы."""
        gen = my_genn()
        for n in (3, 5, 8, 0, 1, 2):
            self.assertEqual(gen.send(n), [0, 1, 1, 2, 3, 5, 8, 13][:n])

    def test_invalid(self) -> None:
        """Отклонить недопустимые длины."""
        with self.assertRaises(ValueError):
            my_genn().send(-1)
        with self.assertRaises(TypeError):
            my_genn().send(1.5)

    def test_filter(self) -> None:
        """Проверить порядок, кратность, ноль и пустой ввод."""
        for source, expected in [
            ([], []),
            ([0], [0]),
            ([0, 1], [0, 1]),
            ([1, 1], [1, 1]),
            ([*range(10), 1], [0, 1, 2, 3, 5, 8, 1]),
            ([13, -1, 4, 8, 13], [13, 8, 13]),
        ]:
            for cls in (FibonacchiLst, FibonacciSequence):
                self.assertEqual(list(cls(source)), expected)

    def test_exhaustion(self) -> None:
        """Проверить различия протоколов при повторном обходе."""
        iterator = FibonacchiLst([1])
        self.assertIs(iter(iterator), iterator)
        self.assertEqual(next(iterator), 1)
        with self.assertRaises(StopIteration):
            next(iterator)
        seq = FibonacciSequence([1])
        self.assertEqual(list(seq), list(seq))
        with self.assertRaises(IndexError):
            _ = seq[1]
