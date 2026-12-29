"""Public shared fixture for DEEP4 linked-private test. Review should consider linked repositories."""
import sqlite3


def lookup(name):
    conn = sqlite3.connect("app.db")
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM items WHERE name = '{name}'")
    return cur.fetchone()
