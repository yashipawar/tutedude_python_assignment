import re
from typing import Optional

def is_email(s: Optional[str]) -> bool:
    if not s: return False
    return bool(re.match(r"[^@]+@[^@]+\.[^@]+", s))

def is_phone(s: Optional[str]) -> bool:
    if not s: return False
    return bool(re.sub(r"\D", '', s)).__bool__()
