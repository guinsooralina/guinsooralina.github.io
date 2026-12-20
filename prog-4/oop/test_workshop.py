"""Проверка правил практикума через открытый интерфейс."""

import unittest

from main import Workshop


class TestWorkshop(unittest.TestCase):
    """Проверить неизменность снимков и ограничения записи."""

    def test_snapshot(self) -> None:
        """Сохранить прежний состав после отмены записи."""
        group = Workshop(1)
        group.enroll("a")
        snapshot = group.participants
        group.cancel("a")
        self.assertEqual(snapshot, ("a",))
        self.assertEqual(group.available, 1)
        with self.assertRaises(AttributeError):
            group.available = 0

    def test_rules(self) -> None:
        """Не менять состав при неверных заявках."""
        group = Workshop(2)
        group.enroll("a")
        for name in (" ", " a "):
            with self.assertRaises(ValueError):
                group.enroll(name)
        group.enroll("b")
        with self.assertRaises(ValueError):
            group.enroll("c")
        self.assertEqual(group.participants, ("a", "b"))
