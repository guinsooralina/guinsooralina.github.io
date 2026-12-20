# Лабораторная работа 4. Размеры PNG на FastAPI и Express

**Иванова Алина Даниловна** · ИВТ-1.2 · `1155283` · [Задание в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1067378)

[FastAPI](main.py) · [Express](server.js) · [React](app.jsx)

## Локальный запуск

Из этой папки выполните `npm ci && npm run build` под Node.js 22. Обе реализации отдают одну сборку React. Для Express запустите `npm start` и откройте http://127.0.0.1:8814/. Для FastAPI выполните команды ниже и откройте http://127.0.0.1:8813/.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --port 8813
```

## Результаты проверки двух серверов

| Запрос | Ответ JSON |
| --- | --- |
| GET /login | `{"author":"1155283"}` |
| POST /size2json, поле image с PNG 123 × 456 | `{"width":123,"height":456}` |
| Текстовый файл или отсутствие поля | `{"result":"invalid filetype"}` |

```sh
curl http://127.0.0.1:8813/login
curl -F image=@preview.png http://127.0.0.1:8813/size2json
curl -F image=@README.md http://127.0.0.1:8813/size2json
```

Для повтора на Express замените порт на 8814. Размеры для `preview.png` соответствуют самому скриншоту. Серверы декодируют данные через Pillow или PNGJS, ограничивают размер файла и число пикселей. Форма отправляет FormData через fetch без перезагрузки. В localStorage остаются только имя, размеры и миниатюра последнего успешно проверенного PNG. Проверено восстановление после перезагрузки и предусмотрена кнопка удаления.

![Форма после перезагрузки](preview.png)

Сервис запущен для локальной проверки. Публичный HTTPS-адрес не создавался.
