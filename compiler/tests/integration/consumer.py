"""Occurrence-key screen for final citation payloads, never the AST itself."""
import re

_TOKEN = re.compile(r'(?<!\w)n:[0-9a-f]{64}(?![0-9a-f])')


def leaks(value, path='$'):
    """Report JSON paths only. Inspect both field names and nested values."""
    if isinstance(value, dict):
        for key, item in value.items():
            if _TOKEN.search(key):
                yield path + '.<key>'
                child = path + '.<key>'
            else:
                child = path + '.' + key
            if key in ('occurrence_key', 'node_key'):
                yield child
            else:
                yield from leaks(item, child)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from leaks(item, f'{path}[{i}]')
    elif isinstance(value, str) and _TOKEN.search(value):
        yield path
