# Лабораторная работа №1. Пользователи и резюме

Иванова Алина Даниловна · ИВТ-1.2 · 1155283

**Цель.** Создать базу simpledb и выяснить, как внешний ключ защищает резюме от потери связи с пользователем.

## 1. Навигатор Workbench

Management. Server Status показывает состояние сервера. Client Connections выводит активные подключения. Users and Privileges управляет учётными записями и правами. Status and System Variables показывает счётчики и настройки. Data Export и Data Import/Restore создают выгрузку и восстанавливают данные.

Instance. Startup/Shutdown запускает и останавливает службу. Server Logs открывает журналы для разбора ошибок. Options File позволяет редактировать параметры конфигурации при наличии прав.

Performance. Dashboard показывает нагрузку в реальном времени. Performance Reports помогает найти дорогие запросы и задержки ввода-вывода. Performance Schema Setup управляет тем, какие события сервер измеряет.

Выполнить setup.sql один раз на чистом сервере. Затем запустить check.sql. Скрипт invalid.sql запускается отдельно, так как проверяет ожидаемый отказ.

## 2–4. Создание базы, ввод и правка строк

~~~sql
CREATE DATABASE simpledb CHARACTER SET utf8 COLLATE utf8_general_ci;
USE simpledb;

CREATE TABLE users (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(45) NOT NULL,
    email VARCHAR(45) NOT NULL UNIQUE
);

INSERT INTO users (name, email) VALUES
    ('Алина', '1155283@example.org'),
    ('Редактор', 'edit@example.org'),
    ('Читатель', 'read@example.org');
UPDATE users SET name = 'Иванова Алина Даниловна',
    email = '1155283@example.com' WHERE id = 1;
~~~

Первичный ключ id генерируется автоматически. Одинаковые имена допустимы, повтор одного email отклоняется. Условие WHERE ограничивает изменение первой записью.

## 5. Изменение структуры users

~~~sql
ALTER TABLE users
    MODIFY name VARCHAR(50) NOT NULL,
    ADD gender ENUM('M', 'F') DEFAULT NULL,
    ADD bday DATE DEFAULT NULL,
    ADD postal_code VARCHAR(10) DEFAULT NULL,
    ADD rating FLOAT DEFAULT NULL,
    ADD created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP;
SHOW CREATE TABLE users;
~~~

После начального VARCHAR(45) я расширила name до 50 символов. ENUM ограничивает выбор значениями M и F. Для пола, даты рождения, индекса и рейтинга допускаю NULL. Отсутствие оценки отличается от нулевой оценки. Строковый индекс сохраняет начальный ноль.

Сервер заполняет created в момент вставки. Изменение имени не меняет дату создания. В SHOW CREATE TABLE заданный в методичке utf8 отображается как utf8mb3.

~~~sql
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  `email` varchar(45) NOT NULL,
  `gender` enum('M','F') DEFAULT NULL,
  `bday` date DEFAULT NULL,
  `postal_code` varchar(10) DEFAULT NULL,
  `rating` float DEFAULT NULL,
  `created` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=utf8mb3;
~~~

## 6–7. Заполнение и экспорт пользователей

~~~sql
INSERT INTO users (name, email, postal_code)
VALUES ('Автор', 'author@example.org', '012345');
INSERT INTO `simpledb`.`users` (`name`, `email`, `postal_code`, `gender`, `bday`, `rating`) VALUES ('Ekaterina', 'ekaterina.petrova@outlook.com', '145789', 'f', '2000-02-11', '1.123');
INSERT INTO `simpledb`.`users` (`name`, `email`, `postal_code`, `gender`, `bday`, `rating`) VALUES ('Paul', 'paul@superpochta.ru', '123789', 'm', '1998-08-12', '1');
~~~

Первая строка показывает эквивалент ручного ввода. Следующие две взяты из задания. При выбранном сравнении без учёта регистра сервер сохранил f и m как F и M.

Я выгрузила данные через mysqldump с явным списком полей и отдельным INSERT для каждой строки. После имени таблицы идут столбцы, за VALUES — значения в том же порядке. NULL записывается без кавычек. Для восстановления в пустых таблицах сначала загружают пользователей, затем резюме. Повторная загрузка поверх setup.sql вызовет конфликт ключей.

