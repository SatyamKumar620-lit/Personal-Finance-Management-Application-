import shutil, os

DB_PATH = os.environ.get('PF_DB', 'data/personal_finance.db')

def backup_db(backup_path=None):
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    backup_path = backup_path or (DB_PATH + '.bak')
    backup_dir = os.path.dirname(backup_path)
    if backup_dir:
        os.makedirs(backup_dir, exist_ok=True)
    shutil.copyfile(DB_PATH, backup_path)
    return backup_path

def restore_db(backup_path, db_path=None):
    if not os.path.exists(backup_path):
        raise FileNotFoundError(f"Backup file not found: {backup_path}")
    db_path = db_path or DB_PATH
    shutil.copyfile(backup_path, db_path)
    return db_path
