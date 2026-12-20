"""Section rules for the Syrian decisions held in the syria-law repository (actfile layout, folder الأحكام/).

Each file: a front matter block between "---" lines (court, case_number and/or decision_number,
decision_date, citation [..], source_copy [..], source_copy_status), a blank line, a one-line heading
"# <court>: [قرار N] [أساس N] تاريخ YYYY-MM-DD", then the published principle (headnote) text and,
last, the printed citation line in parentheses "( نقض ... )". The texts are secondary copies of
headnote extracts (README: mohamah.net, verification against the official text pending).
Header: the front matter (one note unit, kept as published) and the heading. Reasoning: everything after.
A file may hold several extracts separated by a "---" line (note); the unit that closes an extract
(the last unit, or the unit before a separator), when it opens with "(" and closes with ")", is its citation line (note). No party rows
(the extracts print no parties); no official ids are read."""
import re
from courts2.common import sections_from_starts, units, text_of

MODE = "block"
CITE_LINE = re.compile(r"^\(.*\)\s*$", re.S)


def _fm(us):
    """True when unit 0 is a closed front matter block."""
    return bool(us) and us[0][2].startswith("---") and us[0][2].rstrip().endswith("---") and len(us[0][2]) > 6


def _is_note(us, i):
    """A separator line "---" between extracts, or a parenthesised citation line that closes an extract
    (the last unit, or the unit before a separator)."""
    t = us[i][2].strip()
    if t == "---":
        return True
    last = i == len(us) - 1 or us[i + 1][2].strip() == "---"
    return last and bool(CITE_LINE.match(t))


def decision_type(src):
    """other: the files are headnote extracts of decisions (قرار), not the full judgments."""
    return "other"


def classify(us, data, rec):
    n = len(us)
    if not _fm(us):
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    hd = 1 if n > 1 and us[1][2].startswith("# ") else None
    rs = (hd if hd is not None else 0) + 1
    secs = sections_from_starts(n, [(0, "header")] + ([(rs, "reasoning")] if rs < n else []))
    labels = []
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec == "header":
            labels.append((sec, "heading" if i == hd else "note")); continue
        labels.append((sec, "note" if _is_note(us, i) else "paragraph"))
    return dict(labels=labels, official_ids=[], parties=[], opinion_type="unspecified")
