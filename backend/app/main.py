import os
import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Learning API")
DB = os.getenv("DATABASE_URL", "postgresql://learning_user:learning_password@localhost:5432/learning_db")

class Item(BaseModel):
    name: str

def connect():
    return psycopg.connect(DB, connect_timeout=3)

def ensure_table(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name VARCHAR(200) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")

@app.get("/")
def root():
    return {"message": "Learning API", "docs": "/docs"}

@app.get("/api/health")
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
        return {"status": "ok", "database": "connected"}
    except Exception:
        raise HTTPException(status_code=503, detail="Database unavailable")

@app.get("/api/items")
def list_items():
    try:
        with connect() as conn:
            ensure_table(conn)
            rows = conn.execute("SELECT id, name FROM items ORDER BY id DESC").fetchall()
        return [{"id": r[0], "name": r[1]} for r in rows]
    except Exception:
        raise HTTPException(status_code=503, detail="Could not read items")

@app.post("/api/items")
def create_item(item: Item):
    name = item.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    try:
        with connect() as conn:
            ensure_table(conn)
            row = conn.execute("INSERT INTO items(name) VALUES (%s) RETURNING id, name", (name,)).fetchone()
        return {"id": row[0], "name": row[1]}
    except Exception:
        raise HTTPException(status_code=503, detail="Could not save item")
