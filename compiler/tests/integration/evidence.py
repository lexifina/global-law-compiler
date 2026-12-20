"""Independent check of a single span against the expected set of layers."""
if __package__:
    from .whole import span_ok
else:
    from whole import span_ok


def check(layers, span, load):
    if layers is None:
        return 'unbound'
    if not isinstance(span, list) or len(span) != 3 or not isinstance(span[0], str):
        return 'shape'
    key, start, end = span
    if key not in layers:
        return 'layer'
    blob = load(key)
    if blob is None:
        return 'bytes'
    return 'ok' if span_ok(blob, start, end) else 'bounds'
