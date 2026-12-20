"""Таблицы пользователей, валют и подписок."""

from datetime import date
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Общее основание ORM-моделей."""


class Subscription(Base):
    """Связь пользователя с валютой без повторов."""

    __tablename__ = "subscriptions"
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    currency_id: Mapped[int] = mapped_column(
        ForeignKey("currencies.id", ondelete="CASCADE"), primary_key=True
    )


class Currency(Base):
    """Последняя котировка за номинал в рублях."""

    __tablename__ = "currencies"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]
    nominal: Mapped[int]
    value: Mapped[Decimal] = mapped_column(Numeric(20, 8))
    rate_date: Mapped[date]


class User(Base):
    """Учетная запись с уникальными именем и адресом."""

    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str] = mapped_column(unique=True)
    currencies: Mapped[list[Currency]] = relationship(
        secondary=Subscription.__table__,
        lazy="selectin",
        order_by=Currency.code,
        passive_deletes=True,
    )
