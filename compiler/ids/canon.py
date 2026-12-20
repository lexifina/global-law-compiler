"""Pinned encodings: the hash form, text normalisation, canonical JSON, key prefixes and
the exact written forms of digests, minted keys, dates and times. Nothing here reads the
clock, the locale or the file system."""
import datetime
import hashlib
from collections.abc import Mapping, MappingView, Set
import json
import re
import struct
import unicodedata

HASH_ENCODING = "glc-hash/1"
UNICODE_VERSION = "15.0.0"
# Unicode White_Space (PropList, version 15.0.0), written out so that the rule does not
# depend on the running interpreter. U+001C to U+001F are NOT in it and are kept.
_WS = "\u0009-\u000d\u0020\u0085\u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000"
_WS_RUN = re.compile("[" + _WS + "]+")
_HEX64 = re.compile(r"[0-9a-f]{64}")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
B32 = "0123456789abcdefghjkmnpqrstvwxyz"
_MINTED = re.compile("([wxp]):([" + B32 + "]{7,})([0-9a-f]{2})")

# One prefix per key kind. Source and text keys are bare SHA-256 digests of bytes.
HASHED = {"acquisition": "q", "rendition": "m", "tree": "t", "node": "n", "content": "c",
          "subtree": "b", "pexpr": "e", "run": "r", "manifest": "g", "tombstone": "z",
          "lineage": "l"}
MINTED = {"work": "w", "expression": "x", "provision": "p"}


class IdentityError(Exception):
    """A breach of the contract. `code` is stable and is what tests and logs match on."""

    def __init__(self, code, message=""):
        super().__init__(f"{code}: {message}" if message else code)
        self.code = code


def ordered(seq, code, what):
    """Read an ordered argument exactly once into a tuple. A set, a mapping or one of its
    views has no order that belongs to the content, and a bare string is not a list:
    all are rejected before anything is read. Lists, tuples and one-pass iterators pass."""
    if isinstance(seq, (Set, Mapping, MappingView, str, bytes, bytearray)):
        raise IdentityError(code, what + " (an ordered list, not " + type(seq).__name__ + ")")
    try:
        return tuple(seq)
    except TypeError:
        raise IdentityError(code, what)


def check_runtime():
    """Refuse to hash text under another Unicode version than the pinned one."""
    if unicodedata.unidata_version != UNICODE_VERSION:
        raise IdentityError("unicode_version", f"runtime {unicodedata.unidata_version}, pinned {UNICODE_VERSION}")


def _part(p):
    if type(p) is int:
        return str(p).encode("ascii")
    if type(p) is str:
        if not unicodedata.is_normalized("NFC", p):
            raise IdentityError("not_nfc", "a hashed string must be NFC")
        try:
            return p.encode("utf-8")
        except UnicodeEncodeError:
            raise IdentityError("bad_part", "a hashed string must be well-formed Unicode")
    if type(p) in (bytes, bytearray):
        return bytes(p)
    raise IdentityError("bad_part", type(p).__name__)


def digest(domain, parts):
    """SHA-256 over: encoding tag, NUL, the domain and every part, each length-prefixed.
    Bytes hashed: tag, 0x00, u32 length of the domain, the domain, u32 number of parts,
    then for each part u64 length and the part (integers in decimal ASCII, strings in
    UTF-8). `parts` is read exactly once, so a one-pass iterable hashes like a list."""
    check_runtime()
    parts = ordered(parts, "bad_part", "parts are an ordered list")
    d = domain.encode("ascii")
    h = hashlib.sha256()
    h.update(HASH_ENCODING.encode("ascii") + b"\x00" + struct.pack(">I", len(d)) + d)
    h.update(struct.pack(">I", len(parts)))
    for p in parts:
        b = _part(p)
        h.update(struct.pack(">Q", len(b)) + b)
    return h.hexdigest()


def hashed_key(kind, parts):
    return HASHED[kind] + ":" + digest(kind, parts)


def sha256_hex(data):
    return hashlib.sha256(bytes(data)).hexdigest()


def is_sha256(s):
    """Exactly 64 lower-case hexadecimal characters: no line end, no other digits."""
    return type(s) is str and _HEX64.fullmatch(s) is not None


def is_key(s, kind):
    """A hashed key of the named kind: its prefix, a colon and a digest."""
    return type(s) is str and s[:2] == HASHED[kind] + ":" and _HEX64.fullmatch(s[2:]) is not None


def is_minted(s, kind=None):
    """The written form of a registry key: prefix, serial in base 32 (seven characters or
    more), two check characters. The form only: whether it was minted is the registry's."""
    m = _MINTED.fullmatch(s) if type(s) is str else None
    return m is not None and (kind is None or (kind in MINTED and m.group(1) == MINTED[kind]))


def is_date(s):
    """A civil day written YYYY-MM-DD in ASCII digits, and a real day of the calendar."""
    if type(s) is not str or _DATE.fullmatch(s) is None:
        return False
    try:
        datetime.date(int(s[:4]), int(s[5:7]), int(s[8:10]))
    except ValueError:
        return False
    return True


def is_utc_time(s):
    """A UTC second written YYYY-MM-DDTHH:MM:SSZ in ASCII digits, and a real time."""
    if type(s) is not str or _TIME.fullmatch(s) is None or not is_date(s[:10]):
        return False
    return int(s[11:13]) < 24 and int(s[14:16]) < 60 and int(s[17:19]) < 60


def norm_text(s):
    """Hashed copy of words: NFC, each run of white space one space, ends trimmed.
    Case and punctuation are kept. Evidence bytes are never changed by this."""
    check_runtime()
    if type(s) is not str:
        raise IdentityError("bad_part", "words are a string")
    return _WS_RUN.sub(" ", unicodedata.normalize("NFC", s)).strip(" ")


def canonical_json(obj):
    """One byte form per value: sorted keys, no spaces, UTF-8, no NaN, no floats. Only
    dict, list, tuple, str, int, bool and None are written; anything else is refused."""
    def walk(o):
        if o is None or type(o) in (str, int, bool):
            return
        if type(o) is dict:
            for k, v in o.items():
                if type(k) is not str:
                    raise IdentityError("bad_json_key")
                walk(v)
        elif type(o) in (list, tuple):
            for v in o:
                walk(v)
        elif type(o) is float:
            raise IdentityError("float_in_row", "use integers or strings")
        else:
            raise IdentityError("bad_json_value", type(o).__name__)
    walk(obj)
    try:
        return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    except (UnicodeEncodeError, ValueError, RecursionError) as e:
        raise IdentityError("bad_json_value", str(e)[:80])


def frozen(row):
    """The canonical bytes of a row: how every append-only log keeps its rows privately,
    so that no caller holds a reference into the log."""
    return canonical_json(row)


def thawed(blob):
    """A detached copy of a row kept as canonical bytes: edits to it change nothing."""
    return json.loads(blob.decode("utf-8"))
