# Лабораторная работа 3. REST API для отслеживания курсов валют

[Условие](https://gist.github.com/nzhukov/386c882993557fd35699628f2c33d458) · [Точка входа](main.py) · [Тесты](test_api.py)

Приложение работает локально на Python 3.11+. В терминале из папки работы выполните следующие команды.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

В Windows для активации используйте `.venv\Scripts\activate`. При первом запуске создаётся файл SQLite `rates.db`. Маршруты можно проверить в [Swagger UI](http://127.0.0.1:8000/docs). Тесты используют отдельную БД в памяти и подменяют внешний запрос.

## Пример сеанса

Выполните в другом терминале с чистой БД. Если пользователь уже существует, подставьте его id вместо 1.

```sh
api=http://127.0.0.1:8000
curl -X POST "$api/currencies/update"
curl -X POST "$api/users/" -H 'Content-Type: application/json' -d '{"username":"anna","email":"anna@example.org"}'
curl -X POST "$api/subscriptions/" -H 'Content-Type: application/json' -d '{"user_id":1,"currency_code":"USD"}'
curl "$api/users/1"
curl "$api/currencies/USD/rate"
curl -X DELETE "$api/subscriptions/" -H 'Content-Type: application/json' -d '{"user_id":1,"currency_code":"USD"}'
```

| Запрос | Действие |
| --- | --- |
| POST /users/ | Регистрация по уникальным username и email |
| GET /users/ | Список пользователей |
| GET /users/{user_id} | Пользователь и его валюты |
| PUT /users/{user_id} | Изменение имени или email |
| DELETE /users/{user_id} | Удаление пользователя и его подписок |
| POST /subscriptions/ | Подписка по user_id и currency_code |
| DELETE /subscriptions/ | Удаление пары с тем же телом запроса |
| GET /currencies/ | Локальная сводка |
| POST /currencies/update | Получение XML ЦБ и обновление записей по коду |
| GET /currencies/{currency_code}/rate | Последний сохранённый курс с датой и номиналом |

В [моделях](models/) составной ключ подписки исключает дубликаты. [Сервис ЦБ](services/cbr.py) разбирает XML до записи, обновляет данные одной транзакцией и не заменяет более новые курсы старыми. Значение value передаётся десятичной строкой в рублях за nominal единиц валюты. История котировок не хранится. Для получения новой сводки нужен явный вызов обновления.

Отсутствие записи даёт 404, конфликт уникальности — 409, ошибка входных данных — 422, недоступность ЦБ или некорректная сводка — 502. Учебное приложение не реализует авторизацию и рассчитано на локальную проверку.
