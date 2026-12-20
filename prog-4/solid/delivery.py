"""Расчёт цены доставки до и после применения принципа OCP."""

from dataclasses import dataclass
from typing import Protocol


def original_price(method: str, grams: int) -> int:
    """Рассчитать стоимость в рублях с ветвлением по способу доставки."""
    if grams <= 0:
        raise ValueError("Масса должна быть положительной")
    if method == "pickup":
        return 0
    if method == "courier":
        return 200 + 30 * ((grams + 999) // 1000)
    raise ValueError("Неизвестный способ доставки")


class Tariff(Protocol):
    """Правило расчёта стоимости отправления."""

    def price(self, grams: int) -> int:
        """Вернуть цену для положительной массы в граммах."""
        ...


@dataclass(frozen=True)
class Pickup:
    """Самовывоз со склада."""

    def price(self, grams: int) -> int:
        """Выдать отправление бесплатно."""
        return 0


@dataclass(frozen=True)
class Courier:
    """Курьер с оплатой за каждый начатый килограмм."""

    def price(self, grams: int) -> int:
        """Прибавить весовую надбавку к базовой цене."""
        return 200 + 30 * ((grams + 999) // 1000)


@dataclass(frozen=True)
class Locker:
    """Доставка в постамат с ограничением массы."""

    def price(self, grams: int) -> int:
        """Применить фиксированную цену до пяти килограммов."""
        if grams > 5000:
            raise ValueError("Превышен лимит постамата")
        return 120


def delivery_price(tariff: Tariff, grams: int) -> int:
    """Проверить массу и делегировать расчёт переданному тарифу."""
    if grams <= 0:
        raise ValueError("Масса должна быть положительной")
    return tariff.price(grams)
