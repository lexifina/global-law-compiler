"""Check sampled page pointers against held bytes and a fresh text reading.

Single-stream, one-segment-per-node spot only. Inputs are supplied independently
of the parser. This neither labels headings nor scores a corpus or release.
"""
from unicodedata import normalize
from spot import sha, _partition


def _page(chunk):
    lines = chunk.decode('utf-8').replace('\r\n', '\n').replace('\r', '\n').split('\n')
    cleaned = []
    for line in lines:
        s = ''.join(c if c == '\t' or (ord(c) >= 32 and ord(c) != 127) else ' '
                    for c in line)
        cleaned.append(normalize('NFC', s.rstrip(' \t')))
    payload = '\n'.join(cleaned).strip('\n')
    return (payload + '\n').encode() if payload.strip() else b''


def inspect_pages(*, original, source_blob, source_sha, text, text_sha, pages,
                  reading, mapping, blank, segments):
    if original != source_blob or sha(original) != source_sha or sha(text) != text_sha:
        raise ValueError('digest or source mismatch')
    chunks = reading.split(b'\f')
    if chunks.pop() or len(chunks) != pages or not pages:
        raise ValueError('page count or delimiter')
    body = bytearray()
    spans, empty = [], []
    for page, chunk in enumerate(chunks, 1):
        part = _page(chunk)
        if not part:
            empty.append(page)
            continue
        spans.append([page, len(body), len(body) + len(part)])
        body.extend(part)
    if body != text or spans != mapping or empty != blank:
        raise ValueError('text, page map or empty page differs')
    if _partition(text, [(a, b) for a, b, _ in segments]) != text:
        raise ValueError('registered stream differs')
    for a, b, pair in segments:
        hits = [p for p, x, y in spans if a < y and b > x]
        if not hits or [hits[0], hits[-1]] != pair:
            raise ValueError('segment page pointer')
    return len(body), len(chunks), len(segments)
