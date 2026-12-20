"""Local source-byte spot evidence only, never a substitute for release gates."""
from hashlib import sha256
from unicodedata import normalize
from xml.etree.ElementTree import fromstring


def sha(data):
    return sha256(data).hexdigest()


def _compact(text):
    return ''.join(normalize('NFC', text).split())


def _partition(data, parts):
    # A nested span refines an envelope. Check every endpoint independently;
    # retain the envelope's interstitial bytes once, not once per ancestor.
    stack, pieces = [], []
    cursor = 0
    for lo, hi in sorted(parts, key=lambda pair: (pair[0], -pair[1])):
        if not 0 <= lo < hi <= len(data):
            raise ValueError('invalid endpoints')
        while stack and stack[-1] <= lo:
            end = stack.pop()
            pieces.append(data[cursor:end])
            cursor = end
        if stack and hi > stack[-1]:
            raise ValueError('crossing intervals')
        gap = data[cursor:lo]
        if not stack and gap.decode().strip():
            raise ValueError('missing outer bytes')
        pieces.append(gap)
        stack.append(hi)
        cursor = lo
    if not stack or data[stack[0]:].decode().strip():
        raise ValueError('missing tail')
    for end in reversed(stack):
        pieces.append(data[cursor:end])
        cursor = end
    pieces.append(data[cursor:])
    return ''.join(p.decode('utf-8') for p in pieces).encode('utf-8')


def inspect_stream(original, source_blob, source_hash, text_blob, text_hash, method, parts):
    """Compare one registered stream with independently supplied held bytes."""
    if original != source_blob or sha(original) != source_hash or sha(text_blob) != text_hash:
        raise ValueError('held or registered digest mismatch')
    replay = _partition(text_blob, parts)
    if method == 'as_received':
        if original != replay:
            raise ValueError('source differs')
        return len(replay), 'raw'
    if method == 'markup_stripped':
        if _compact(''.join(fromstring(original).itertext())) != _compact(replay.decode()):
            raise ValueError('nonspace XML content differs')
        return len(replay), 'xml-nonspace'
    raise ValueError('unsupported derivation')
