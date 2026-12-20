"""Одинаковые вычисления в FastAPI, Flask и Tornado."""

import asyncio
import sys

import tornado.web
import uvicorn
from fastapi import FastAPI
from flask import Flask

api = FastAPI()
flask = Flask(__name__)


def calculate() -> dict[str, int]:
    """Просуммировать целые числа из примера Colab."""
    total = 0
    for i in range(10_000_000):
        total += i
    return {"result": total}


@api.get("/")
async def ping() -> dict[str, bool]:
    """Вернуть короткий контрольный ответ."""
    return {"ok": True}


@api.get("/high_cpu_endpoint")
async def high_cpu_endpoint() -> dict[str, int]:
    """Занять поток цикла событий вычислением."""
    return calculate()


@api.get("/high_cpu_endpoint_fixed")
async def high_cpu_endpoint_fixed() -> dict[str, int]:
    """Освободить цикл событий, передав вычисление потоку."""
    return await asyncio.to_thread(calculate)


flask.add_url_rule("/high_cpu_endpoint", view_func=calculate)


class CpuHandler(tornado.web.RequestHandler):
    """Выполнять расчёт в цикле Tornado."""

    def get(self) -> None:
        """Отдать результат сложения."""
        self.write(calculate())


async def serve_tornado() -> None:
    """Запустить локальный сервер Tornado."""
    app = tornado.web.Application([(r"/high_cpu_endpoint", CpuHandler)])
    app.listen(8803, address="127.0.0.1")
    await asyncio.Event().wait()


if __name__ == "__main__":
    match sys.argv[1]:
        case "fastapi":
            uvicorn.run(api, host="127.0.0.1", port=8801, access_log=False)
        case "flask":
            flask.run(host="127.0.0.1", port=8802, threaded=True)
        case "tornado":
            asyncio.run(serve_tornado())
        case _:
            raise SystemExit("fastapi | flask | tornado")
