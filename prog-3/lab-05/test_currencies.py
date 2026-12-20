"""Проверки получения курсов и вывода ошибок без обращения к сети."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import Mock, patch

import requests

from currencies import DEFAULT_URL, console_logging, get_currencies


class ResponseStub:
    """Предоставить фиксированный ответ успешного HTTP-запроса."""

    def __init__(self, data: object) -> None:
        """Сохранить данные для метода json."""
        self.data = data

    def raise_for_status(self) -> None:
        """Имитировать успешную проверку статуса HTTP."""

    def json(self) -> object:
        """Вернуть подготовленные данные."""
        return self.data


class TestCurrencies(unittest.TestCase):
    """Проверить результат, параметры запроса и сообщения в stdout."""

    def setUp(self) -> None:
        """Подменить запрос и перехватить вывод до конца теста."""
        self.output = StringIO()
        self.enterContext(redirect_stdout(self.output))
        self.enterContext(console_logging())
        self.get = self.enterContext(patch("currencies.requests.get"))

    def test_success(self) -> None:
        """Вернуть только запрошенные курсы без деления на номинал."""
        self.get.return_value = ResponseStub(
            {
                "Valute": {
                    "USD": {"Value": 90.5},
                    "EUR": {"Value": 99.25},
                    "JPY": {"Nominal": 100, "Value": 60},
                    "GBP": {"Value": 120},
                }
            }
        )
        url = "https://example.org/rates"
        result = get_currencies(["USD", "EUR", "JPY"], url=url)
        self.assertEqual(result, {"USD": 90.5, "EUR": 99.25, "JPY": 60})
        self.get.assert_called_once_with(url, timeout=5)
        self.assertEqual(self.output.getvalue(), "")

    def test_no_rates(self) -> None:
        """Распознать отсутствие сводки."""
        self.get.return_value = ResponseStub({})
        self.assertIsNone(get_currencies(["USD"]))
        self.get.assert_called_once_with(DEFAULT_URL, timeout=5)
        self.assertEqual(self.output.getvalue(), "ERROR: В ответе нет курсов валют\n")

    def test_unknown_code(self) -> None:
        """Не возвращать частичный результат при неизвестном коде."""
        self.get.return_value = ResponseStub({"Valute": {"USD": {"Value": 90.5}}})
        self.assertIsNone(get_currencies(["USD", "XYZ"]))
        self.assertEqual(self.output.getvalue(), "ERROR: Валюта XYZ не найдена\n")

    def test_http_error(self) -> None:
        """Остановить обработку до разбора JSON при ошибке статуса."""
        response = Mock(spec=["raise_for_status", "json"])
        response.raise_for_status.side_effect = requests.exceptions.HTTPError("503")
        self.get.return_value = response
        self.assertIsNone(get_currencies(["USD"]))
        response.raise_for_status.assert_called_once_with()
        response.json.assert_not_called()
        self.assertEqual(self.output.getvalue(), "ERROR: Ошибка запроса: 503\n")

    def test_invalid_value(self) -> None:
        """Отклонить строки, логические значения и null."""
        for value in ("90.5", True, False, None):
            with self.subTest(value=value):
                self.get.return_value = ResponseStub(
                    {"Valute": {"USD": {"Value": value}}}
                )
                self.assertIsNone(get_currencies(["USD"]))
                self.assertEqual(
                    self.output.getvalue(), "ERROR: Курс USD должен быть числом\n"
                )
                self.output.seek(0)
                self.output.truncate()

    def test_missing_value(self) -> None:
        """Отклонить запись без поля Value."""
        self.get.return_value = ResponseStub({"Valute": {"USD": {}}})
        self.assertIsNone(get_currencies(["USD"]))
        self.assertEqual(self.output.getvalue(), "ERROR: Отсутствует курс валюты USD\n")

    def test_timeout(self) -> None:
        """Записать причину сбоя соединения."""
        self.get.side_effect = requests.exceptions.Timeout("тайм-аут")
        self.assertIsNone(get_currencies(["USD"]))
        self.assertEqual(self.output.getvalue(), "ERROR: Ошибка запроса: тайм-аут\n")

    def test_invalid_json(self) -> None:
        """Обработать ошибку декодирования JSON из requests."""
        self.get.return_value.json.side_effect = requests.exceptions.JSONDecodeError(
            "Ошибка JSON", "?", 0
        )
        self.assertIsNone(get_currencies(["USD"]))
        self.assertEqual(len(self.output.getvalue().splitlines()), 1)
        self.assertIn("ERROR: Ошибка запроса: Ошибка JSON", self.output.getvalue())

    def test_unexpected_error(self) -> None:
        """Не скрывать непредусмотренную ошибку программы."""
        self.get.side_effect = RuntimeError("ошибка программы")
        with self.assertRaises(RuntimeError):
            get_currencies(["USD"])
        self.assertEqual(self.output.getvalue(), "")

    def test_metadata(self) -> None:
        """Сохранить имя и документацию исходной функции."""
        self.assertEqual(get_currencies.__name__, "get_currencies")
        self.assertTrue(get_currencies.__doc__)
