USE simpledb;
START TRANSACTION;
SELECT resumeid, userid, title FROM resume ORDER BY resumeid;
DELETE FROM users WHERE id = 1;
SELECT COUNT(*) AS remaining FROM resume WHERE userid = 1;
UPDATE users SET id = 22 WHERE id = 2;
SELECT resumeid, userid, title FROM resume ORDER BY resumeid;
ROLLBACK;
