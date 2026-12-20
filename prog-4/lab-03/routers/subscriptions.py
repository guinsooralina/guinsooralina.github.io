"""Управление подписками на валюты."""

from database import DB, commit
from fastapi import APIRouter, HTTPException
from models import Subscription
from schemas import SubscriptionIn

from routers.currencies import rate
from routers.users import find_user

router = APIRouter(prefix="/subscriptions", tags=["Подписки"])


@router.post("/", status_code=201)
async def subscribe(data: SubscriptionIn, db: DB) -> SubscriptionIn:
    """Добавить уникальную пару пользователя и валюты."""
    await find_user(data.user_id, db)
    currency = await rate(data.currency_code, db)
    db.add(Subscription(user_id=data.user_id, currency_id=currency.id))
    await commit(db)
    return data


@router.delete("/", status_code=204)
async def unsubscribe(data: SubscriptionIn, db: DB) -> None:
    """Удалить подписку, если она существует."""
    currency = await rate(data.currency_code, db)
    subscription = await db.get(Subscription, (data.user_id, currency.id))
    if subscription is None:
        raise HTTPException(404, "Подписка не найдена")
    await db.delete(subscription)
    await commit(db)
