import sqlite3
import os

DB_PATH = os.environ.get("PF_DB", "data/personal_finance.db")

def add_transaction(user_id, ttype, amount, category, date, note=None):
    if ttype not in ('income','expense'):
        raise ValueError('type must be "income" or "expense"')
    if amount <= 0:
        raise ValueError('amount must be positive')
    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.execute('''
        INSERT INTO transactions (user_id,type,amount,category,date,note)
        VALUES (?,?,?,?,?,?)
        ''', (user_id, ttype, amount, category, date, note))
    conn.close()

def list_transactions(user_id, start_date=None, end_date=None, category=None):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    sql = 'SELECT id,type,amount,category,date,note FROM transactions WHERE user_id=?'
    params = [user_id]
    if start_date:
        sql += ' AND date>=?'
        params.append(start_date)
    if end_date:
        sql += ' AND date<=?'
        params.append(end_date)
    if category:
        sql += ' AND category=?'
        params.append(category)
    sql += ' ORDER BY date DESC'
    cur.execute(sql, params)
    rows = cur.fetchall()
    conn.close()
    return rows

def update_transaction(tx_id, **fields):
    allowed = {'type','amount','category','date','note'}
    set_parts = []
    vals = []
    for k,v in fields.items():
        if k not in allowed:
            continue
        set_parts.append(f"{k}=?")
        vals.append(v)
    if not set_parts:
        return False
    vals.append(tx_id)
    sql = 'UPDATE transactions SET ' + ','.join(set_parts) + ' WHERE id=?'
    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.execute(sql, vals)
    conn.close()
    return True

def delete_transaction(tx_id):
    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.execute('DELETE FROM transactions WHERE id=?', (tx_id,))
    conn.close()
    return True
