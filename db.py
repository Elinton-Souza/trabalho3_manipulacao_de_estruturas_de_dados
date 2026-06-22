import psycopg2


DB_CONFIG = {
    "host": "ep-steep-unit-ac2ngyo8-pooler.sa-east-1.aws.neon.tech",
    "dbname": "neondb",
    "user": "neondb_owner",
    "password": "npg_miQCxo4dOtY2",
    "port": "5432",
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def ensure_schema():
    with get_connection() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS apostas (
                    id SERIAL PRIMARY KEY,
                    nome VARCHAR(255) NOT NULL,
                    selecao VARCHAR(255) NOT NULL,
                    valor DECIMAL(10, 2) CHECK (valor >= 10)
                )
                """
            )