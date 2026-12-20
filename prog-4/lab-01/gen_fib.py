"""Генератор, сопрограмма и два способа отбора чисел Фибоначчи."""

from collections.abc import Generator, Iterable, Iterator
from itertools import islice
from math import isqrt
from typing import Self


def fib_elem_gen() -> Iterator[int]:
    """Выдавать числа ряда Фибоначчи начиная с 0 и 1."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def my_genn() -> Generator[list[int], int, None]:
    """Вернуть подготовленную сопрограмму для запросов первых n чисел.

    Каждый send(n) выдаёт независимый список. Отрицательная длина
    вызывает ValueError, нецелая — TypeError.
    """

    def receive() -> Generator[list[int], int, None]:
        count = yield []
        while True:
            if type(count) is not int:
                raise TypeError("Длина должна быть целым числом")
            if count < 0:
                raise ValueError("Длина не может быть отрицательной")
            count = yield list(islice(fib_elem_gen(), count))

    coroutine = receive()
    next(coroutine)
    return coroutine


def is_fibonacci(value: int) -> bool:
    """Проверить принадлежность ряду по критерию полного квадрата."""
    if value < 0:
        return False
    square = 5 * value * value
    return any(n >= 0 and isqrt(n) ** 2 == n for n in (square + 4, square - 4))


class FibonacchiLst:
    """Лениво отбирать подходящие элементы, сохраняя порядок и повторы."""

    def __init__(self, values: Iterable[int]) -> None:
        """Получить итератор исходных чисел."""
        self._values = iter(values)

    def __iter__(self) -> Self:
        """Вернуть текущий итератор."""
        return self

    def __next__(self) -> int:
        """Найти очередное число ряда или завершить обход."""
        for value in self._values:
            if is_fibonacci(value):
                return value
        raise StopIteration


class FibonacciSequence:
    """Предоставить повторно обходимую последовательность через индексы."""

    def __init__(self, values: Iterable[int]) -> None:
        """Сохранить отфильтрованные числа."""
        self._items = [x for x in values if is_fibonacci(x)]

    def __getitem__(self, index: int) -> int:
        """Вернуть элемент или вызвать IndexError на границе."""
        return self._items[index]
