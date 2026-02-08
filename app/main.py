from fastapi import FastAPI
import os, psycopg

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://devuser:devpassword@postgres:5432/devdb")

def get_conn():
    return psycopg.connect(DATABASE_URL, autocommit=True)

app = FastAPI()

@app.get("/")
def get_root():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT version()""")
        return {"postgres_version": cur.fetchone() } 
