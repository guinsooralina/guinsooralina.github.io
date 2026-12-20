"""Интеграционные проверки REST API на изолированной SQLite."""

import unittest
from decimal import Decimal
from unittest.mock import patch

import httpx
from main import create_app
from services.cbr import fetch_xml

XML = """<ValCurs Date="10.02.2026">
<Valute><CharCode>USD</CharCode><Name>Доллар</Name><Nominal>1</Nominal><Value>90,50</Value></Valute>
<Valute><CharCode>JPY</CharCode><Name>Иена</Name><Nominal>100</Nominal><Value>61,2</Value></Valute>
</ValCurs>""".encode()
USER = {"username": "anna", "email": "anna@example.org"}
SUB = {"user_id": 1, "currency_code": "USD"}


class TestAPI(unittest.IsolatedAsyncioTestCase):
    """Проверить HTTP-контракты без доступа в интернет."""

    async def asyncSetUp(self) -> None:
        """Создать приложение и чистую БД."""
        self.app = create_app("sqlite+aiosqlite:///:memory:")
        self.xml = XML
        self.app.dependency_overrides[fetch_xml] = lambda: self.xml
        await self.enterAsyncContext(self.app.router.lifespan_context(self.app))
        self.client = await self.enterAsyncContext(
            httpx.AsyncClient(
                transport=httpx.ASGITransport(app=self.app), base_url="http://test"
            )
        )

    async def test_users(self) -> None:
        """Проверить все операции с пользователем."""
        c = self.client
        self.assertEqual((await c.post("/users/", json=USER)).status_code, 201)
        self.assertEqual((await c.post("/users/", json=USER)).status_code, 409)
        self.assertEqual(
            (await c.get("/users/")).json(), [{**USER, "id": 1, "currencies": []}]
        )
        self.assertEqual(
            (await c.put("/users/1", json={"username": "new"})).json()["username"],
            "new",
        )
        self.assertEqual((await c.get("/users/1")).json()["email"], USER["email"])
        self.assertEqual((await c.delete("/users/1")).status_code, 204)
        self.assertEqual((await c.get("/users/1")).status_code, 404)

    async def test_invalid(self) -> None:
        """Отклонить неверный email, пустое имя и пустое обновление."""
        for change in ({"username": " "}, {"email": "abc"}):
            self.assertEqual(
                (await self.client.post("/users/", json=USER | change)).status_code, 422
            )
        self.assertEqual((await self.client.put("/users/1", json={})).status_code, 422)

    async def test_update(self) -> None:
        """Обновить курс без дубликатов и потери номинала."""
        c = self.client
        self.assertEqual((await c.get("/currencies/USD/rate")).status_code, 404)
        self.assertEqual((await c.post("/currencies/update")).json(), {"processed": 2})
        self.xml = XML.replace(b"61,2", b"60,4")
        await c.post("/currencies/update")
        self.assertEqual(len((await c.get("/currencies/")).json()), 2)
        rate = (await c.get("/currencies/jpy/rate")).json()
        self.assertEqual(rate["nominal"], 100)
        self.assertEqual(Decimal(rate["value"]), Decimal("60.4"))
        self.assertEqual(rate["rate_date"], "2026-02-10")

    async def test_subscriptions(self) -> None:
        """Проверить повторы, сохранение подписки при обновлении и отписку."""
        c = self.client
        await c.post("/currencies/update")
        self.assertEqual((await c.post("/subscriptions/", json=SUB)).status_code, 404)
        await c.post("/users/", json=USER)
        self.assertEqual((await c.post("/subscriptions/", json=SUB)).status_code, 201)
        self.assertEqual((await c.post("/subscriptions/", json=SUB)).status_code, 409)
        self.xml = XML.replace(b"90,50", b"89,10")
        await c.post("/currencies/update")
        rates = (await c.get("/users/1")).json()["currencies"]
        self.assertEqual(Decimal(rates[0]["value"]), Decimal("89.1"))
        for status in (204, 404):
            self.assertEqual(
                (await c.request("DELETE", "/subscriptions/", json=SUB)).status_code,
                status,
            )

    async def test_many_to_many(self) -> None:
        """Удалить одного подписчика, сохранив валюту и чужую подписку."""
        c = self.client
        await c.post("/currencies/update")
        await c.post("/users/", json=USER)
        await c.post("/users/", json={"username": "igor", "email": "igor@example.org"})
        for data in (SUB, SUB | {"user_id": 2}, SUB | {"currency_code": "JPY"}):
            self.assertEqual(
                (await c.post("/subscriptions/", json=data)).status_code, 201
            )
        self.assertEqual(len((await c.get("/users/1")).json()["currencies"]), 2)
        self.assertEqual((await c.delete("/users/1")).status_code, 204)
        self.assertEqual(len((await c.get("/users/2")).json()["currencies"]), 1)
        self.assertEqual(len((await c.get("/currencies/")).json()), 2)

    async def test_bad_xml(self) -> None:
        """Сохранить предыдущую сводку при повреждении XML."""
        await self.client.post("/currencies/update")
        self.xml = b"<broken"
        self.assertEqual(
            (await self.client.post("/currencies/update")).status_code, 502
        )
        self.assertEqual(len((await self.client.get("/currencies/")).json()), 2)

    async def test_network(self) -> None:
        """Преобразовать тайм-аут сервиса в HTTP 502."""
        self.app.dependency_overrides.clear()
        with patch(
            "services.cbr.httpx.AsyncClient.get",
            side_effect=httpx.ReadTimeout("timeout"),
        ):
            self.assertEqual(
                (await self.client.post("/currencies/update")).status_code, 502
            )
