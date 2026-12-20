"""Locate XML element addresses independently of the publisher scanner.

Offsets are compared on the ordered non-whitespace stream; this does not
replace the separate byte replay check, which includes whitespace.
"""
import unicodedata
import xml.etree.ElementTree as ET


def compact(s):
    return "".join(unicodedata.normalize("NFC", s or "").split())


def interval(text, start, end):
    if not 0 <= start <= end <= len(text):
        raise ValueError("outside text")
    return tuple(len(compact(text[:i].decode())) for i in (start, end))


def projection(raw):
    pieces, elements = [], []
    pos = 0

    def append(s):
        nonlocal pos
        chunk = compact(s)
        pieces.append(chunk)
        pos += len(chunk)

    def visit(node):
        start = pos
        append(node.text)
        for child in node:
            visit(child)
            append(child.tail)
        elements.append((node.tag.split("}")[-1], start, pos))

    visit(ET.fromstring(raw))
    return "".join(pieces), elements
