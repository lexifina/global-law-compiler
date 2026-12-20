"""Printed structure words of PDF-derived law texts, per language family (rule basis).

A provision heading line starts with a provision word and a designation; a division heading line starts with a
division word (ranked) and a designation. Only the line start is read; a mention inside a sentence is not a
heading. GRAMMAR names this table; a change to it changes the implementation digest and so the tree id."""
import re

GRAMMAR = "pdffam-labels@13"  # @13: a number closed by U+2024 (the Armenian one-dot full stop, "1․") is a section number; @12: a bare section number whose next line is its heading is never an editorial marker; @10: a lone C, D, L or M designation is a letter; @2: Indonesian/Malay Bab is a chapter (rank 4); @3: numbered sections (numbered_runs);
# @4: amendment side notes, cross-act section lists, contents runs, enumerations under a lead-in
# @5: division lines inside a contents list are text; contents after the first label stay in the body
# @6: integrated FLAG-10161..10164 fixes (CONTENTS/SECTIONS navigation lines, fused cross-act lists, enumerations after a lettered lead-in, captions only without other labels)
# @7: other scripts' full stops end a sentence; "Section 8 of the principal Act ..." is a reference; a first number fused
#     to the enacting words; repeated division running heads are furniture; label-sequence gate; furniture-only pages
# @8: first section/chapter fused to a short enacting line; capitals CHAPTER-II without spaces
# @9: Roman-numbered division heads in numbered-section texts (roman_head); three-line running heads are furniture
# @11: schedule and appendix heads close the numbered body (ANNEX_HEAD); numbered footnotes of revised editions
#      (FOOTNOTE) are editorial, never furniture; a bare number is furniture only where it counts the pages
NUM = r"(?:\d+[\w\u00ba\u00b0]*(?:[.\-/]\d+)*(?:\s?(?:bis|ter|qu[aá]ter|quinquies|sexies|[A-Z])\b)?|[IVXLCDM]+\b|[ÚU]NICO|[ÚU]NICA|PRIMERO|PRIMERA|SEGUNDO|SEGUNDA|TERCERO|TERCERA|CUARTO|CUARTA|QUINTO|QUINTA|SEXTO|S[ÉE]PTIMO|OCTAVO|NOVENO|D[ÉE]CIMO\w*|PREMIER|first|second|third)"
PROV_WORDS = [
    r"Art[íi]culo", r"ART[ÍI]CULO", r"Articulo", r"ARTICULO", r"Art\.", r"ART\.", r"Article", r"ARTICLE", r"Artigo", r"ARTIGO",
    r"Articolo", r"ARTICOLO", r"Artikel", r"ARTIKEL", r"Artikkel", r"Artykuł", r"Art", r"Section", r"SECTION", r"Sec\.", r"Rule", r"Regulation",
    r"§", r"Стаття", r"СТАТТЯ", r"Статья", r"СТАТЬЯ", r"Член", r"ЧЛЕН", r"Članak", r"ČLANAK", r"Član", r"Člen", r"Článok", r"Článek",
    r"Pasal", r"PASAL", r"Madde", r"MADDE", r"Điều", r"Cikk", r"Straipsnis", r"Pants", r"Paragrahvi", r"Artículo",
    r"Αρθρο", r"Άρθρο", r"ΑΡΘΡΟ", r"Հոդված", r"მუხლი", r"Seksyen",
]
DIV_WORDS = [  # (rank, words): lower rank = higher division
    (1, [r"LIBRO", r"Libro", r"BOOK", r"Book", r"LIVRE", r"Livre", r"BUCH", r"Buch", r"LIVRO", r"Livro", r"КНИГА", r"Книга"]),
    (2, [r"PARTE", r"Parte", r"PART", r"Part", r"PARTIE", r"Partie", r"TEIL", r"Teil", r"ЧАСТЬ", r"ЧАСТИНА", r"DEEL"]),
    (3, [r"T[ÍI]TULO", r"T[íi]tulo", r"TITLE", r"Title", r"TITRE", r"Titre", r"TITOLO", r"Titolo", r"TITEL", r"Titel", r"ROZDZIAŁ", r"Rozdział",
         r"РАЗДЕЛ", r"Раздел", r"РОЗДІЛ", r"Розділ", r"HOOFDSTUK", r"Hoofdstuk"]),
    (4, [r"CAP[ÍI]TULO", r"Cap[íi]tulo", r"CHAPTER", r"Chapter", r"CHAPITRE", r"Chapitre", r"CAPO", r"Capo", r"KAPITEL", r"Kapitel",
         r"ГЛАВА", r"Глава", r"BAB", r"Bab", r"Poglavlje", r"POGLAVLJE", r"Глава", r"Kapitola", r"Fejezet", r"BÖLÜM", r"Bölüm"]),
    (5, [r"SECCI[ÓO]N", r"Secci[óo]n", r"SECTION", r"SECTION", r"Section", r"Abschnitt", r"ABSCHNITT", r"Sezione", r"SEZIONE",
         r"Afdeling", r"AFDELING", r"Отдел", r"ОТДЕЛ", r"Oddział", r"Bagian", r"BAGIAN"]),
    (6, [r"Subsecci[óo]n", r"SUBSECCI[ÓO]N", r"Sous-section", r"Paragraf", r"PARAGRAF", r"Unterabschnitt"]),
]
SEP = r"(?=$|[\s.:\-–—)\u00ba\u00b0])"
PROV_RE = re.compile(r"^\s{0,8}(?P<lab>(?:%s)\s*(?P<num>%s))%s" % ("|".join(PROV_WORDS), NUM, SEP))
# A dash may stand between the division word and its number ("CHAPTER \u2013 I", "CHAPTER - III."); the label
# keeps the canonical form "CHAPTER I".
DIV_RE = [(r, re.compile(r"^\s{0,40}(?P<lab>(?P<w>%s)(?:\s+(?:[\u2013\u2014-]\s*)?|\s*[\u2013\u2014-]\s+)(?P<num>%s))%s" % ("|".join(w), NUM, SEP)))
          for r, w in DIV_WORDS]
