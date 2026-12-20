"""Проверка получения и сохранения курсов без сети."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml
from main import CsvDecorator, CurrencySource, JsonDecorator, YamlDecorator


class TestFormats(unittest.TestCase):
    """Проверить представления и файлы на фиксированном ответе."""

    def setUp(self) -> None:
        """Создать источник, ответ и временную папку."""
        self.folder = Path(self.enterContext(TemporaryDirectory()))
        self.get = self.enterContext(patch("main.requests.get"))
        self.get.return_value.json.return_value = {
            "Valute": {"USD": {"Value": 91.5}, "EUR": {"Value": 99}}
        }
        self.source = CurrencySource(["USD", "EUR"])
        self.expected = {"USD": 91.5, "EUR": 99}

    def test_source(self) -> None:
        """Сверить словарь и проверку статуса."""
        self.assertEqual(self.source.operation(), self.expected)
        self.get.return_value.raise_for_status.assert_called_once()

    def test_missing(self) -> None:
        """Не подменять отсутствующую валюту нулём."""
        with self.assertRaises(KeyError):
            CurrencySource(["XYZ"]).operation()

    def test_json(self) -> None:
        """Проверить обратимость JSON."""
        self.assertEqual(
            json.loads(JsonDecorator(self.source).operation()), self.expected
        )

    def test_json_file(self) -> None:
        """Прочитать файл JSON."""
        path = JsonDecorator(self.source).save(self.folder / "rates.json")
        self.assertEqual(json.loads(path.read_text()), self.expected)

    def test_yaml(self) -> None:
        """Проверить вложенное декорирование."""
        self.assertEqual(
            yaml.safe_load(YamlDecorator(JsonDecorator(self.source)).operation()),
            self.expected,
        )
        self.get.assert_called_once()

    def test_yaml_file(self) -> None:
        """Прочитать файл YAML."""
        path = YamlDecorator(self.source).save(self.folder / "rates.yaml")
        self.assertEqual(yaml.safe_load(path.read_text()), self.expected)

    def test_csv(self) -> None:
        """Сверить строки и порядок кодов."""
        self.assertEqual(
            CsvDecorator(self.source).operation(), "code,value\nUSD,91.5\nEUR,99\n"
        )

    def test_csv_file(self) -> None:
        """Проверить разделители строк в файле."""
        path = CsvDecorator(self.source).save(self.folder / "rates.csv")
        self.assertEqual(path.read_bytes(), b"code,value\nUSD,91.5\nEUR,99\n")
