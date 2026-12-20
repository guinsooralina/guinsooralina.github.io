"""Получение курсов валют из ежедневной сводки ЦБ через HTTP."""

import sys

import requests

DEFAULT_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
REQUEST_TIMEOUT = 5


class RatesDataError(Exception):
    """В ответе отсутствуют данные о курсах."""


class CurrencyNotFoundError(Exception):
    """Запрошенного кода валюты нет в сводке."""


def write_error(message: str) -> None:
    """Записать одну ошибку в стандартный поток вывода."""
    print(f"ERROR: {message}", file=sys.stdout)


def get_currencies(
    currency_codes: list[str], url: str = DEFAULT_URL
) -> dict[str, int | float] | None:
    """Вернуть курсы по кодам валют из JSON-сводки по адресу url.

    Для каждого кода из currency_codes берётся Value за указанный в API
    номинал. При ошибке запроса или данных вернуть None без частичных
    результатов.
    """
    try:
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
    except requests.exceptions.RequestException as exc:
        write_error(f"Ошибка запроса: {exc}")
    except (RatesDataError, CurrencyNotFoundError) as exc:
        write_error(str(exc))
    return None
