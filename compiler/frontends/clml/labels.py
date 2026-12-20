"""English label grammar for CLML designations (family rule gb-clml/1)."""
import re
from urllib.parse import unquote

GRAMMAR = "gb-clml/1"
LEAD = re.compile(r"^\s*(the\s+)?(schedule|part|chapter|appendix|annex|attachment|section|article|regulation|rule|"
                  r"paragraph|table|form|group)\b\.?\s*", re.I)
RANGE = re.compile(r"^(.+?)\s*(?:\u2013|\u2014|\bto\b)\s*(.+)$")
KEEP = re.compile(r"[^a-z0-9.]")


def canon(s):
    """Printed designation -> canonical step label ('' when nothing is left)."""
    s = s.replace("\u00a0", " ").strip()
    s = LEAD.sub("", s)
    s = s.strip().strip("()[].,:;").strip().lower()
    s = s.replace("(", "").replace(")", "").replace(" ", "")
    return KEEP.sub(lambda m: "".join("%%%02X" % b for b in m.group(0).encode("utf-8")), s).strip(".")


def split_range(raw):
    """'1 to 3' -> ('1', '3'); otherwise (raw, None). Only en dash, em dash or the word 'to' mark a range."""
    m = RANGE.match(raw.strip())
    if m and canon(m.group(1)) and canon(m.group(2)) and len(raw) < 40:
        return m.group(1).strip(), m.group(2).strip()
    return raw, None


def display(step, label):
    """Canonical step back to a display form, for the round-trip check against label_raw."""
    return label


def unescape(label):
    """Canonical label -> its characters (percent escapes are UTF-8 octets)."""
    return unquote(label, encoding="utf-8", errors="strict")


def roundtrip_ok(raw, label):
    """The label must be what canon() gives for the printed designation, and decoding the escapes and
    canonicalising again must give the same label (escapes are never escaped twice)."""
    try:
        return canon(raw) == label and canon(unescape(label)) == label
    except UnicodeDecodeError:
        return False


def render(steps):
    """steps: [(word, label, counted)] -> address fragment."""
    out = []
    for word, label, counted in steps:
        if label is None:
            out.append(word)
        else:
            out.append("%s:%s%s" % (word, "_" if counted else "", label))
    return "/".join(out)
