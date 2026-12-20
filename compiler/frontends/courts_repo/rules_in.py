"""Section rules for the Indian High Court decisions held in the india-law repository (actfile layout).

Each file: a front matter block between "---" lines (court, bench, cnr, case_no, order_no, decided, ...),
a "# <Court>, <case no>, <date>" heading, then the decision text one printed line per line.
Header: the front matter, the heading and the lines before the first reasoning cue (within the
first HEAD_MAX lines): a stand-alone ORDER / JUDGMENT / COMMON ORDER / ORAL ORDER / P.C. line, a
judge line "<name>, J.:" or "(Per <name>, J.)", or the Allahabad bench line "Hon'ble <name>,J." (the
reasoning starts on the next line). Without a cue the header is the front matter and heading only.
Parties are read only where the published line names the party and its role on the same line:
"Petitioner :- <name>" (counsel lines "Counsel for ..." are notes) and "<name> ..... Petitioner(s)" (not when the
line continues the previous one or reads as an address).
Names stay exactly as printed; no party is read from a line that names no one."""
import re
from courts2.common import sections_from_starts, caps_line

MODE = "line"
HEAD_MAX = 80
CUE = re.compile(r"^\s*(?P<w>O\s*R\s*D\s*E\s*R|J\s*U\s*D\s*G\s*(?:E\s*)?M\s*E\s*N\s*T|COMMON\s+ORDER|COMMON\s+JUDGE?MENT|"
                 r"ORAL\s+ORDER|ORAL\s+JUDGE?MENT|FINAL\s+ORDER|P\.\s*C\.)\s*(:-?|-)?\s*(\(.*\))?\s*:?-?\s*$")
JUDGE = re.compile(r"^\s*(\(\s*Per\s+.{2,80}\)|[A-Z][^:]{2,80},\s*J\.\s*:-?)\s*$")
HONBLE_ALL = re.compile(r"^Hon.ble\s.{2,120}J\.?\s*$")
ROLE_WORDS = (r"Petitioners?|Respondents?|Appellants?|Applicants?|Revisionists?|Opposite\s+Part(?:y|ies)|"
              r"Plaintiffs?|Defendants?|Complainants?|Accused")
INLINE = re.compile(r"^(?P<role>Petitioner|Respondent|Appellant|Applicant|Revisionist|Opposite Party|Plaintiff|"
                    r"Defendant|Complainant)s?\s*:-\s*(?P<name>\S.*?)\s*$")
DOTTED = re.compile(r"^(?:\d{1,2}[.)]\s*)?(?P<name>[A-Z0-9].*?\S)\s*(?:\.{2,}|…+|Ö{2,})[\s.…Ö]*(?P<role>" + ROLE_WORDS +
                    r")(?:/s\b|/[A-Za-z]+)?\b[\s.:,]*(?:No\.?\s*\d+.*)?$", re.I)
# A line that opens a party block: after a blank line, a separator (Versus, Vs., AND, Between:), a case
# number line, an earlier party line, or with its own enumerator ("1.", "2)").
SEP = re.compile(r"^(?:[-–(]*\s*(?:Vs?\.?|V/[Ss]\.?|Versus|AND|Between\s*:?|IN THE MATTER OF:?)\s*[-–):]*|[-*_=.]{3,})$", re.I)
CASE_LINE = re.compile(r"\bNo\.?\s*\d+.*\b(?:of|OF)\s+\d{4}\b|\b\d+\s*/\s*\d{4}\b", re.I)
ENUM = re.compile(r"^\d{1,2}[.)]")
# A dotted role word often closes a multi-line party block, so the line holds an address, not a name:
# such lines are kept as notes (no party row).
ADDRESS = re.compile(r"(\b\d{3}\s?\d{3}\b|\bDistt?\.|\bDistrict\b|\bRoad\b|\bP\.\s?S\.|\bTehsil\b|\bTaluk|"
                     r"\bVillage\b|\bVill\.|\bPost\b|\bP\.\s?O\.|\b[RSWDC]/[Oo]\b|\bresident\b|\bresiding\b|"
                     r"\bNagar\b|\bColony\b|\bStreet\b|\bMarg\b|\bSector\b|\bPIN\b|\bNo\.\s?\d+\s*,|^in\b)", re.I)
NOT_NAME = re.compile(r"^(For\b|Counsel\b|Advocates?\b|Through\b|Mr\.?\s*$|Ms\.?\s*$|Versus\b|Vs\.?\b|-?vs-?\b|"
                      r"Between\b|AND\b|And\b)", re.I)
