import time, functools, logging, yaml, json, contextlib
from typing import Callable, Any, Dict
from .exceptions import PyFlowError

# timing decorator
def timing_decorator(fn: Callable) -> Callable:
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.time()
        try:
            return fn(*args, **kwargs)
        finally:
            end = time.time()
            logging.getLogger('pyflow').info(f"{fn.__name__} took {(end-start):.3f}s")
    return wrapper

# config loader (yaml or json)
def load_config(path: str) -> Dict[str, Any]:
    if path.endswith('.yaml') or path.endswith('.yml'):
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    elif path.endswith('.json'):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        raise PyFlowError('Unsupported config format')

# simple database context manager stub (for demo)
@contextlib.contextmanager
def db_connection(conn_info: dict):
    # In real world use psycopg2 / sqlalchemy connection here
    class DummyConn:
        def __init__(self): self.closed=False
        def commit(self): pass
        def rollback(self): pass
        def close(self): self.closed=True
    conn = DummyConn()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
