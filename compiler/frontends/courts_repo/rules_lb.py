"""Section rules for the Lebanese decisions held in the lebanon-law repository (actfile layout, folder الأحكام/).

Each file: a front matter block between "---" lines (court, number, year, decided, president, members,
source, source_copy; Constitutional Council files may add url and parties), a blank line, a one-line
heading "# <court> حكم رقم : N /YYYY" (Constitutional Council also "قرار"), then the text. Units are
blank-line blocks: in the Centre for Research and Studies in Legal Informatics texts a blank line often
falls inside a sentence, so a unit is a printed block, not a paragraph.
Header: the front matter (one note unit, kept as published, a parties field included) and the heading.
Reasoning: everything after. A unit "- <text>" is a headnote line (note), a lone "-" its closing mark
(note), and "الأفكار الرئيسية" (main ideas) a heading. No party rows are read; no official ids.
Line-fragment layout (review ruling 18 Dec 02:41Z on V4's LB check): in a decision that prints one line per
block (most reasoning blocks are one line and many end mid-sentence), consecutive blocks are joined across the blank
lines into one unit until a block ends a sentence or the next block opens a numbered or structural start (a recital
opener وحيث / بما ان, a number, a headnote line, a heading, an operative heading); the unit is the byte span from
its first block to its last, blank lines included."""
import re
from courts2.common import sections_from_starts, units, text_of

MODE = "block"
HEADNOTE_TITLE = re.compile(r"^\s*الأفكار\s+الرئيسية\s*:?\s*$")
HEADING_LINE = re.compile(r"^# .*\b(?P<w>حكم|قرار)\b")
# Operative heading: "(ف)لهذه الأسباب" on its own line, or "لذلك" / "وعليه" / "بناء عليه" on its own line when
# the next line opens the order (يقرر / تقرر / وبعد المداولة). A full stop after لذلك ends a sentence, not a heading.
OPERATIVE = re.compile(r"^ف?\s?لهذه\s+(?:الأسباب|الاسباب)\s*[:.،]?$")
THEREFORE = re.compile(r"^(?:لذلك|وعليه|بناءً?\s+عليه)\s*[:،]?$")
DECIDES = re.compile(r"^(?:<u>\s*)?(?:ي|ت)قرّ?ر|^وبعد\s+المداولة")


def _operative_line(lines, j):
    t = lines[j].strip()
    if OPERATIVE.match(t):
        return True
    nxt = next((x.strip() for x in lines[j+1:] if x.strip()), "")
    return bool(THEREFORE.match(t) and DECIDES.match(nxt))


def split_operative(us, lo):
    """Cut a block at an own-line operative heading (byte spans kept, outer ASCII white space trimmed).
    Returns the start offsets of the heading units."""
    out, heads = list(us[:lo]), set()
    for k in range(lo, len(us)):
        s, e, t = us[k]
        lines = t.split("\n")
        if len(lines) == 1:
            nxt = us[k+1][2].split("\n") if k + 1 < len(us) else []
            if _operative_line(lines + nxt, 0):
                heads.add(s)
            out.append(us[k]); continue
        # The last line may be a heading whose order opens the next unit (a blank line between them).
        nxt = [x for x in (us[k+1][2].split("\n") if k + 1 < len(us) else []) if x.strip()][:1]
        pos, cuts = 0, []
        for j, ln in enumerate(lines):
            if ln.strip() and _operative_line(lines + nxt, j):
                cuts.append((pos, pos + len(ln.encode())))
            pos += len(ln.encode()) + 1
        if not cuts:
            out.append(us[k]); continue
        b, start = t.encode(), 0
        for a, z in cuts + [(len(b), len(b))]:
            for u, v in ((start, a), (a, z)):
                piece = b[u:v]
                lead = len(piece) - len(piece.lstrip())
                piece = piece.strip()
                if piece:
                    out.append((s + u + lead, s + u + lead + len(piece), piece.decode()))
                    if (u, v) == (a, z):
                        heads.add(s + u + lead)
            start = z
    us[:] = out
    return heads


