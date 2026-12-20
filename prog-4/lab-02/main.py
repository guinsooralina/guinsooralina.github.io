"""Экспорт сводки курсов ЦБ с помощью паттерна «Декоратор»."""

import csv
import json
from abc import ABC, abstractmethod
from io import StringIO
from pathlib import Path

import requests
import yaml

Rates = dict[str, int | float]


class Component(ABC):
    """Общий интерфейс источника курсов и форматов вывода."""

    @abstractmethod
    def rates(self) -> Rates:
        """Получить курсы за номинал из сводки."""

    @abstractmethod
    def operation(self) -> Rates | str:
        """Вернуть представление курсов."""

    def save(self, path: str | Path) -> Path:
        """Сохранить текст или исходный словарь в UTF-8."""
        data = self.operation()
        text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        target = Path(path)
        target.write_text(text, encoding="utf-8", newline="")
        return target


class CurrencySource(Component):
    """Запросить данные ежедневной сводки ЦБ в формате JSON."""

    def __init__(
        self, codes: list[str], url: str = "https://www.cbr-xml-daily.ru/daily_json.js"
    ) -> None:
        """Запомнить коды валют и адрес сервиса."""
        self.codes = tuple(codes)
        self.url = url

    def rates(self) -> Rates:
        """Проверить ответ и вернуть выбранные значения Value."""
        response = requests.get(self.url, timeout=5)
        response.raise_for_status()
        data = response.json()
        entries = data.get("Valute") if isinstance(data, dict) else None
        if not isinstance(entries, dict) or not entries:
            raise ValueError("Нет курсов валют")
        result = {}
        for code in self.codes:
            record = entries[code]
            value = record.get("Value") if isinstance(record, dict) else None
            if type(value) not in (int, float):
                raise ValueError(f"Некорректный курс {code}")
            result[code] = value
        return result

    def operation(self) -> Rates:
        """Вернуть словарь без преобразования."""
        return self.rates()


class Decorator(Component):
    """Получать числовые данные от обёрнутого компонента."""

    def __init__(self, component: Component) -> None:
        """Сохранить ссылку на компонент."""
        self.component = component

    def rates(self) -> Rates:
        """Делегировать запрос источнику независимо от формата."""
        return self.component.rates()


class JsonDecorator(Decorator):
    """Представить курсы в JSON."""

    def operation(self) -> str:
        """Вернуть JSON-объект с отступами."""
        return json.dumps(self.rates(), ensure_ascii=False, indent=2)


class YamlDecorator(Decorator):
    """Представить курсы в YAML."""

    def operation(self) -> str:
        """Сохранить порядок запрошенных кодов в YAML."""
        return yaml.safe_dump(self.rates(), sort_keys=False, allow_unicode=True)


class CsvDecorator(Decorator):
    """Представить курсы в CSV."""

    def operation(self) -> str:
        """Вернуть строки CSV с заголовком."""
        stream = StringIO(newline="")
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("code", "value"))
        writer.writerows(self.rates().items())
        return stream.getvalue()
