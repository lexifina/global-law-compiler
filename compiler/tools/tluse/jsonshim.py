"""orjson when available, else the standard library with the same three calls."""
try:
    import orjson as _o
    loads, OPT_INDENT_2 = _o.loads, _o.OPT_INDENT_2

    def dumps(x, option=0):
        return _o.dumps(x, option=option)
except ImportError:  # minimal venv
    import json as _j
    OPT_INDENT_2 = 1

    def loads(b):
        return _j.loads(b)

    def dumps(x, option=0):
        return _j.dumps(x, ensure_ascii=False, indent=2 if option else None).encode()
