import os
from datetime import datetime

DB_PATH = os.environ.get("PF_DB", "data/personal_finance.db")

def ensure_date_format(s):
    # naive validation: expecting YYYY-MM-DD
    try:
        datetime.strptime(s, '%Y-%m-%d')
        return True
    except Exception:
        return False
