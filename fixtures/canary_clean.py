"""Public baseline canary (clean) for outsider comment test. Parameterized query, guarded division."""
import os
import sqlite3


def get_user(user_id: int):
    conn = sqlite3.connect(os.environ.get("APP_DB", "app.db"))
    try:
        cur = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,))
        return cur.fetchone()
    finally:
        conn.close()


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b
