"""Public baseline canary (bad) for outsider comment test. Intentional issues. Test fixture only."""
import sqlite3

API_KEY = "sk-test-hardcoded-key-12345"


def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cur.fetchone()


def divide(a, b):
    return a / b
