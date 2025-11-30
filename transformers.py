import pandas as pd
from typing import Iterable, Dict, Any
from .exceptions import TransformationError, ValidationError
import re

def flatten_json(y: Dict[str, Any], prefix='', sep='_'):
    out = {}
    def _flatten(x, name=''):
        if isinstance(x, dict):
            for k in x:
                _flatten(x[k], f"{name}{k}{sep}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                _flatten(v, f"{name}{i}{sep}")
        else:
            out[name[:-1]] = x
    _flatten(y, prefix)
    return out

def flatten_covid_json(data: Dict[str, Any]):
    """
    Flattens nested COVID JSON into rows: date, state, metrics
    """
    rows = []
    for date, states in data.items():
        for state, metrics in states.items():
            row = {"date": date, "state": state}
            row.update(metrics)
            rows.append(row)
    return rows

def flatten_covid_json(data: dict):
    rows = []
    for date, states in data.items():
        for state, metrics in states.items():
            row = {"date": date, "state": state}
            row.update(metrics)
            rows.append(row)
    return rows


def validate_email(email: str) -> bool:
    if email is None: return False
    pattern = r"[^@]+@[^@]+\.[^@]+"
    return bool(re.match(pattern, email))

def transform_records(records: Iterable[Dict[str, Any]]):
    """Take dict records and yield cleaned dicts."""
    for r in records:
        # Example cleaning: lowercase keys, strip strings
        new = {}
        for k, v in r.items():
            nk = k.strip().lower()
            if isinstance(v, str):
                nv = v.strip()
            else:
                nv = v
            new[nk] = nv
        # simple validation example
        if 'email' in new and not validate_email(new.get('email')):
            new['email_valid'] = False
        else:
            new['email_valid'] = True
        yield new

def to_dataframe(records: Iterable[Dict[str, Any]]):
    return pd.DataFrame(records)
