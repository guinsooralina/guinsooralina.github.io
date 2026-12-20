"""Личный список задач на одном процессе FastAPI."""

from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field


class Task(BaseModel):
    """Проверить непустое название задачи."""

    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=120)


app = FastAPI(title="Список задач")
tasks: list[Task] = []


@app.get("/tasks")
async def list_tasks() -> list[Task]:
    """Вернуть задачи в порядке добавления."""
    return tasks.copy()


@app.post("/tasks", status_code=201)
async def add_task(task: Task) -> Task:
    """Сохранить задачу до остановки сервера."""
    tasks.append(task)
    return task
