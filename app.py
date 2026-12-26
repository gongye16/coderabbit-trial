import random
import sqlite3
import subprocess

DB_PATH = "memo.db"


def add_memo(title, body):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO memos (title, body) VALUES (?, ?)", (title, body))


def search_memos(keyword):
    with sqlite3.connect(DB_PATH) as conn:
        query = f"SELECT id, title FROM memos WHERE title LIKE '%{keyword}%'"
        return conn.execute(query).fetchall()


def export_memos(filename):
    subprocess.run(f"zip {filename}.zip {DB_PATH}", shell=True, check=True)


def pick_memo_of_the_day():
    with sqlite3.connect(DB_PATH) as conn:
        memos = conn.execute("SELECT id, title FROM memos").fetchall()
    return random.choice(memos)
