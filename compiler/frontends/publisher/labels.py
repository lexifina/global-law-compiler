"""Label grammar shared by the publisher formats (family rule publisher-label/2): the printed designation of a
unit (num, Num, enbez, from) -> canonical step label. Words naming the unit type are dropped, so "Rule 12",
"Art. 12" and "SEC. 12." all give "12". One enclosing pair of brackets is dropped ("(a)" -> "a"); internal
brackets and spaces are component boundaries and are kept, percent-escaped, so "1(12)", "11(2)", "2(a)",
"2a" and "2 a" give five different labels. Digits, lower-case letters and dots stay as they are; every other
character is percent-escaped as UTF-8 octets."""
import re
from urllib.parse import unquote

GRAMMAR = "publisher-label/2"
LEAD = re.compile(r"^\s*(the\s+)?(schedule|part|chapter|title|article|art|section|sec|rule|regulation|paragraph|"
                  r"subdivision|division|articolo|capo|titolo|parte|comma|abschnitt|unterabschnitt|kapitel|teil|"
                  r"anlage|artikel|\u00a7\u00a7?)\b\.?\s*", re.I)
SIGN = re.compile(r"^\s*\u00a7\u00a7?\s*")
KEEP = re.compile(r"[^a-z0-9.\u00e0-\u00ff]")
PAIRS = {"(": ")", "[": "]"}


def _enclosed(s):
    """True when s is one bracket pair around the whole string, e.g. "(a)" but not "(a)(b)"."""
    if len(s) < 2 or s[0] not in PAIRS or s[-1] != PAIRS[s[0]]:
        return False
    depth = 0
    for i, c in enumerate(s):
        depth += c == s[0]
        depth -= c == s[-1]
        if depth == 0 and i < len(s) - 1:
            return False
    return True


def canon(s):
    """Printed designation -> canonical step label ("" when nothing is left)."""
    s = re.sub(r"\s+", " ", (s or "").replace("\u00a0", " ")).strip()
    s = SIGN.sub("", s)
    s = LEAD.sub("", s)
    s = s.strip().rstrip(".,:;").strip().lower()
    s = s.strip("-\u2013").strip()
    if _enclosed(s):
        s = s[1:-1].strip()
    return KEEP.sub(lambda m: "".join("%%%02X" % b for b in m.group(0).encode("utf-8")), s).strip(".")


def unescape(label):
    return unquote(label, encoding="utf-8", errors="strict")


def roundtrip_ok(raw, label):
    try:
        return canon(raw) == label and canon(unescape(label)) == label
    except UnicodeDecodeError:
        return False
