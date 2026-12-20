CREATE DATABASE store CHARACTER SET utf8mb4;
USE store;

CREATE TABLE settings (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    host VARCHAR(45), db VARCHAR(45), user VARCHAR(45), password VARCHAR(45)
);

CREATE TABLE users (
    id INT NOT NULL AUTO_INCREMENT,
    fio VARCHAR(255) NOT NULL,
    login VARCHAR(255), password VARCHAR(255), e_mail VARCHAR(255), type VARCHAR(45),
    PRIMARY KEY (id, fio), UNIQUE (id)
);

CREATE TABLE Shops (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255), address VARCHAR(255), tel VARCHAR(100),
    site VARCHAR(100), email VARCHAR(100)
);

CREATE TABLE product_type (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255)
);

CREATE TABLE Products (
    id INT NOT NULL AUTO_INCREMENT,
    shop_id INT NOT NULL,
    type_id INT NOT NULL,
    brand VARCHAR(255), model VARCHAR(255), data TINYTEXT, img VARCHAR(255),
    price VARCHAR(45), warranty VARCHAR(45),
    PRIMARY KEY (id, shop_id, type_id),
    UNIQUE (id, shop_id),
    CONSTRAINT fk_shop FOREIGN KEY (shop_id) REFERENCES Shops (id),
    CONSTRAINT fk_type FOREIGN KEY (type_id) REFERENCES product_type (id)
);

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

CREATE TABLE Deliveries (
    order_id INT NOT NULL,
    fio INT NOT NULL,
    address VARCHAR(255), time VARCHAR(45), date DATE, confirm BOOL,
    PRIMARY KEY (order_id, fio),
    CONSTRAINT fk_order FOREIGN KEY (order_id, fio) REFERENCES Orders (id, fio)
);
