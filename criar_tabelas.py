import os
import psycopg
from dotenv import load_dotenv

#Carrega as variáveis do arquivo .env que está no mesma pasta
load_dotenv()

def conectar():
    """Função para conectar ao banco de dados PostgreSQL usando psycopg."""
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )
def criar_tabelas():
    sql_usuarios = """
    CREATE TABLE IF NOT EXISTS usuarios (
        id SERIAL PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        email VARCHAR(150) UNIQUE NOT NULL,
        senha_hash VARCHAR(255) NOT NULL,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

    sql_registro_ponto = """
    CREATE TABLE IF NOT EXISTS registro_ponto ( 
        id SERIAL PRIMARY KEY,
        usuario_id INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
        data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        observacao TEXT
    );
    """

    with conectar() as conn:
        with conn.cursor() as cur:
            cur.execute(sql_usuarios)
            cur.execute(sql_registro_ponto)
            conn.commit()
            print("Tabelas criadas (ou já existentes) com sucesso no PostgreSQL!")

if __name__ == "__main__":
    try:
        criar_tabelas()
    except Exception as e:
        print(f"Erro ao criar tabelas: {e}")