~~~sql
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (1,'Иванова Алина Даниловна','1155283@example.com',NULL,NULL,NULL,NULL,'2026-12-20 23:27:49');
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (2,'Редактор','edit@example.org',NULL,NULL,NULL,NULL,'2026-12-20 23:27:49');
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (3,'Читатель','read@example.org',NULL,NULL,NULL,NULL,'2026-12-20 23:27:49');
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (4,'Автор','author@example.org',NULL,NULL,'012345',NULL,'2026-12-20 23:27:49');
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (5,'Ekaterina','ekaterina.petrova@outlook.com','F','2000-02-11','145789',1.123,'2026-12-20 23:27:49');
INSERT INTO `users` (`id`, `name`, `email`, `gender`, `bday`, `postal_code`, `rating`, `created`) VALUES (6,'Paul','paul@superpochta.ru','M','1998-08-12','123789',1,'2026-12-20 23:27:49');
~~~

## 8–9. Связь «один ко многим»

~~~sql
CREATE TABLE resume (
    resumeid INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    userid INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    skills TEXT,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_resume_user FOREIGN KEY (userid)
        REFERENCES users (id) ON DELETE CASCADE ON UPDATE CASCADE
);
~~~

У пользователя может быть от нуля до многих резюме. Внешний ключ userid обязателен, но не уникален. Например, у пользователя 1 две должности, у пользователя 2 одна, а у пользователя 3 нет резюме.

~~~sql
INSERT INTO `resume` (`resumeid`, `userid`, `title`, `skills`, `created`) VALUES (1,1,'Аналитик','SQL, Python','2026-12-20 23:27:49');
INSERT INTO `resume` (`resumeid`, `userid`, `title`, `skills`, `created`) VALUES (2,1,'Разработчик','TypeScript','2026-12-20 23:27:49');
INSERT INTO `resume` (`resumeid`, `userid`, `title`, `skills`, `created`) VALUES (3,2,'Редактор','Markdown','2026-12-20 23:27:49');
~~~

~~~sql
USE simpledb;
INSERT INTO resume (userid, title) VALUES (999, 'Проверка внешнего ключа');
~~~

Сервер вернул ошибку 1452. Пользователя 999 нет, поэтому строка не добавлена. Полный ответ сохранён в error.txt.

## 10. Удаление и обновление ключа

~~~sql
USE simpledb;
START TRANSACTION;
SELECT resumeid, userid, title FROM resume ORDER BY resumeid;
DELETE FROM users WHERE id = 1;
SELECT COUNT(*) AS remaining FROM resume WHERE userid = 1;
UPDATE users SET id = 22 WHERE id = 2;
SELECT resumeid, userid, title FROM resume ORDER BY resumeid;
ROLLBACK;
~~~

До удаления существовали пары (resumeid, userid) — (1, 1), (2, 1) и (3, 2). После DELETE число резюме для пользователя 1 стало нулевым. После UPDATE осталась пара (3, 22). Сам номер резюме не изменился.

![Результат ON UPDATE CASCADE в Workbench](cascade.jpg)

## Файлы

[cascade.jpg](cascade.jpg) · [check.sql](check.sql) · [check.tsv](check.tsv) · [error.txt](error.txt) · [invalid.sql](invalid.sql) · [records.sql](records.sql) · [setup.sql](setup.sql) · [structure.tsv](structure.tsv)

## Источники

[Условие в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1323664) · [Методичка](https://docs.google.com/document/d/1FrvHUfu6w3gMz0lb7zxgk9Zmp7Pbb7M9HcrrznXa4u4/edit) · [Внешние ключи](https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html) · [Dashboard](https://dev.mysql.com/doc/workbench/en/wb-performance-dashboard.html)

## Вывод

ON DELETE CASCADE удалил обе зависимые строки. ON UPDATE CASCADE перенёс ссылку на новый ID. ROLLBACK вернул исходные строки для повторной проверки.
