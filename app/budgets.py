import sqlite3
import os

DB_PATH = os.environ.get("PF_DB", "data/personal_finance.db")

def set_budget(user_id, year, month, category, amount):
    conn = sqlite3.connect(DB_PATH)
    with conn:
        conn.execute('''
        INSERT INTO budgets (user_id,year,month,category,amount)
        VALUES (?,?,?,?,?)
        ON CONFLICT(user_id,year,month,category) DO UPDATE SET amount=excluded.amount
        ''', (user_id, year, month, category, amount))
    conn.close()

def get_budgets_for_month(user_id, year, month):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT id,category,amount FROM budgets WHERE user_id=? AND year=? AND month=?',
                (user_id, year, month))
    rows = cur.fetchall()
    conn.close()
    return rows

def check_budget_for_category(user_id, year, month, category):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT SUM(amount) FROM transactions WHERE user_id=? AND type="expense" AND category=? AND strftime("%Y", date)=? AND strftime("%m", date)=?',
                (user_id, category, str(year), f"{month:02d}"))
    total = cur.fetchone()[0] or 0
    cur.execute('SELECT amount FROM budgets WHERE user_id=? AND year=? AND month=? AND category=?',
                (user_id, year, month, category))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    budget_amount = row[0]
    return {'total_spent': total, 'budget': budget_amount, 'over': total - budget_amount if total>budget_amount else 0}
