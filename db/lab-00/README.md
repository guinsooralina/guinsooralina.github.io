# Лабораторная работа №0. Подключение к MySQL Workbench

Иванова Алина Даниловна · ИВТ-1.2 · 1155283

**Цель.** Проверить, с каким сервером и под какой учётной записью работает SQL-редактор.

## Подключение по TCP/IP

В MySQL Workbench я открыла соединение Standard (TCP/IP) с 127.0.0.1 на порту 33883. Отдельный порт позволяет запустить учебный экземпляр независимо от основного сервера.

~~~sql
SELECT CURRENT_USER() AS account, VERSION() AS mysql_version,
       @@port AS port, CONNECTION_ID() AS connection_id,
       'Иванова Алина Даниловна' AS student;
~~~

![Параметры текущего соединения и ответ сервера](connection.jpg)

В Result Grid вернулась одна строка. CURRENT_USER() показывает учётную запись 1155283@127.0.0.1, VERSION() — 8.4.8, @@port — 33883. Номер сеанса выдаёт сервер при подключении. ФИО указано в запросе как подпись.

Предупреждение в заголовке относится к поддержке версии сервера клиентом. В строке состояния виден результат Query Completed.

## Файлы

[check.sql](check.sql) · [connection.jpg](connection.jpg)

## Источники

[Условие в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1323663) · [MySQL Workbench](https://dev.mysql.com/doc/workbench/en/wb-mysql-connections.html)

## Вывод

Соединение работает. Сервер ответил на запрос под учебной учётной записью.
