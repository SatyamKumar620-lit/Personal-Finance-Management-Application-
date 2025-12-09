import os, sys, tempfile, importlib

def setup_db(tmp_path):
    db = tmp_path / 'test2.db'
    os.environ['PF_DB'] = str(db)
    # Clear cached modules
    for mod in list(sys.modules.keys()):
        if mod.startswith('app.') or mod == 'db_init':
            del sys.modules[mod]
    import db_init; db_init.init_db(str(db))
    return db

def test_add_list_update_delete(tmp_path):
    db = setup_db(tmp_path)
    tx = importlib.import_module('app.transactions')
    auth = importlib.import_module('app.auth')
    # create a user
    auth.register('bob','p')
    uid = auth.login('bob','p')
    tx.add_transaction(uid,'income',1000,'salary','2025-01-05','jan salary')
    rows = tx.list_transactions(uid)
    assert len(rows) == 1
    tx_id = rows[0][0]
    tx.update_transaction(tx_id, amount=1200)
    rows2 = tx.list_transactions(uid)
    assert rows2[0][2] == 1200
    tx.delete_transaction(tx_id)
    assert tx.list_transactions(uid) == []
