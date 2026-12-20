"""Мемоизация функций с хешируемыми аргументами."""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, Protocol, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")
T_co = TypeVar("T_co", covariant=True)


class Cached(Protocol[P, T_co]):
    """Интерфейс функции со статистикой и сбросом кэша."""

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> T_co:
        """Вернуть результат вызова."""
        ...

    def cache_clear(self) -> None:
        """Сбросить записи и статистику."""
        ...

    def cache_info(self) -> dict[str, int]:
        """Вернуть снимок статистики."""
        ...


def memoize(func: Callable[P, R]) -> Cached[P, R]:
    """Сохранять результаты func между вызовами до cache_clear().

    Ключ учитывает типы аргументов и имена параметров. Порядок
    именованных аргументов не важен. Результат возвращается без копии.
    """
    cache: dict[tuple, R] = {}
    hits = misses = 0

    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        nonlocal hits, misses
        key = (
            args,
            tuple(map(type, args)),
            tuple(sorted((k, type(v), v) for k, v in kwargs.items())),
        )
        if key in cache:
            hits += 1
            return cache[key]
        misses += 1
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    def cache_clear() -> None:
        nonlocal hits, misses
        cache.clear()
        hits = misses = 0

    def cache_info() -> dict[str, int]:
        return {"hits": hits, "misses": misses, "currsize": len(cache)}

    cached = cast(Cached[P, R], wrapper)
    cached.cache_clear = cache_clear
    cached.cache_info = cache_info
    return cached
