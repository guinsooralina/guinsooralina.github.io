"""Асинхронные сессии SQLite и контроль целостности."""

from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends, HTTPException, Request
from sqlalchemy import event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine


def make_engine(url: str) -> AsyncEngine:
    """Включить внешние ключи для каждого подключения SQLite."""
    engine = create_async_engine(url)

    @event.listens_for(engine.sync_engine, "connect")
    def enable_keys(connection, record) -> None:
        connection.execute("PRAGMA foreign_keys=ON")

    return engine


async def session(request: Request) -> AsyncIterator[AsyncSession]:
    """Выдать отдельную сессию на запрос."""
    async with request.app.state.sessions() as db:
        yield db


DB = Annotated[AsyncSession, Depends(session)]


async def commit(db: AsyncSession) -> None:
    """Откатить изменения при конфликте ограничений."""
    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(409, "Конфликт данных или повторная запись") from exc
