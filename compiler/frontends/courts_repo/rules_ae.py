"""Section rules for the judgments of the UAE Federal Supreme Court held in united-arab-emirates-law
(actfile layout, folder الأحكام/المحكمة-الاتحادية-العليا/<chamber>/YYYY/MM/DD/<n>-<year>.md).

Each file: a front matter block between "---" lines (court, case, session_day, section, volume,
volume_serial, volume_page, source, archive_capture), a blank line, a one-line heading
"# المحكمة الاتحادية العليا: الطعن رقم N لسنة YYYY <chamber>", then the text as the Technical Office prints
it in its yearly volume, one printed line per line: the session line (جلسة ...), the bench (برئاسة ...,
وعضوية ...), the serial in parentheses, the case line, the headnotes ("(1 ) ..."), then a line that is
"المحكمة" and the judgment (... حيث ...), closed by "لهذه الأسباب" / "فلهذه الأسباب" and the order.
Mode "line" (the printed text has few blank lines).
Constitutional chamber files print a "الإجراءات" line (procedures) before "المحكمة".
Marker lines are matched on a normalized form: tatweel (U+0640), harakat (U+064B-U+0652, U+0670), bidi marks
and all whitespace removed, one trailing colon or full stop dropped. So "المحكمــة", "المحكـ مة",
"ا لمحكمة", "الـمحـكـمـة" and "الإجــراءات" are marker lines as printed; the text itself is never changed.
Header: the front matter (notes), the heading, and the lines up to the first marker (notes).
Facts: from a "الإجراءات" line (a heading) before the "المحكمة" line.
Reasoning starts at the "المحكمة" line (a heading); without it at the first line that opens with
حيث / وحيث / ومن حيث / من حيث; without either right after the heading.
Operative part: from the first line that is "لهذه الأسباب" or "فلهذه الأسباب" (a heading, optional
trailing colon or full stop) after the reasoning start. No party rows (none are read); no official ids."""
import re
from courts2.common import sections_from_starts

MODE = "line"
_STRIP = re.compile(r"[\u0640\u064B-\u0652\u0670\u200e\u200f\u202a-\u202e\u2066-\u2069\s]")


def norm(t):
    """Marker form of a line: tatweel, harakat, bidi marks and whitespace removed, one final : or . dropped."""
    m = _STRIP.sub("", t)
    return m[:-1] if m[-1:] in (":", ".") else m


class _Norm:
    def __init__(self, *words):
        self.words = set(words)

    def match(self, t):
        return norm(t) in self.words


COURT_LINE = _Norm("المحكمة")
PROCEDURES = _Norm("الإجراءات", "الاجراءات")
REASON_CUE = re.compile(r"^(و?من\s+)?و?حيث\b")
OPERATIVE = re.compile(r"^ف?\s?لهذه\s+الأسباب\s*[:.]?$")


def _fm_end(us):
    """Index of the closing --- of the front matter (None when the file has none)."""
    if not us or us[0][2] != "---":
        return None
    for i in range(1, min(len(us), 40)):
        if us[i][2] == "---":
            return i
    return None


def decision_type(src):
    """judgment: each file is one judgment of the Federal Supreme Court as printed in its volume."""
    return "judgment"


def starts(us):
    """(header end fe, heading index, reasoning start, operative start, facts start) for a file with front matter."""
    n, fe = len(us), _fm_end(us)
    hd = fe + 1 if fe + 1 < n and us[fe + 1][2].startswith("# ") else None
    lo = (hd if hd is not None else fe) + 1
    rs = next((i for i in range(lo, n) if COURT_LINE.match(us[i][2])), None)
    if rs is None:
        rs = next((i for i in range(lo, n) if REASON_CUE.match(us[i][2])), None)
    if rs is None:
        rs = lo
    op = next((i for i in range(rs + 1, n) if OPERATIVE.match(us[i][2])), None) if rs < n else None
    fs = next((i for i in range(lo, min(rs, n)) if PROCEDURES.match(us[i][2])), None)
    return fe, hd, (rs if rs < n else None), op, fs


# Short appeal captions printed between grounds. Allow joined tokens and a
# displaced tanwin; require the year and restrict the whole line to the caption.
_APPEAL = re.compile(
    r"^(?:[اأ]ولا|ثانيا|ثالثا|رابعا|خامسا|سادسا|سابعا|ثامنا|تاسعا|عاشرا)[:.،–—-]*"
    r"(?:في|عن|بالنسبةإلى|بالنسبةل)?(?:الطعن(?:ين|ان)?|الطعون|الاستئناف(?:ين|ان)?|الاستئنافات)"
    r"(?:رقم[اي]?|[اأ]رقام)?\d+(?:[،,و-]+\d+)*لسنة\d{4}(?:تجاري|جزائي|مدني|إداري|شرعي)?[:.،–—-]*$"
)


# A longer printed caption may add a division or filer. Require both first
# and second headings; never treat a numbered disposition as a caption.
_SERIES = re.compile(
    r"^([اأ]ولا|ثانيا|ثالثا|رابعا|خامسا|سادسا|سابعا|ثامنا|تاسعا|عاشرا)[:.،–—-]*(?:في)?"
    r"الطعن(?:ان|ين)?[:.،–—-]*(?:رقم[اي]?)?\d+(?:[،,و-]+\d+)*لسنة\d{4}"
    r"[:./،–—-]*(?:نقض|تمييز)?(?:تجاري|جزائي|مدني|إداري|شرعي)?[:./،–—-]*(?:عليا)?"
    r"[:./،–—-]*(?:(?:المقام|المرفوع|المقدم)(?:ة|تان|ان|ين)?(?:من.*|\.{3,}))?$"
)


def appeal_titles(us):
    single, paired = set(), {}
    for i, (_, _, t) in enumerate(us):
        if len(t) > 140:
            continue
        line = norm(t)
        if _APPEAL.fullmatch(line):
            single.add(i)
        if m := _SERIES.fullmatch(line):
            paired[i] = m[1]
    ranks = set(paired.values())
    if ranks & {'أولا', 'اولا'} and 'ثانيا' in ranks:
        single.update(paired)
    return single


def classify(us, data, rec):
    n = len(us)
    if _fm_end(us) is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    fe, hd, rs, op, fs = starts(us)
    secs = sections_from_starts(n, [(0, "header")] + ([(fs, "facts")] if fs is not None else []) + ([(rs, "reasoning")] if rs is not None else [])
                                + ([(op, "operative_part")] if op is not None else []))
    titles = appeal_titles(us)
    labels = []
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec == "header":
            labels.append((sec, "heading" if i == hd else "note")); continue
        k = "heading" if (i == rs and COURT_LINE.match(t)) or i == op or i == fs or i in titles else "paragraph"
        labels.append((sec, k))
    return dict(labels=labels, official_ids=[], parties=[], opinion_type="unspecified")
