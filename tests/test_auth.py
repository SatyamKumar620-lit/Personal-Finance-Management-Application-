import os, sys, tempfile, importlib
from pathlib import Path

def setup_temp_db(tmp_path):
    db = tmp_path / 'test.db'
    os.environ['PF_DB'] = str(db)
    # Clear cached modules
    for mod in list(sys.modules.keys()):
        if mod.startswith('app.') or mod == 'db_init':
            del sys.modules[mod]
    # ensure modules pick up env var on import
    import db_init
    db_init.init_db(str(db))
    return db

def test_register_and_login(tmp_path):
    db = setup_temp_db(tmp_path)
    # import auth after PF_DB set
    import importlib
    auth = importlib.import_module('app.auth')
    # register and login
    assert auth.register('alice','secret123') is True
    uid = auth.login('alice','secret123')
    assert uid is not None
    assert auth.login('alice','wrong') is None