# The hyphen with no space ("CHAPTER-II") only for a division word in capitals with nothing after the number on
# the line, so that hyphenated words ("Title-holder") and running text stay out.
DIV_TIGHT = [(r, re.compile(r"^\s{0,40}(?P<lab>(?P<w>%s)-(?P<num>[IVXLCDM]+|\d+))[\s.:]*$" % "|".join(x for x in w if x.isupper())))
             for r, w in DIV_WORDS]
# Section and Paragraf are division words in some families and provision words in others: a division word
# wins only when written in capitals or followed by nothing else on the line.
AMBIG = {"section", "paragraf"}
PAGE_NO = re.compile(r"^\s*(?:(?:p[áa]g(?:ina)?|page|seite|str|стр)\.?\s*)?\d{1,4}(?:\s*(?:/|de|of|von|из)\s*\d{1,4})?\s*$"
                     r"|^\s*[-–—]\s*\d{1,4}\s*[-–—]\s*$", re.I)   # "12", "Page 3 of 9", "- 12 -"; a one-sided dash ("4-") is a table cell
# A line that is only a number with a full stop or a dash ("130.", "4-"): a section number or a table cell, and page
# furniture only where such lines count the pages (adapter.furniture_lines).
BARE_NO = re.compile(r"^(?P<n>\d{1,3})[A-Z]{0,2}[.\-]$")
# The head line of a schedule, appendix or annex: capitals, alone on its line ("SCHEDULE.", "THE SCHEDULE",
# "FIRST SCHEDULE.", "SCHEDULE—I", "APPENDIX I"). A mention in running text, a plural ("SCHEDULES.") in a list of
# contents and a quoted head ('"SCHEDULE-1"', words carried inside an appendix) are not heads.
ANNEX_HEAD = re.compile(r"^\[?(?:THE\s+)?(?:(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)\s+)?"
                        r"(?:SCHEDULE|APPENDIX|ANNEXURE|ANNEX)(?:(?:\s*[-–—]\s*|\s+)(?:[IVXLC]+|\d{1,3}|[A-Z]))?"
                        r"\]?\s*[.:]?\s*(?:\d{0,2}\s*\[\s*\*[\s*]*\])?\s*$")   # "[SCHEDULE]": added by amendment;
# "SCHEDULE 4[ * * *]": a schedule omitted by amendment, its note marker 4 and the omission stars
# A title-case head ("First Schedule", "Appendix IV Permit to Fly (CAA Form 20b)"): a head only where the
# context confirms it (adapter._annex_head): the next line refers to the section it serves ("(see section 43)"),
# or, for a numbered head with a title, the line stands after the numbered body.
ANNEX_HEAD_TC = re.compile(r"^(?:The\s+)?(?:(?:First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth)\s+)?"
                           r"(?:Schedule|Appendix|Annexure|Annex)(?:(?:\s*[-\u2013\u2014]\s*|\s+)(?:[IVXLC]+|\d{1,3}|[A-Z]))?"
                           r"\s*[.:]?\s*$")
