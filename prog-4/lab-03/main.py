"""Точка запуска асинхронного API курсов валют."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from database import make_engine
from fastapi import FastAPI
from models import Base
from routers import currencies, subscriptions, users
from sqlalchemy.ext.asyncio import async_sessionmaker


def create_app(url: str = "sqlite+aiosqlite:///./rates.db") -> FastAPI:
    """Создать приложение и подготовить таблицы при запуске."""

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = make_engine(url)
        try:
            async with engine.begin() as connection:
                await connection.run_sync(Base.metadata.create_all)
            app.state.sessions = async_sessionmaker(engine, expire_on_commit=False)
            yield
        finally:
            await engine.dispose()

    api = FastAPI(title="Курсы валют ЦБ РФ", lifespan=lifespan)
    for router in (users.router, subscriptions.router, currencies.router):
        api.include_router(router)
    return api


app = create_app()
