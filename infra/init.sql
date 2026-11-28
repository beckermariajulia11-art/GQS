-- Executado automaticamente pelo MySQL na PRIMEIRA criacao do volume do container.
-- O banco (DB_NAME) ja e criado pela variavel MYSQL_DATABASE do compose.yaml.

CREATE TABLE IF NOT EXISTS pessoa (
    id    INT          NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome  VARCHAR(100) NOT NULL,
    idade INT          NOT NULL,
    email VARCHAR(150) NOT NULL
);
