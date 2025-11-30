import os, sqlite3
from pyflow.loaders import SQLiteLoader
def test_sqlite_loader(tmp_path):
    db = str(tmp_path / 'db.sqlite')
    loader = SQLiteLoader({'database': db})
    rows = [{'a':'1','b':'2'},{'a':'3','b':'4'}]
    loader.load(rows, table_name='t')
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute('select count(1) from t')
    assert cur.fetchone()[0]==2
    conn.close()
