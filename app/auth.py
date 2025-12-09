import sqlite3
import os
import bcrypt

DB_PATH = os.environ.get("PF_DB", "data/personal_finance.db")

def register(username, password):
    if not username or not password:
        raise ValueError("username and password required")
    pw_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    conn = sqlite3.connect(DB_PATH)
    try:
        with conn:
            conn.execute('INSERT INTO users (username, password_hash) VALUES (?,?)',
                         (username, pw_hash))
    except sqlite3.IntegrityError:
        raise ValueError("Username already exists")
    finally:
        conn.close()
    return True

def login(username, password):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT id, password_hash FROM users WHERE username=?', (username,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    user_id, pw_hash = row
    if bcrypt.checkpw(password.encode(), pw_hash.encode()):
        return user_id
    return None
