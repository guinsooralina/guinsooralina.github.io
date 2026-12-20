"""Маршруты справочника валют."""

from typing import Annotated

from database import DB
from fastapi import APIRouter, Depends, HTTPException
from models import Currency
from schemas import CurrencyOut
from services.cbr import fetch_xml, store_rates
from sqlalchemy import select

router = APIRouter(prefix="/currencies", tags=["Курсы"])


@router.get("/", response_model=list[CurrencyOut])
async def currencies(db: DB):
    """Вернуть сохранённые валюты по возрастанию кода."""
    return (await db.scalars(select(Currency).order_by(Currency.code))).all()


@router.post("/update")
async def update(db: DB, xml: Annotated[bytes, Depends(fetch_xml)]) -> dict[str, int]:
    """Обновить локальный справочник по данным ЦБ."""
    return {"processed": await store_rates(db, xml)}


@router.get("/{currency_code}/rate", response_model=CurrencyOut)
async def rate(currency_code: str, db: DB) -> Currency:
    """Вернуть последнюю сохранённую котировку."""
    currency = await db.scalar(
        select(Currency).where(Currency.code == currency_code.upper())
    )
    if currency is None:
        raise HTTPException(404, "Валюта не найдена")
    return currency
