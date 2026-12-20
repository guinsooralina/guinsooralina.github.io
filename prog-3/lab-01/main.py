"""Лабораторная работа 1. Сумма двух."""


def add(nums: list[int], target: int) -> list[int]:
    """Вернуть индексы двух чисел с суммой target или пустой список."""
    seen: dict[int, int] = {}
    for index, number in enumerate(nums):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index

    return []
