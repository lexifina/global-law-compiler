"""Path-blind designation reader for F2A landing files (acceptance tool, not a parser).
It reads only the bytes of a file, never its path, file name or index label, so its counts are independent of the
parser, whose labels come from the file name. Classes follow the leg review (findings 4.5): exact, norm, other,
none, nonprov."""
import re

KD = {c: i for i, c in enumerate("〇一二三四五六七八九")}
KD["零"] = 0; KD["两"] = 2
KU = {"十": 10, "百": 100, "千": 1000}
KN = "〇零一二两三四五六七八九十百千"
FW = {0xFF10 + i: 0x30 + i for i in range(10)}

def kan(s):
    if s.isdigit():
        return int(s)
    tot, cur = 0, 0
    for ch in s:
        if ch in KD:
            cur = KD[ch]
        elif ch in KU:
            tot += (cur or 1) * KU[ch]; cur = 0
        else:
            return None
    return tot + cur

ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
def roman(s):
    s, t = s.lower(), 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]
        t += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return t

CJK_ART = re.compile(r"^第([0-9%s]+)(条|條)(?:之([0-9%s]+))?" % (KN, KN))
CJK_CONT = re.compile(r"^第([0-9%s]+)(章|节|節|编|編)(?=$|[\s\u3000])" % KN)
CJK_ITEM = re.compile(r"^([%s]+)、" % KN)
ES_ART = re.compile(r"^(?:art[íi]culo|article)\s+(\d+)\s*(bis|ter|qu[aá]ter)?\s*[º°ºo]?\s*(?:[.\-—–:]|$|(?=[A-ZÁÉÍÓÚÑ]))", re.I)
ES_ORD = re.compile(r"^art[íi]culo\s+(primero|segundo|tercero|cuarto|quinto|sexto|s[ée]ptimo|octavo|noveno|d[ée]cimo|[uú]nico)\b", re.I)
ORD = {"primero": 1, "segundo": 2, "tercero": 3, "cuarto": 4, "quinto": 5, "sexto": 6, "septimo": 7, "séptimo": 7,
       "octavo": 8, "noveno": 9, "decimo": 10, "décimo": 10, "unico": 1, "único": 1}
ES_TRANS = re.compile(r"^(?:transitorio|disposici[oó]n\s+transitoria)\s+([ivxlc]+|\d+|[uú]nic[oa])\b", re.I)
LV_ART = re.compile(r"^(\d+)(?:\.(\d+))?\.\s*pants\b", re.I)
LV_PUNKTS = re.compile(r"^(\d{1,4})\.\s*punkts\b", re.I)
LV_ANN = re.compile(r"^(\d{1,3})\.\s*pielikums\b", re.I)
LV_PT = re.compile(r"^(\d{1,4}(?:\.\d{1,3})*)\.?\s+(?=[A-ZĀČĒĢĪĶĻŅŠŪŽ(„\"“«])")
CONT = {"章": "chap", "节": "div", "節": "div", "编": "part", "編": "part"}

def line_label(t):
    """-> 'unit:number' for a line that opens with a designation, else None."""
    t = t.translate(FW).replace("**", "").replace("__", "").strip()
    t = t.lstrip("#").strip()
    if not t:
        return None
    m = CJK_ART.match(t)
    if m:
        n = kan(m.group(1))
        if n is not None:
            sub = kan(m.group(3)) if m.group(3) else None
            return "art:%d" % n + ("-%d" % sub if sub is not None else "")
    m = CJK_CONT.match(t)
    if m and kan(m.group(1)) is not None:
        return "%s:%d" % (CONT[m.group(2)], kan(m.group(1)))
    m = CJK_ITEM.match(t)
    if m and kan(m.group(1)) is not None:
        return "pt:%d" % kan(m.group(1))
    m = ES_ART.match(t)
    if m:
        return "art:%d" % int(m.group(1)) + ("-" + m.group(2).lower() if m.group(2) else "")
    m = ES_ORD.match(t)
    if m:
        return "art:%d" % ORD[m.group(1).lower()]
    m = ES_TRANS.match(t)
    if m:
        g = m.group(1).lower()
        return "trans:" + (str(roman(g)) if re.fullmatch("[ivxlc]+", g) else ("1" if g[0] in "uú" else str(int(g))))
    m = LV_ART.match(t)
    if m:
        return "art:%s" % m.group(1) + (".%s" % m.group(2) if m.group(2) else "")
    m = LV_PUNKTS.match(t)
    if m:
        return "pt:%d" % int(m.group(1))
    m = LV_ANN.match(t)
    if m:
        return "ann:%d" % int(m.group(1))
    m = LV_PT.match(t)
    if m:
        return "pt:%s" % ".".join(str(int(x)) for x in m.group(1).split("."))
    return None

