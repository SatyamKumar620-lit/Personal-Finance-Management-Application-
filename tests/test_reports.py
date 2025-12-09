import os, sys, importlib

def test_monthly_and_yearly(tmp_path):
    db = tmp_path / 'test3.db'
    os.environ['PF_DB'] = str(db)
    
    # Clear cached modules
    for mod in list(sys.modules.keys()):
        if mod.startswith('app.') or mod == 'db_init':
            del sys.modules[mod]
    
    import db_init; db_init.init_db(str(db))
    auth = importlib.import_module('app.auth')
    tx = importlib.import_module('app.transactions')
    rep = importlib.import_module('app.reports')
    auth.register('c','p')
    uid = auth.login('c','p')
    tx.add_transaction(uid,'income',2000,'salary','2024-12-01')
    tx.add_transaction(uid,'expense',500,'food','2024-12-02')
    m = rep.monthly_report(uid,2024,12)
    assert 'income' in m['totals'] or 'expense' in m['totals']
    y = rep.yearly_summary(uid,2024)
    assert isinstance(y, dict)
