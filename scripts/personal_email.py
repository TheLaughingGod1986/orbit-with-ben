"""Shared personal-address refusal for public studio records and posts."""
import re

DOMAINS = "gmail|googlemail|outlook|hotmail|live|icloud|yahoo|protonmail|proton"
# One pattern for git grep (extended regex) and for Python. The optional backslash catches an address written as a
# search pattern (its dot as backslash-dot), which eight old scripts held until 11 Nov 2026 and the plain pattern missed.
PATTERN = rf"[A-Za-z0-9._%+-]+@({DOMAINS})\\?\.(com|me|co\.uk)"
ADDRESS = re.compile(PATTERN)


REFUSAL = 'Personal email addresses are refused. Write "Ben\'s account" or the channel name instead.'

def refuse_personal_email(value):
    """Validate text, including nested text fields, without echoing the address."""
    if isinstance(value, str):
        if ADDRESS.search(value):
            raise ValueError(REFUSAL)
    elif isinstance(value, dict):
        for key, item in value.items():
            refuse_personal_email(key)
            refuse_personal_email(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            refuse_personal_email(item)