ANNEX_TITLED = re.compile(r"^(?:Schedule|Appendix|Annexure|Annex)\s+(?:[IVXLC]+|\d{1,3}|[A-Z])\s+(?!to\b|of\b|and\b)"
                          r"[A-Z(][^.;:]{3,}$")
SEE_REF = re.compile(r"^\(\s*see\s+(?:sections?|rules?|regulations?|articles?|clauses?|paras?|paragraphs?)\b", re.I)


def classify(line):
    """(division, rank, label, num) | (provision, None, label, num) | None, for one line of text."""
    for r, rx in DIV_RE:
        m = rx.match(line)
        if m:
            w = m.group("w").lower()
            rest = line[m.end():].strip(" .:-–—")
            if w in AMBIG and not (m.group("w").isupper() or not rest):
                break
            return ("division", r, m.group("w") + " " + m.group("num"), m.group("num"))
    else:
        for r, rx in DIV_TIGHT:
            m = rx.match(line)
            if m:
                return ("division", r, m.group("w") + " " + m.group("num"), m.group("num"))
    m = PROV_RE.match(line)
    if m:
        return ("provision", None, m.group("lab"), m.group("num"))
    return None


def printed_label(line):
    """The label as printed on the line ("PART- I"), where classify gives the canonical "PART I" used in keys.
    label_raw is read from the text, never rebuilt (C06_labels)."""
    for _, rx in DIV_RE + DIV_TIGHT:
        m = rx.match(line)
        if m:
            return m.group("lab").strip()
    m = PROV_RE.match(line)
    return m.group("lab").strip() if m else None


def canon(label):
    return re.sub(r"\s+", " ", label.strip().lower())


# Numbered sections with no label word ("1." on its own line, "1. The scheme ...", "1. Short title.--(1)"; the
# right-to-left text layer of Dhivehi gives ".1"). A bare number is never a label by itself: it is taken only in
# a document with no word-labelled provision, at a block start, and only as part of a run 1, 2, 3, ... of length
# >= NUM_RUN_MIN (a run may restart at 1, as schedules do). Excluded: "1)" and "(1)" list items, "1.1" sub-points,
# numbers of four digits (years), table-of-contents lines (dot leaders), and bare digits without a point (page numbers).
# A section inserted or substituted by amendment opens with the editor's bracket ("[3. Dearness Allowance.- ...",
# "[3." alone): the bracket is part of the printed label, the number is the section's.
# A number fused to its heading with no space ("25.Statutes.\u2014") is a label when the heading closes with a dash.
BIDI = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069]")
# A lettered number may carry a hyphen ("3-A.", Pakistan Code revised editions).
NUMSEC_RE = re.compile(r"^(?:\[?(?P<a>\d{1,3})(?P<s>(?:[-.]?[A-Z]{1,2})?)\.(?![\d.])(?=\s|$|[\u2013\u2014-]|[A-Z][^.]{0,120}\.\s*(?:-{1,3}|[\u2013\u2014]))|\.(?P<b>\d{1,3})(?=\s|$))")
# An editorial omission mark ("1[\u2026\u2026\u2026]", "[......]") is not a dot leader.
OMISSION = re.compile(r"\[\s*(?:[.\u2026]\s*){2,}\]")
LEADER = re.compile(r"(?:\.\s?){4,}|\u2026{2,}|_{4,}")
NUM_RUN_MIN = 2
# A line that is only a section number ("9.") or a number with a heading closed by a dash ("10. Powers.---"):
# a section head even where the line before it is a fragment (marginal notes and columns interleave there).
BARE_HEAD = re.compile(r"^\[?\d{1,3}(?:-?[A-Z]{1,2})?\.\s*$|^\[?\d{1,3}(?:-?[A-Z]{1,2})?\.\s+[^.]{1,120}\.\s*(?:-{2,3}|[\u2013\u2014])")


