"""Контракты запросов и ответов API."""

from datetime import date
from decimal import Decimal
from typing import Annotated, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    PositiveInt,
    StringConstraints,
    model_validator,
)

Name = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=80)
]
Code = Annotated[
    str,
    StringConstraints(strip_whitespace=True, to_upper=True, pattern=r"^[A-Za-z]{3}$"),
]


class UserCreate(BaseModel):
    """Данные регистрации."""

    username: Name
    email: EmailStr


class UserUpdate(BaseModel):
    """Изменения имени или почты."""

    username: Name | None = None
    email: EmailStr | None = None

    @model_validator(mode="after")
    def validate_changes(self) -> Self:
        """Отклонить пустой запрос и явные null."""
        if (
            not self.model_fields_set
            or None in self.model_dump(exclude_unset=True).values()
        ):
            raise ValueError("Передайте имя или email без null")
        return self


class CurrencyOut(BaseModel):
    """Курс за указанное количество единиц на дату ЦБ."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    code: str
    name: str
    value: Decimal
    nominal: int
    rate_date: date


class UserOut(UserCreate):
    """Пользователь и его подписки."""

    model_config = ConfigDict(from_attributes=True)
    id: int
    currencies: list[CurrencyOut]


class SubscriptionIn(BaseModel):
    """Идентификатор пользователя и символьный код валюты."""

    user_id: PositiveInt
    currency_code: Code
