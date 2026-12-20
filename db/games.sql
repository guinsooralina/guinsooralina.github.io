SET NAMES utf8mb4;
CREATE TEMPORARY TABLE clients (
    client_id CHAR(2) PRIMARY KEY, surname VARCHAR(40), first_name VARCHAR(40),
    birth DATE, phone VARCHAR(20), email VARCHAR(60) UNIQUE, address VARCHAR(80)
);
INSERT INTO clients VALUES
    ('К1','Петров','Архип',NULL,'8-904-237-56-37','arpetr@mail.ru','ул. Пионерская, 26-58'),
    ('К2','Швыркин','Михаил','1996-05-12','8-921-333-24-24','m.shvyrkin@gmail.com','ул. Васи Зайцева, 14-6');

CREATE TEMPORARY TABLE games (
    title VARCHAR(40), maker VARCHAR(40), min_players INT, max_players INT,
    min_age INT, PRIMARY KEY (title, maker)
);
INSERT INTO games VALUES
    ('Диксит','Libellud',3,6,8), ('Диксит','Asmodee',3,6,12),
    ('Монополия','Hasbro Inc.',2,6,8), ('Барбоскин','Asmodee',2,4,NULL);

CREATE TEMPORARY TABLE staff (
    staff_id CHAR(3) PRIMARY KEY, surname VARCHAR(40), first_name VARCHAR(40),
    patronymic VARCHAR(40), UNIQUE (surname, first_name, patronymic)
);
INSERT INTO staff VALUES
    ('С01','Петренко','Владимир','Кириллович'),
    ('С02','Веллингтон','Артур','Арутюнович');

CREATE TEMPORARY TABLE orders (
    order_id INT PRIMARY KEY, method VARCHAR(20), created DATETIME,
    staff_id CHAR(3), client_id CHAR(2), UNIQUE (created, client_id)
);
INSERT INTO orders VALUES
    (1,'Самовывоз','2016-09-12 16:12:30','С01','К1'),
    (2,'Самовывоз','2016-09-12 22:42:18','С01','К2'),
    (3,'Доставка','2016-09-13 10:01:23','С02','К2');

CREATE TEMPORARY TABLE items (
    order_id INT, title VARCHAR(40), maker VARCHAR(40), quantity INT,
    PRIMARY KEY (order_id, title, maker)
);
INSERT INTO items VALUES
    (1,'Диксит','Asmodee',1), (1,'Диксит','Libellud',1),
    (2,'Монополия','Hasbro Inc.',1), (3,'Диксит','Libellud',2),
    (3,'Монополия','Hasbro Inc.',4);
