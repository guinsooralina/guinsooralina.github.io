SELECT DISTINCT c.first_name, c.phone
FROM clients c JOIN orders o USING (client_id)
WHERE o.order_id IN (
    SELECT order_id FROM items GROUP BY order_id HAVING COUNT(DISTINCT title) >= 2
);

SELECT DISTINCT o.staff_id
FROM orders o JOIN items i USING (order_id)
JOIN games g USING (title, maker)
WHERE g.min_age = 12;

SELECT DISTINCT c.surname, c.first_name
FROM clients c JOIN orders o USING (client_id)
JOIN items i USING (order_id) JOIN games g USING (title, maker)
WHERE g.min_players = 2 AND g.max_players = 6;
