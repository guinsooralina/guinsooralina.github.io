# Лабораторная работа №5. Учёт жёстких дисков. Нормальная форма Бойса — Кодда

Иванова Алина Даниловна · ИВТ-1.2 · 1155283

**Цель.** Разделить сведения об экземпляре HDD, модели и производителе и доказать, что декомпозиция сохраняет все факты.

## 1. Исходное отношение

R(serial, model, manufacturer, website, capacity_gb, rpm, interface, purchased, failed, comments)

Одна строка описывает физический диск. Уникальный серийный номер определяет экземпляр. Два диска A01 и A02 имеют одну модель H1 и разные даты покупки. Только A02 вышел из строя. Изменение сайта производителя в такой таблице потребовало бы правки сразу нескольких строк.

serial → model, purchased, failed, comments

model → manufacturer, capacity_gb, rpm, interface

manufacturer → website

Замыкание serial содержит все десять атрибутов. Ни одна зависимость не позволяет получить serial из других полей, поэтому это единственный кандидатный ключ.

## 2. Декомпозиция до третьей нормальной формы

1НФ. Каждый столбец содержит одно значение. Комментарий хранится одним текстом, выход из строя фиксируется один раз. NULL у failed означает, что отказ не зарегистрирован.

2НФ. Единственный ключ состоит из одного атрибута. Частичных зависимостей от ключа нет.

3НФ. Сначала выношу manufacturer и website в manufacturers. В оставшемся отношении ещё есть зависимость serial → model → capacity_gb. Выношу характеристики модели вместе с производителем в models. В disks оставляю только свойства экземпляра и ссылку на модель.

Так можно зарегистрировать производителя до первой покупки и обновить его сайт в одном месте.

## 3. Ключи и ограничения

~~~sql
CREATE DATABASE inventory CHARACTER SET utf8mb4;
USE inventory;

CREATE TABLE manufacturers (
    manufacturer VARCHAR(80) PRIMARY KEY,
    website VARCHAR(255) NOT NULL
);

CREATE TABLE models (
    model VARCHAR(80) PRIMARY KEY,
    manufacturer VARCHAR(80) NOT NULL,
    capacity_gb INT UNSIGNED NOT NULL CHECK (capacity_gb > 0),
    rpm INT UNSIGNED CHECK (rpm > 0),
    interface VARCHAR(40),
    FOREIGN KEY (manufacturer) REFERENCES manufacturers (manufacturer)
);

CREATE TABLE disks (
    serial VARCHAR(80) PRIMARY KEY,
    model VARCHAR(80) NOT NULL,
    purchased DATE NOT NULL,
    failed DATE,
    comments TEXT,
    CHECK (failed IS NULL OR failed >= purchased),
    FOREIGN KEY (model) REFERENCES models (model)
);
~~~

Первичные ключи — manufacturer, model и serial соответственно. Ссылки models.manufacturer и disks.model обязательны. Объём положителен. Если скорость известна, она тоже положительна. Дата отказа не может предшествовать покупке.

## 4. НФБК и соединение без потерь

В manufacturers все нетривиальные зависимости следуют из manufacturer → website. В models детерминант model задаёт производителя и три характеристики. В disks детерминант serial задаёт модель, обе даты и комментарий. В каждом отношении детерминант базовой зависимости является ключом, а любые его надмножества — суперключами. Все три отношения находятся в НФБК.

Пересечение disks и models — model, ключ models. Пересечение результата с manufacturers — manufacturer, ключ manufacturers. Каждый внешний ключ обязателен, и каждой ссылке соответствует ровно одна строка. Поэтому при соединении диски не пропадают и не размножаются. Все исходные зависимости проверяются внутри отдельных таблиц.

~~~sql
CREATE VIEW restored AS
SELECT serial, model, manufacturer, website, capacity_gb, rpm, interface,
       purchased, failed, comments
FROM disks NATURAL JOIN models NATURAL JOIN manufacturers;

SELECT * FROM restored ORDER BY serial;
SELECT COUNT(*) AS missing FROM (
    SELECT * FROM original EXCEPT SELECT * FROM restored
) AS lost_rows;
SELECT COUNT(*) AS extra FROM (
    SELECT * FROM restored EXCEPT SELECT * FROM original
) AS extra_rows;
~~~

Для проверки выполнить hdd.sql на сервере без схемы inventory. Из четырёх строк получены два производителя, три модели и четыре диска. Обе разности пусты — missing = 0, extra = 0.

## Файлы

[hdd.sql](hdd.sql) · [result.tsv](result.tsv)

## Источники

[Условие в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1164562)

## Вывод

Естественное соединение восстановило все десять атрибутов четырёх экземпляров, включая NULL. Один сайт хранится один раз на производителя, а объём и скорость — один раз на модель.
