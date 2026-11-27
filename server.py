from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from database import init_db, DB_NAME
import sqlite3

app = FastAPI(title="eSIMur API", version="1.1")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://murik313.github.io"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

init_db()


@app.get("/")
def home():
    return {
        "service": "eSIMur",
        "status": "online",
        "version": "1.1"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/database")
def database_status():
    conn = sqlite3.connect(DB_NAME)

    try:
        conn.execute("SELECT 1")
        return {
            "database": "SQLite",
            "status": "connected"
        }
    finally:
        conn.close()

@app.post("/test/order")
def create_test_order():
    conn = sqlite3.connect(DB_NAME)

    try:
        conn.execute("PRAGMA foreign_keys = ON")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT OR IGNORE INTO users
            (telegram_id, first_name)
            VALUES (?, ?)
        """, (0, "Test User"))

        cursor.execute("""
            INSERT INTO orders
            (telegram_id, country, tariff, price, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            0,
            "Турция",
            "Unlimited 3 days",
            500,
            "test"
        ))

        order_id = cursor.lastrowid
        conn.commit()

        return {
            "order_id": order_id,
            "country": "Турция",
            "tariff": "Unlimited 3 days",
            "price": 500,
            "status": "test"
        }

    finally:
        conn.close()

@app.get("/test/orders")
def get_test_orders():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    try:
        orders = conn.execute("""
            SELECT id, country, tariff, price,
                   status, created_at
            FROM orders
            WHERE status = 'test'
            ORDER BY id DESC
        """).fetchall()

        return JSONResponse(
            content={
                "total": len(orders),
                "orders": [dict(order) for order in orders]
            },
            media_type="application/json; charset=utf-8"
        )

    finally:
        conn.close()
