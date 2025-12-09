import os, sys, importlib

def test_backup_restore(tmp_path):
    db = tmp_path / 'test5.db'
    os.environ['PF_DB'] = str(db)
    
    # Clear cached modules
    for mod in list(sys.modules.keys()):
        if mod.startswith('app.') or mod == 'db_init':
            del sys.modules[mod]
    
    import db_init; db_init.init_db(str(db))
    auth = importlib.import_module('app.auth')
    tx = importlib.import_module('app.transactions')
    backup = importlib.import_module('app.backup')
    
    auth.register('user','pass')
    uid = auth.login('user','pass')
    tx.add_transaction(uid,'income',5000,'salary','2025-01-01')
    
    backup_path = str(tmp_path / 'backup.db')
    result = backup.backup_db(backup_path)
    assert os.path.exists(result)
    
    tx.add_transaction(uid,'expense',100,'food','2025-01-02')
    assert len(tx.list_transactions(uid)) == 2
    
    backup.restore_db(backup_path)
    assert len(tx.list_transactions(uid)) == 1
