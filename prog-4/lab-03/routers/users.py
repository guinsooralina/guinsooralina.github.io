"""Регистрация, просмотр и изменение пользователей."""

from database import DB, commit
from fastapi import APIRouter, HTTPException
from models import User
from schemas import UserCreate, UserOut, UserUpdate
from sqlalchemy import select

router = APIRouter(prefix="/users", tags=["Пользователи"])


@router.get("/", response_model=list[UserOut])
async def users(db: DB):
    """Вывести пользователей по порядку регистрации."""
    return (await db.scalars(select(User).order_by(User.id))).all()


@router.get("/{user_id}", response_model=UserOut)
async def find_user(user_id: int, db: DB) -> User:
    """Найти пользователя со всеми его подписками."""
    user = await db.get(User, user_id)
    if user is None:
        raise HTTPException(404, "Пользователь не найден")
    return user


@router.post("/", response_model=UserOut, status_code=201)
async def create_user(data: UserCreate, db: DB) -> User:
    """Зарегистрировать пользователя без подписок."""
    user = User(**data.model_dump(), currencies=[])
    db.add(user)
    await commit(db)
    return user


@router.put("/{user_id}", response_model=UserOut)
async def update_user(user_id: int, data: UserUpdate, db: DB) -> User:
    """Изменить переданные поля пользователя."""
    user = await find_user(user_id, db)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    await commit(db)
    return user


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int, db: DB) -> None:
    """Удалить пользователя вместе с подписками."""
    await db.delete(await find_user(user_id, db))
    await commit(db)
