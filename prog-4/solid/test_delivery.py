"""Проверка расширяемости расчёта стоимости доставки."""

import unittest

from delivery import Courier, Locker, Pickup, delivery_price, original_price


class TestDelivery(unittest.TestCase):
    """Проверить старые и новые способы доставки."""

    def test_existing(self) -> None:
        """Сохранить цены старых тарифов на границе килограмма."""
        for weight in (999, 1000, 1001):
            for name, tariff in (("pickup", Pickup()), ("courier", Courier())):
                self.assertEqual(
                    delivery_price(tariff, weight), original_price(name, weight)
                )
        self.assertEqual(delivery_price(Courier(), 1001), 260)

    def test_extension(self) -> None:
        """Подключить новый тариф без правки калькулятора."""
        with self.assertRaises(ValueError):
            original_price("locker", 5000)
        self.assertEqual(delivery_price(Locker(), 5000), 120)
        with self.assertRaises(ValueError):
            delivery_price(Locker(), 5001)

    def test_invalid(self) -> None:
        """Запретить нулевую массу даже при бесплатном самовывозе."""
        with self.assertRaises(ValueError):
            delivery_price(Pickup(), 0)
