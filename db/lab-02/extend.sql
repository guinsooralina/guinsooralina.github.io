USE store;
ALTER TABLE settings ADD environment VARCHAR(20), ADD enabled BOOL;
ALTER TABLE users ADD city VARCHAR(60), ADD active BOOL;
ALTER TABLE Shops ADD city VARCHAR(60), ADD pickup BOOL;
ALTER TABLE product_type ADD slug VARCHAR(40), ADD visible BOOL;
ALTER TABLE Products ADD sku VARCHAR(30), ADD stock INT UNSIGNED;
ALTER TABLE Orders ADD status VARCHAR(30), ADD note VARCHAR(100);
ALTER TABLE Deliveries ADD courier VARCHAR(30), ADD fee DECIMAL(8,2);

INSERT INTO settings (id, host, db, environment, enabled) VALUES
    (1, 'localhost', 'store', 'local', 1), (2, 'localhost', 'test', 'test', 0);
INSERT INTO users (id, fio, login, city, active) VALUES
    (1, 'Иванова Алина Даниловна', '1155283', 'Санкт-Петербург', 1),
    (2, 'Петров Архип', NULL, 'Псков', 1);
INSERT INTO Shops (id, name, city, pickup) VALUES
    (1, 'Полка', 'Санкт-Петербург', 1), (2, 'Партия', 'Псков', 0);
INSERT INTO product_type (id, name, slug, visible) VALUES
    (1, 'Стратегии', 'strategy', 1), (2, 'Ассоциации', 'association', 1);
INSERT INTO Products (id, shop_id, type_id, model, sku, stock) VALUES
    (1, 1, 1, 'Монополия', 'M-01', 6), (2, 2, 2, 'Диксит', 'D-02', 4);
INSERT INTO Orders (id, shop_id, product_id, fio, date, quantity, status, note) VALUES
    (1, 1, 1, 1, '2026-04-10', 2, 'Отправлен', 'До 18 часов'),
    (2, 2, 2, 2, '2026-04-11', 1, 'Принят', 'После 12 часов');
INSERT INTO Deliveries (order_id, fio, date, courier, fee) VALUES
    (1, 1, '2026-04-11', 'А1', 200), (2, 2, '2026-04-12', 'Б2', 300);

SELECT o.id, u.fio, s.name, p.model, t.name AS category, o.quantity, d.fee
FROM Orders o JOIN users u ON u.id = o.fio
JOIN Shops s ON s.id = o.shop_id
JOIN Products p ON p.id = o.product_id AND p.shop_id = o.shop_id
JOIN product_type t ON t.id = p.type_id
JOIN Deliveries d ON d.order_id = o.id AND d.fio = o.fio;

START TRANSACTION;
DELETE FROM Deliveries WHERE order_id = 1 AND fio = 1;
DELETE FROM Orders WHERE id = 1 AND fio = 1;
DELETE FROM Products WHERE id = 1 AND shop_id = 1;
SELECT (SELECT COUNT(*) FROM Products) AS products,
       (SELECT COUNT(*) FROM Orders) AS orders,
       (SELECT COUNT(*) FROM Deliveries) AS deliveries;
ROLLBACK;
