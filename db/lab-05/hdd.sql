CREATE DATABASE inventory CHARACTER SET utf8mb4;
USE inventory;

CREATE TABLE manufacturers (
    manufacturer VARCHAR(80) PRIMARY KEY,
    website VARCHAR(255) NOT NULL
);

CREATE TABLE models (
    model VARCHAR(80) PRIMARY KEY,
    manufacturer VARCHAR(80) NOT NULL,
    capacity_gb INT UNSIGNED NOT NULL CHECK (capacity_gb > 0),
    rpm INT UNSIGNED CHECK (rpm > 0),
    interface VARCHAR(40),
    FOREIGN KEY (manufacturer) REFERENCES manufacturers (manufacturer)
);

CREATE TABLE disks (
    serial VARCHAR(80) PRIMARY KEY,
    model VARCHAR(80) NOT NULL,
    purchased DATE NOT NULL,
    failed DATE,
    comments TEXT,
    CHECK (failed IS NULL OR failed >= purchased),
    FOREIGN KEY (model) REFERENCES models (model)
);

CREATE TEMPORARY TABLE original (
    serial VARCHAR(80) PRIMARY KEY, model VARCHAR(80), manufacturer VARCHAR(80),
    website VARCHAR(255), capacity_gb INT, rpm INT, interface VARCHAR(40),
    purchased DATE, failed DATE, comments TEXT
);
INSERT INTO original VALUES
    ('A01','H1','Atlas','https://atlas.example',1000,7200,'SATA',
     '2024-01-10',NULL,NULL),
    ('A02','H1','Atlas','https://atlas.example',1000,7200,'SATA',
     '2024-01-12','2026-02-11','Отказ двигателя'),
    ('A03','H2','Atlas','https://atlas.example',2000,5400,'SATA',
     '2025-05-15',NULL,'Архив'),
    ('B01','J1','Orion','https://orion.example',4000,7200,'SAS',
     '2025-06-01',NULL,NULL);

INSERT INTO manufacturers SELECT DISTINCT manufacturer, website FROM original;
INSERT INTO models SELECT DISTINCT model, manufacturer, capacity_gb, rpm, interface FROM original;
INSERT INTO disks SELECT serial, model, purchased, failed, comments FROM original;

CREATE VIEW restored AS
SELECT serial, model, manufacturer, website, capacity_gb, rpm, interface,
       purchased, failed, comments
FROM disks NATURAL JOIN models NATURAL JOIN manufacturers;

SELECT * FROM restored ORDER BY serial;
SELECT COUNT(*) AS missing FROM (
    SELECT * FROM original EXCEPT SELECT * FROM restored
) AS lost_rows;
SELECT COUNT(*) AS extra FROM (
    SELECT * FROM restored EXCEPT SELECT * FROM original
) AS extra_rows;
