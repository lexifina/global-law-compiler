"""Narrow instrument-level crosswalk candidates. Keep every edition separate."""
import re

_CODES = {'regulation': 'R', 'directive': 'L', 'decision': 'D'}


def act_candidate(route: str) -> str | None:
    match = re.fullmatch(r'2:eu/(regulation|directive|decision)/([0-9]{4})/([0-9]{1,4})', route)
    if not match:
        return None
    kind, year, number = match.groups()
    return '3' + year + _CODES[kind] + number.zfill(4)
