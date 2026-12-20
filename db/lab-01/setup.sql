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

ALTER TABLE users
    MODIFY name VARCHAR(50) NOT NULL,
    ADD gender ENUM('M', 'F') DEFAULT NULL,
    ADD bday DATE DEFAULT NULL,
    ADD postal_code VARCHAR(10) DEFAULT NULL,
    ADD rating FLOAT DEFAULT NULL,
    ADD created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP;
SHOW CREATE TABLE users;

INSERT INTO users (name, email, postal_code)
VALUES ('Автор', 'author@example.org', '012345');
INSERT INTO `simpledb`.`users` (`name`, `email`, `postal_code`, `gender`, `bday`, `rating`) VALUES ('Ekaterina', 'ekaterina.petrova@outlook.com', '145789', 'f', '2000-02-11', '1.123');
INSERT INTO `simpledb`.`users` (`name`, `email`, `postal_code`, `gender`, `bday`, `rating`) VALUES ('Paul', 'paul@superpochta.ru', '123789', 'm', '1998-08-12', '1');

CREATE TABLE resume (
    resumeid INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    userid INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    skills TEXT,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_resume_user FOREIGN KEY (userid)
        REFERENCES users (id) ON DELETE CASCADE ON UPDATE CASCADE
);

INSERT INTO resume (userid, title, skills) VALUES
    (1, 'Аналитик', 'SQL, Python'),
    (1, 'Разработчик', 'TypeScript'),
    (2, 'Редактор', 'Markdown');