def lines(data):
    return data.decode("utf-8", "replace").split("\n")

def first_label(data):
    for t in lines(data):
        if t.strip():
            return line_label(t)
    return None

def unit_of(lab):
    return lab.split(":", 1)[0] if lab else None

def depth(lab):
    return lab.split(":", 1)[1].count(".") if lab and ":" in lab else 0

def inner_labels(data):
    """Designations of the file's own level found anywhere in the text (art lines, or pt lines of the same depth)."""
    labs = [x for x in (line_label(t) for t in lines(data)) if x]
    if not labs:
        return []
    f = first_label(data)
    u = unit_of(f) if f and unit_of(f) in ("art", "pt", "trans") else ("art" if any(unit_of(x) == "art" for x in labs) else unit_of(labs[0]))
    d = depth(f) if unit_of(f) == u else 0
    return [x for x in labs if unit_of(x) == u and depth(x) == d]

def num(lab):
    s = lab.split(":", 1)[-1].lower()
    m = re.match(r"0*([0-9]+)(.*)", s)
    return (m.group(1) + re.sub(r"[-._]", "", m.group(2))) if m else s

def compare(index_label, blind_label):
    if not re.search(r"[0-9]", index_label or ""):
        return "nonprov"
    if blind_label is None:
        return "none"
    if blind_label == index_label:
        return "exact"
    return "norm" if num(blind_label) == num(index_label) else "other"

def reconcile_file(rows, data, tree_provisions):
    """One coarse-file reconciliation row: index rows for the file, designations inside it, provisions in its tree."""
    inner = len(inner_labels(data))
    if tree_provisions < rows:
        cls = "tree_short"
    elif inner == 0:
        cls = "rows_without_marks" if rows > 1 else "unmarked"
    elif inner > tree_provisions:
        cls = "coarse"
    elif inner > rows:
        cls = "split"
    elif inner == rows:
        cls = "one" if rows == 1 else "match"
    else:
        cls = "fewer_marks"
    return {"rows": rows, "inner": inner, "tree": tree_provisions, "cls": cls}


def _n(lab):
    m = re.match(r"0*([0-9]+)", lab.split(":", 1)[-1]) if lab and ":" in lab else None
    return int(m.group(1)) if m else None

def coarse_kind(index_label, inner):
    """Why a file holds more designations than index rows.
    toc: a designation repeats (contents list followed by text, or a list quoted twice);
    swallowed: the file runs on into the next number after its own (n, n+1, ...): provisions missed by the split;
    grouped: the file has no number of its own and holds a run 1..k (e.g. transitory provisions in one file);
    nested: numbers restart below the file's own number (an enumeration inside the provision): not a miss."""
    nums = [x for x in (_n(y) for y in inner) if x is not None]
    if len(set(inner)) < len(inner):
        return "toc"
    own = _n(index_label) if index_label and re.search(r"[0-9]", index_label) else None
    if own is None:
        return "grouped"
    after = [x for x in nums if x > own]
    if after and min(after) == own + 1:
        return "swallowed"
    return "nested"
