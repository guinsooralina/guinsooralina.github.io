"""Получение курсов валют из ежедневной сводки ЦБ через HTTP."""

import sys
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

import requests

DEFAULT_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
REQUEST_TIMEOUT = 5
P = ParamSpec("P")
T = TypeVar("T")


class RatesDataError(Exception):
    """В ответе отсутствуют данные о курсах."""


class CurrencyNotFoundError(Exception):
    """Запрошенного кода валюты нет в сводке."""


def write_error(message: str) -> None:
    """Записать одну ошибку в стандартный поток вывода."""
    print(f"ERROR: {message}", file=sys.stdout)


def log_errors(
    write_message: Callable[[str], None],
) -> Callable[[Callable[P, T]], Callable[P, T | None]]:
    """Записать ожидаемую ошибку через write_message и вернуть None."""

    def decorate(func: Callable[P, T]) -> Callable[P, T | None]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T | None:
            try:
                return func(*args, **kwargs)
            except requests.exceptions.RequestException as exc:
                write_message(f"Ошибка запроса: {exc}")
            except (RatesDataError, CurrencyNotFoundError) as exc:
                write_message(str(exc))
            return None

        return wrapper

    return decorate


@log_errors(write_error)
def get_currencies(
    currency_codes: list[str], url: str = DEFAULT_URL
) -> dict[str, int | float] | None:
    """Вернуть курсы по кодам валют из JSON-сводки по адресу url.

    Для каждого кода из currency_codes берётся Value за указанный в API
    номинал. При ошибке запроса или данных вернуть None без частичных
    результатов.
    """
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    data = response.json()
    rates = data.get("Valute") if isinstance(data, dict) else None
    if not isinstance(rates, dict) or not rates:
        raise RatesDataError("В ответе нет курсов валют")

    result = {}
    for code in currency_codes:
        if code not in rates:
            raise CurrencyNotFoundError(f"Валюта {code} не найдена")
        entry = rates[code]
        if not isinstance(entry, dict) or "Value" not in entry:
            raise RatesDataError(f"Отсутствует курс валюты {code}")
        result[code] = entry["Value"]
    return result
