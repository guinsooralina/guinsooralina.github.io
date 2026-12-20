# Лабораторная работа №2. Модели счетов и интернет-магазина

Иванова Алина Даниловна · ИВТ-1.2 · 1155283

**Цель.** Спроектировать две базы, развернуть интернет-магазин из модели и проверить порядок удаления связанных данных.

## 1. Модель счетов

![Связи user, invoice и product](invoice.png)

Каждый счёт относится к одному пользователю и одному товару. У пользователя может быть несколько счетов, а товар может встречаться в разных счетах. Стоимость хранится в invoice с точностью до сотых. Она относится к конкретной операции.

~~~sql
CREATE TABLE invoice (
    idinvoice INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    userid INT NOT NULL,
    productid INT NOT NULL,
    cost DECIMAL(10,2),
    CONSTRAINT buyer FOREIGN KEY (userid) REFERENCES user (id),
    CONSTRAINT prod FOREIGN KEY (productid) REFERENCES product (idproduct)
);
~~~

[Полный SQL модели счетов](https://github.com/guinsooralina/guinsooralina.github.io/blob/main/db/lab-02/firstModel.sql) · [Модель Workbench](firstModel.mwb)

## 2. Схема интернет-магазина

![Семь таблиц магазина](store.png)

Название магазина хранится в Shops. Для получения названия по товару достаточно shop_id. Таблица settings содержит параметры окружения и не участвует в заказах. Поля паролей в учебных данных оставлены пустыми.

[Полный SQL магазина](https://github.com/guinsooralina/guinsooralina.github.io/blob/main/db/lab-02/store.sql) · [Модель Workbench](store.mwb)

## 2. Ключи и типы Orders

~~~sql
CREATE TABLE Orders (
    id INT NOT NULL AUTO_INCREMENT,
    shop_id INT NOT NULL,
    product_id INT NOT NULL,
    fio INT NOT NULL,
    date DATE, quantity TINYINT, tel VARCHAR(100), confirm BOOL,
    PRIMARY KEY (id, shop_id, product_id, fio),
    UNIQUE (id, fio),
    CONSTRAINT fk_order_shop FOREIGN KEY (shop_id) REFERENCES Shops (id),
    CONSTRAINT fk_user FOREIGN KEY (fio) REFERENCES users (id),
    CONSTRAINT fk_item FOREIGN KEY (product_id, shop_id) REFERENCES Products (id, shop_id)
);
~~~

По рисунку в заказе fio — целочисленный идентификатор пользователя. Имя хранится в users.fio. Длина tel равна 100, а Deliveries.time — 45. BOOL в MySQL соответствует TINYINT(1).

Для ссылок на части составных ключей я добавила UNIQUE по users.id, Products(id, shop_id) и Orders(id, fio). Составной внешний ключ не позволяет указать товар из чужого магазина. Ключ доставки допускает не более одной доставки на пару заказа и покупателя.

## 3. Прямое проектирование

В Workbench я импортировала SQL в модель, выбрала Database → Forward Engineer, проверила список семи таблиц и выполнила скрипт на 127.0.0.1. В первичных ключах явно задано NOT NULL, всем внешним ключам даны разные имена.

![Успешное выполнение Forward Engineer](forward.jpg)

Мастер завершил все четыре шага. На сервере появились settings, users, Shops, product_type, Products, Orders и Deliveries.

## 4. Новые поля и проверка удаления

На чистом сервере выполнить store.sql или развернуть store.mwb. Затем выполнить extend.sql и отдельно restrict.sql. Первую модель можно проверить независимо через firstModel.sql.

~~~sql
USE store;
ALTER TABLE settings ADD environment VARCHAR(20), ADD enabled BOOL;
ALTER TABLE users ADD city VARCHAR(60), ADD active BOOL;
ALTER TABLE Shops ADD city VARCHAR(60), ADD pickup BOOL;
ALTER TABLE product_type ADD slug VARCHAR(40), ADD visible BOOL;
ALTER TABLE Products ADD sku VARCHAR(30), ADD stock INT UNSIGNED;
ALTER TABLE Orders ADD status VARCHAR(30), ADD note VARCHAR(100);
ALTER TABLE Deliveries ADD courier VARCHAR(30), ADD fee DECIMAL(8,2);
~~~

Я добавила по две строки в каждую таблицу. В первом заказе две «Монополии» из «Полки» с доставкой за 200. Во втором — один «Диксит» из «Партии» с доставкой за 300. Объединённая выборка сохранена в result.tsv.

~~~sql
DELETE FROM store.Products WHERE id = 1 AND shop_id = 1;
~~~

Удаление товара 1 при существующем заказе отклонено с кодом 1451 по ограничению fk_item. Проверку в обратном порядке выполняю внутри транзакции.

~~~sql
START TRANSACTION;
DELETE FROM Deliveries WHERE order_id = 1 AND fio = 1;
DELETE FROM Orders WHERE id = 1 AND fio = 1;
DELETE FROM Products WHERE id = 1 AND shop_id = 1;
SELECT (SELECT COUNT(*) FROM Products) AS products,
       (SELECT COUNT(*) FROM Orders) AS orders,
       (SELECT COUNT(*) FROM Deliveries) AS deliveries;
ROLLBACK;
~~~

## Файлы

[error.txt](error.txt) · [extend.sql](extend.sql) · [firstModel.mwb](firstModel.mwb) · [firstModel.sql](firstModel.sql) · [forward.jpg](forward.jpg) · [invoice.png](invoice.png) · [restrict.sql](restrict.sql) · [result.tsv](result.tsv) · [store.mwb](store.mwb) · [store.png](store.png) · [store.sql](store.sql)

## Источники

[Условие в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1324482) · [Видеозадание](https://yadi.sk/i/y7HZ3SySdP-bjQ) · [Схема магазина](https://habr.com/ru/articles/175985/) · [Методичка](https://docs.google.com/document/d/1r0ORmXX_MMO9EGTpTLttgB3fsS7jVsSzs9IO7bWAqvE/edit)

## Вывод

После удаления доставки, заказа и товара в каждой из трёх таблиц осталась одна строка. Откат восстановил обе цепочки. Без каскада сервер защищает родительские строки, пока на них есть ссылки.
