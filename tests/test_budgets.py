import os, sys, importlib

def test_budgets(tmp_path):
    db = tmp_path / 'test4.db'
    os.environ['PF_DB'] = str(db)
    
    # Clear cached modules
    for mod in list(sys.modules.keys()):
        if mod.startswith('app.') or mod == 'db_init':
            del sys.modules[mod]
    
    import db_init; db_init.init_db(str(db))
    auth = importlib.import_module('app.auth')
    tx = importlib.import_module('app.transactions')
    bd = importlib.import_module('app.budgets')
    auth.register('d','p')
    uid = auth.login('d','p')
    bd.set_budget(uid,2025,1,'food',300)
    tx.add_transaction(uid,'expense',100,'food','2025-01-05')
    res = bd.check_budget_for_category(uid,2025,1,'food')
    assert res is not None and res['total_spent'] == 100
