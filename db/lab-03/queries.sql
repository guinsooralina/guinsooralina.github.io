SELECT DISTINCT c.address
FROM clients c JOIN orders o USING (client_id)
WHERE o.method = 'Доставка';

WITH ranked AS (
    SELECT title, maker, DENSE_RANK() OVER (ORDER BY max_players DESC) AS place
    FROM games
)
SELECT title, maker FROM ranked WHERE place = 1 ORDER BY title, maker;

SELECT staff_id FROM orders GROUP BY staff_id HAVING COUNT(*) = 1;