def numbered(line):
    """(label, n) when the line opens with a section number, else None. The label is the line's own
    characters with bidi controls removed, e.g. "1." or ".1"."""
    s = BIDI.sub("", line).strip()
    if LEADER.search(OMISSION.sub("", s)):
        return None
    m = NUMSEC_RE.match(s.replace("\u2024", "."))     # one character for one: offsets stay those of s
    if not m:
        return None
    return (s[m.start():m.end()], int(m.group("a") or m.group("b")))


def numbered_runs(cands):
    return {i for r in numbered_run_list(cands) for i, _ in r}


def numbered_run_list(cands):
    """As numbered_runs, but the accepted runs as lists of (index, n), in text order. A candidate may carry a
    third element, true for a lettered number ("3A."): it continues an open run at the same number."""
    """cands: [(index, n)] in text order -> set of indexes in accepted runs. A run is 1, 2, ... in steps of one;
    a candidate that neither continues the open run nor starts a new one at 1 is skipped. Indexes are body line
    positions, so consecutive lines differ by one."""
    runs, cur = [], []
    for c in cands:
        i, n = c[0], c[1]
        if cur and (n == cur[-1][1] + 1 or (len(c) > 2 and c[2] and n == cur[-1][1])):
            cur.append((i, n))
        elif len(cur) == 1 and runs and n == runs[-1][-1][1] + 1:
            cur = runs.pop()             # a lone "1." (a note marker) between items n - 1 and n: the run goes on
            cur.append((i, n))
        elif cur and runs and n == runs[-1][-1][1] + 1 and len(cur) < len(runs[-1]):
            nested = cur                 # a shorter list 1, 2, ... inside item n - 1: the outer run goes on, the
            cur = runs.pop()             # list stays a run of its own (the enumeration tests judge it)
            cur.append((i, n))
            runs.append(nested)
        elif n == 1 and not (len(c) > 2 and c[2]):
            if cur:
                runs.append(cur)
            cur = [(i, n)]
    if cur:
        runs.append(cur)
    runs.sort(key=lambda r: r[0][0])
    return [r for r in runs if len(r) >= NUM_RUN_MIN and not _contents(r)]


def _contents(run):
    """A run of >= 3 items on consecutive lines (each item one line) is a contents list or an enumeration,
    not a run of sections."""
    return len(run) >= 3 and all(b[0] - a[0] == 1 for a, b in zip(run, run[1:]))


# A line naming another act's section with its title in brackets, as items of a list ("Section 120 (Accountability
# of officers);"), cites a provision; it does not open one.
CITE_REST = re.compile(r"^\((?P<t>[^()]*(?:\([^()]*\)[^()]*)*)\)\s*(?P<p>[;,.]?)$")


def cited_rest(line, label):
    """'list' when the words after the label are only a bracketed title closed by ; or , or .; 'bare' when they
    are only a bracketed title; else None. A bracketed subsection mark ("(1)", "(a)") is not a title."""
    k = line.find(label)
    rest = line[k + len(label):].strip() if k >= 0 else ""
    m = CITE_REST.match(rest)
    if m and not re.fullmatch(r"\s*[0-9a-zA-Z]{1,4}\s*", m.group("t")):   # "(1)", "(a)": a subsection mark
        return "list" if m.group("p") else "bare"
    return None


# Navigation before the body: a contents heading, and the markers that end it.
CONTENTS_HEAD = re.compile(r"^(?:(?:table\s+of\s+)?contents|arrangement\s+of\s+(?:sections|regulations|rules|articles|clauses)"
                           r"|sommaire|table\s+des\s+mati[eè]res|[ií]ndice|contenido)\s*[.:]?\s*$", re.I)
BODY_START = re.compile(r"^(?:preamble\b|be\s+it\s+enacted|whereas\b|now,?\s+therefore\b)", re.I)
# Item ends of an enumeration ("..., or", "..., and", "...;"): list items, not sections.
LIST_END = re.compile(r"(?:,\s*(?:or|and|ou|et|o|y|und|oder)|;)\s*$", re.I)
# Editorial footnote texts of revised editions ("See now s. 99 ...", "Subs. by ...", "This section has been
# amended ..."): printed notes about the text, never enacted words. OCR variants of "See" are seen ("Sec now").
_ED_WORDS = (r"(?:See\s+now|Sec\s+now|This\s+section\s+has\s+been\s+amended|For\s+rules\s+as\s+to"
             r"|(?:Subs?|Substituted|Ins|Inserted|Omitted|Added|Deleted|Del|Rep|Repealed)[.:,]?\s*(?:by|vide)\b)")