FM_KEY = re.compile(r"^[a-z_]+:\s")


def role_of(w):
    w = w.lower()
    if w.startswith(("petitioner", "applicant", "revisionist", "plaintiff", "complainant")):
        return "applicant"
    if w.startswith("appellant"):
        return "appellant"
    if w.startswith("defendant") or w.startswith("accused"):
        return "defendant"
    return "respondent"


def _fm_end(us):
    """Index of the closing '---' of the front matter (None when the file has none)."""
    if not us or us[0][2] != "---":
        return None
    for i in range(1, min(len(us), 40)):
        if us[i][2] == "---":
            return i
    return None


def cue_at(us, lo):
    """(index of the first reasoning unit, cue word or None) within HEAD_MAX lines after lo."""
    for i in range(lo, min(len(us), lo + HEAD_MAX)):
        t = us[i][2]
        m = CUE.match(t)
        if m:
            return i, re.sub(r"\s+", "", m.group("w")).upper()
        if JUDGE.match(t):
            return i, None
        if HONBLE_ALL.match(t) and i + 1 < len(us):
            return i + 1, None
    return None, None


def decision_type(src):
    """judgment, order or other, from the first cue of the text (raw bytes)."""
    from courts2.common import text_of, units
    us = units(text_of(src), MODE)
    fe = _fm_end(us)
    _, w = cue_at(us, (fe or -1) + 2)
    if not w:
        return "other"
    return "order" if ("ORDER" in w or w == "P.C.") else "judgment"


def _party(i, s, t, rx):
    m = rx.match(t)
    if not m:
        return None
    name = m.group("name").rstrip(" ,;:-")  # a final "." is kept: abbreviations (U.P., Ors.)
    while name and name[-1] in ")]" and name.count(name[-1]) > name.count("(" if name[-1] == ")" else "["):
        name = name[:-1].rstrip(" ,;:-")
    if not name or not re.search(r"[A-Za-z]", name) or NOT_NAME.match(name) or len(name) > 200:
        return None
    if rx is DOTTED and ADDRESS.search(name):
        return None
    ns = s + len(t[:m.start("name")].encode())
    ne = ns + len(name.encode())
    rs = s + len(t[:m.start("role")].encode())
    re_ = s + len(t[:m.end("role")].encode())
    if rs < ne and ns < re_:  # role and name spans must not overlap
        return None
    return (i, ns, ne, role_of(m.group("role")), rs, re_)


def _opens_block(us, data, i, top, parties):
    """True when unit i starts a party block (see SEP); a dotted line that continues a block is not read."""
    if ENUM.match(us[i][2]) or i - 1 <= top:
        return True
    ps, pe, prev = us[i - 1]
    if data[pe:us[i][0]].count(b"\n") >= 2:
        return True
    if parties and parties[-1][0] == i - 1:
        return True
    return bool(SEP.match(prev) or CASE_LINE.search(prev) or caps_line(prev, 80) and prev.startswith("IN THE"))


def classify(us, data, rec):
    n = len(us)
    fe = _fm_end(us)
    if fe is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    hd = fe + 1 if fe + 1 < n and us[fe + 1][2].startswith("# ") else None
    rs, _ = cue_at(us, fe + 2 if hd is not None else fe + 1)
    if rs is None:
        rs = (hd if hd is not None else fe) + 1
    if rs >= n:
        rs = None
    secs = sections_from_starts(n, [(0, "header"), (rs, "reasoning")])
    labels, ids, parties = [], [], []
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec != "header":
            labels.append((sec, "heading" if CUE.match(t) else "paragraph")); continue
        k = "note"
        if i <= fe:
            m = re.match(r'^cnr:\s*"?([A-Z0-9]{8,20})"?\s*$', t)
            if m and not ids:
                ids.append(("cnr", m.group(1)))
        elif i == hd:
            k = "heading"
        else:
            p = None
            if not re.match(r"^(Counsel|For\b|Advocate)", t, re.I):
                p = _party(i, s, t, INLINE)
                if not p and _opens_block(us, data, i, hd if hd is not None else fe, parties):
                    p = _party(i, s, t, DOTTED)
            if p:
                k = "party"; parties.append(p)
            elif caps_line(t, 80):
                k = "heading"
        labels.append((sec, k))
    return dict(labels=labels, official_ids=ids, parties=parties, opinion_type="unspecified")
