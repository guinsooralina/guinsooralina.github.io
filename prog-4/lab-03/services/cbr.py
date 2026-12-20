"""Получение и проверка ежедневного XML ЦБ РФ."""

from datetime import datetime
from decimal import Decimal, InvalidOperation
from xml.etree import ElementTree as ET

import httpx
from fastapi import HTTPException
from models import Currency
from sqlalchemy.dialects.sqlite import insert
from sqlalchemy.ext.asyncio import AsyncSession

URL = "https://www.cbr.ru/scripts/XML_daily.asp"


async def fetch_xml() -> bytes:
    """Получить исходные байты сводки с ограничением времени."""
    try:
        async with httpx.AsyncClient(timeout=10, follow_redirects=True) as client:
            response = await client.get(URL)
            response.raise_for_status()
            return response.content
    except httpx.HTTPError as exc:
        raise HTTPException(502, "Сервис ЦБ недоступен") from exc


def parse_rates(xml: bytes) -> list[dict]:
    """Разобрать все записи до начала записи в БД."""
    try:
        root = ET.fromstring(xml)
        day = datetime.strptime(root.attrib["Date"], "%d.%m.%Y").date()
        rows = []
        for item in root.findall("Valute"):
            code = item.findtext("CharCode", "").strip()
            name = item.findtext("Name", "").strip()
            nominal = int(item.findtext("Nominal", ""))
            value = Decimal(item.findtext("Value", "").replace(",", "."))
            if not (
                len(code) == 3
                and code.isalpha()
                and name
                and nominal > 0
                and value.is_finite()
                and value > 0
            ):
                raise ValueError
            rows.append(
                {
                    "code": code.upper(),
                    "name": name,
                    "nominal": nominal,
                    "value": value,
                    "rate_date": day,
                }
            )
        if not rows:
            raise ValueError
        return rows
    except (ET.ParseError, LookupError, ValueError, InvalidOperation) as exc:
        raise HTTPException(502, "Некорректная сводка ЦБ") from exc


async def store_rates(db: AsyncSession, xml: bytes) -> int:
    """Добавить новые коды и обновить сведения без потери подписок."""
    rows = parse_rates(xml)
    stmt = insert(Currency).values(rows)
    await db.execute(
        stmt.on_conflict_do_update(
            index_elements=["code"],
            set_={
                field: stmt.excluded[field]
                for field in ("name", "nominal", "value", "rate_date")
            },
            where=stmt.excluded.rate_date >= Currency.rate_date,
        )
    )
    await db.commit()
    return len(rows)
