import sqlite3
import os
from collections import defaultdict

DB_PATH = os.environ.get("PF_DB", "data/personal_finance.db")

def monthly_report(user_id, year, month):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
    SELECT type, SUM(amount) FROM transactions
    WHERE user_id=? AND strftime('%Y', date)=? AND strftime('%m', date)=?
    GROUP BY type
    ''', (user_id, str(year), f"{month:02d}"))
    totals = {row[0]: row[1] for row in cur.fetchall()}
    cur.execute('''
    SELECT category, type, SUM(amount) FROM transactions
    WHERE user_id=? AND strftime('%Y', date)=? AND strftime('%m', date)=?
    GROUP BY category, type
    ''', (user_id, str(year), f"{month:02d}"))
    cat = defaultdict(lambda: {'income':0,'expense':0})
    for category, ttype, s in cur.fetchall():
        cat[category][ttype] = s
    conn.close()
    return {'totals': totals, 'by_category': dict(cat)}

def yearly_summary(user_id, year):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
    SELECT strftime('%m', date) as month, type, SUM(amount) FROM transactions
    WHERE user_id=? AND strftime('%Y', date)=?
    GROUP BY month, type ORDER BY month
    ''', (user_id, str(year)))
    rows = cur.fetchall()
    conn.close()
    # transform into dict of months
    months = {}
    for m, ttype, s in rows:
        m_int = int(m)
        months.setdefault(m_int, {})[ttype] = s
    return months