EDITORIAL = re.compile(r"^(?:[0-9]{1,2}\.\s*)?" + _ED_WORDS, re.I)
# A footnote of a revised edition as its own line: the note number, a space (no full stop) and the note words
# ("4 Subs. Vide the Khyber Pakhtunkhwa Act No. IV of 2011.", "2 Subs, vide W. P. Act XVI of 1957.").
FOOTNOTE = re.compile(r"^[0-9]{1,2}\s*(?-i:(?=[A-Z]))" + _ED_WORDS, re.I)
SIDE_NOTE = re.compile(r"^(?:amended|inserted|substituted|revoked|omitted|added|repealed)$", re.I)


# "Section 8 of the principal Act is repealed", "Section 2 of Act 2 of 2003 ...": the label names a provision of
# another (amended) act; the line is text of the amending provision, never a heading of this one.
ACT_REF = re.compile(r"^(?:of|in)\s+(?:the\s+)?(?:principal\s*act|said\s+act|act\s+(?:no\.?\s*)?\d+\s+of\s+\d{4}"
                     r"|[A-Z][\w ,()]{0,80}?\bact,?\s+\d{4})\b", re.I)


# "Article 88 of the Constitution ... read with", "Article 127 thereof;": a cited provision, not a heading.
CONST_REF = re.compile(r"^(?:of\s+the\s+Constitution\b|thereof\b|read\s+with\b)")


# "Rule 2 (3) of" ending the line (a margin note citing another code, its words on the next lines): a cited
# provision; a heading line never ends in "of".
DANGLING_REF = re.compile(r"(?:\([0-9A-Za-z]{1,4}\)\s*)*(?:of|in|under)(?:\s+the)?\s*", re.I)


def act_reference(line, label):
    k = line.find(label)
    rest = line[k + len(label):].strip() if k >= 0 else ""
    return bool(ACT_REF.match(rest) or CONST_REF.match(rest) or DANGLING_REF.fullmatch(rest))


# A division head that is only a Roman number and a title ("III. Порядок роботи Групи", "II. GENERAL"), Cyrillic
# look-alike letters (І, Х) read as Latin. Taken only in a numbered-section text, as a run I, II, III, ...
ROMAN_HEAD = re.compile(r"^\s*(?P<num>[IVXІХ]{1,6})\.\s+(?P<t>[^\W\d_a-zа-яіїєґ].{0,110})$")
CYR_ROMAN = str.maketrans({"І": "I", "Х": "X"})


def roman_head(line):
    """The Latin Roman number of a head line ("III"), or None."""
    m = ROMAN_HEAD.match(line)
    if not m or m.group("t").rstrip().endswith((";", ",")):
        return None
    return m.group("num").translate(CYR_ROMAN)


ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def label_number(num):
    """The integer of a designation ("12", "12A", "IV"), or None (words, lettered)."""
    m = re.match(r"\d+", num)
    if m:
        return int(m.group(0))
    if num and all(ch in ROMAN for ch in num):
        t = 0
        for a, b in zip(num, num[1:] + " "):
            v = ROMAN[a]
            t += -v if ROMAN.get(b, 0) > v else v
        return t
    return None


def label_steps(cls, first_max, share):
    """Gate on a document's labels, one sequence per label word. None when the labels read as a sequence: each
    word's first number <= first_max, or a short run (< 3 labels) of an extract; and at least `share` of the
    steps are +1, 0 (a repeated heading) or a restart at 1. Else a short reason string."""
    seqs = {}
    for c in cls:
        d = (c[3] or "").strip()
        # a lone C, D, L or M ("PART C") is a lettered designation, not the Roman 100, 500, 50, 1000
        n = None if d in ("C", "D", "L", "M") else label_number(d)
        if n is not None:
            w = c[2].split()[0].lower() if c[2].split() else ""
            if w.lstrip("[")[:1].isdigit():     # "[3." is an amended section label: same sequence as "3." 
                w = ""                  # a bare number ("3.", "12A.") has no label word: one sequence
            seqs.setdefault(w, []).append(n)
    good = tot = 0
    for w, ns in seqs.items():
        if ns[0] > first_max and len(ns) >= 3:
            return "first:%s=%d" % (w, ns[0])
        for a, b in zip(ns, ns[1:]):
            tot += 1
            good += b == a + 1 or b == a or b == 1
    if tot >= 2 and good < share * tot:
        return "steps:%d/%d" % (good, tot)
    return None
