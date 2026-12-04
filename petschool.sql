CREATE DATABASE IF NOT EXISTS petschool
    CHARACTER SET utf8mb4;

USE petschool;

CREATE TABLE IF NOT EXISTS tutores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS pets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    especie VARCHAR(50) NOT NULL,
    tutor_id INT NOT NULL,
    FOREIGN KEY (tutor_id) REFERENCES tutores(id)
);

INSERT INTO tutores (id, nome)
VALUES
    (1, 'Ana'),
    (2, 'Bruno');

INSERT INTO pets (id, nome, especie, tutor_id)
VALUES
    (1, 'Luna', 'Cachorro', 1),
    (2, 'Mingau', 'Gato', 1),
    (3, 'Thor', 'Cachorro', 2);

    desc pets