SENT_END = (".", ":", "؛", "!", "?", "؟", "»", '"', "”", ")", "…", "؛")
STRUCT = re.compile(r"^(?:-(?:\s|$)|#|\(?[0-9٠-٩]{1,3}\s*[-.)–ـ:/]|\([0-9٠-٩]{1,3}\)|[\(\[]?[أ-ي]\s*[-.)]\s"
                    r"|(?:و|ف)?(?:من\s+)?حيث(?:\s|$)|(?:و|ف)?(?:ل)?بما\s+[اأإ]ن|(?:أ|ا)ولاً?|ثانياً?|ثالثاً?|رابعاً?|خامساً?|سادساً?"
                    r"|(?:في|ثانيا|اولا)?\s*(?:الشكل|الأساس|الاساس|الموضوع|الوقائع|القانون|المناقشة)\s*[:.،-]?\s*$)")


def _joinable(u, heads):
    t = u[2]
    return u[0] not in heads and not (t == "-" or t.startswith("- ") or t.startswith("#") or HEADNOTE_TITLE.match(t))


def fragment_layout(us, lo, heads):
    """True when the reasoning prints one line per block: at least 80% of its joinable blocks are one line, and at
    least two (and 40%) of the non-final ones end mid-sentence."""
    js = [u for u in us[lo:] if _joinable(u, heads)]
    if len(js) < 3:
        return False
    one = sum(1 for u in js if "\n" not in u[2])
    frag = sum(1 for u in js[:-1] if "\n" not in u[2] and not u[2].rstrip().endswith(SENT_END))
    return one * 5 >= len(js) * 4 and frag >= 2 and frag * 5 >= (len(js) - 1) * 2


def join_fragments(us, lo, heads, data):
    """Join consecutive joinable blocks from lo on until a block ends a sentence or the next one is structural."""
    out, k, n = list(us[:lo]), lo, len(us)
    while k < n:
        j = k
        if _joinable(us[k], heads):
            while (j + 1 < n and not us[j][2].rstrip().endswith(SENT_END) and _joinable(us[j + 1], heads)
                   and not STRUCT.match(us[j + 1][2])):
                j += 1
        if j > k:
            s, e = us[k][0], us[j][1]
            out.append((s, e, data[s:e].decode("utf-8")))
        else:
            out.append(us[k])
        k = j + 1
    us[:] = out


def _fm_end(us):
    """Index of the front matter unit (0) when it opens with --- and closes with --- (blank-free)."""
    if us and us[0][2].startswith("---") and us[0][2].rstrip().endswith("---") and len(us[0][2]) > 6:
        return 0
    return None


def decision_type(src):
    """judgment for a heading word حكم, other for قرار (Constitutional Council decisions); other otherwise."""
    us = units(text_of(src), MODE)
    fe = _fm_end(us)
    if fe is None or len(us) < 2 or not us[1][2].startswith("# "):
        return "other"
    w = re.search(r"(حكم|قرار)", us[1][2])
    return "judgment" if w and w.group(1) == "حكم" else "other"


def classify(us, data, rec):
    n = len(us)
    fe = _fm_end(us)
    if fe is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    hd = 1 if n > 1 and us[1][2].startswith("# ") else None
    rs = (hd if hd is not None else fe) + 1
    heads = split_operative(us, rs)
    if fragment_layout(us, rs, heads):
        join_fragments(us, rs, heads, data)
    n = len(us)
    op = max((i for i in range(rs, n) if us[i][0] in heads), default=None)
    secs = sections_from_starts(n, [(0, "header")] + ([(rs, "reasoning")] if rs < n else [])
                                + ([(op, "operative_part")] if op is not None else []))
    labels = []
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec == "header":
            labels.append((sec, "heading" if i == hd else "note")); continue
        if t == "-" or t.startswith("- "):
            k = "note"
        elif HEADNOTE_TITLE.match(t) or s in heads:
            k = "heading"
        else:
            k = "paragraph"
        labels.append((sec, k))
    return dict(labels=labels, official_ids=[], parties=[], opinion_type="unspecified")
