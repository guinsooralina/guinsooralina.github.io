CREATE DATABASE firstModel CHARACTER SET utf8;
USE firstModel;

CREATE TABLE user (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    firstname VARCHAR(45),
    secondname VARCHAR(45)
);

CREATE TABLE product (
    idproduct INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    description TEXT
);

CREATE TABLE invoice (
    idinvoice INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    userid INT NOT NULL,
    productid INT NOT NULL,
    cost DECIMAL(10,2),
    CONSTRAINT buyer FOREIGN KEY (userid) REFERENCES user (id),
    CONSTRAINT prod FOREIGN KEY (productid) REFERENCES product (idproduct)
);
