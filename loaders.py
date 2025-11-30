import sqlite3, os, math
from typing import Iterable, Dict, Any
from .utils import timing_decorator
from .exceptions import LoadError

class BaseLoader:
    def __init__(self, conn_info: dict):
        self.conn_info = conn_info

    def load(self, rows: Iterable[Dict[str, Any]]):
        raise NotImplementedError

class SQLiteLoader(BaseLoader):
    @timing_decorator
    def load(self, rows: Iterable[Dict[str, Any]], table_name: str = 'pyflow_data', batch_size: int = 1000):
        db_path = self.conn_info.get('database', ':memory:')
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        first = True
        cols = None
        batch = []
        for r in rows:
            if first:
                cols = list(r.keys())
                placeholders = ','.join('?' for _ in cols)
                create = f"CREATE TABLE IF NOT EXISTS {table_name} ({', '.join([c+' TEXT' for c in cols])})"
                cur.execute(create)
                first = False
            batch.append(tuple(str(r.get(c, '')) for c in cols))
            if len(batch) >= batch_size:
                cur.executemany(f"INSERT INTO {table_name} ({', '.join(cols)}) VALUES ({placeholders})", batch)
                conn.commit()
                batch = []
        if batch:
            cur.executemany(f"INSERT INTO {table_name} ({', '.join(cols)}) VALUES ({placeholders})", batch)
            conn.commit()
        conn.close()
