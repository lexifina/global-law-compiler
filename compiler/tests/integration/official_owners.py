"""Measure exact typed decision aliases; retain no raw identifiers in reports."""
import hashlib
import json


def _key(court, alias):
    text = json.dumps([court, alias], ensure_ascii=False, separators=(',', ':'),
                      sort_keys=True, allow_nan=False)
    return hashlib.sha256(text.encode()).digest()


class OfficialOwners:
    """Diagnostic only. Even a singleton requires positive binding evidence."""

    def __init__(self):
        self._first = {}
        self._many = {}
        self._extra_dates = {}
        self._same_day = set()

    def add(self, court, alias, owner, date):
        k = _key(court, alias)
        first, day = self._first.setdefault(k, (owner, date))
        if first != owner:
            self._many.setdefault(k, {first}).add(owner)
        if date:
            if date == day:
                if owner != first:
                    self._same_day.add(k)
            elif self._extra_dates.setdefault((k, date), owner) != owner:
                self._same_day.add(k)
        return k

    def unique(self, court, alias):
        k = _key(court, alias)
        if k not in self._many and k in self._first:
            return self._first[k][0]
        return None

    def conflicts(self):
        return {k: set(v) for k, v in self._many.items()}

    def same_day(self):
        return self._same_day.copy()
