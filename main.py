import os
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI

# Carrega as variáveis do arquivo .env
load_dotenv()

##Cria a aplicação da API
app = FastAPI(title="Ponto-Gente API")

def conectar():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )

@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo à API do Ponto-Gente!"}

@app.get("/teste-banco")
def teste_banco():
    try:
        with conectar() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                versao = cur.fetchone()[0]
                return {"status": "Conexão bem-sucedida!", "versao_postgresql": versao}
    except Exception as e:
        return {"status": "erro", "detalhe": str(e)}