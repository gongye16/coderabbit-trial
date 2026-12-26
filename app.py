import sqlite3

DB_PATH = "memo.db"


def add_memo(title, body):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO memos (title, body) VALUES (?, ?)", (title, body))
