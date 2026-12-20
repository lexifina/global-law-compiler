"""Polish amending instructions: effect assertions read from the acting text.

Records only. Nothing here applies an effect to any text (decision: no automatic
application). Every record keeps character spans into the provision body so that it
can be retracted without touching the candidate spans it was read from.

Reading rules (glc-p4-pl effects-1):
  * quoted text („ … ”, nested) is masked before any search, so acts or labels cited
    inside new wording never become targets;
  * the target act is the first "<act word> z dnia D M Y r." of the clause or of its
    lead-in, up to the closing parenthesis of the first "(Dz. U.|M. P." group after it;
    later "w brzmieniu nadanym ustawą …" groups are not the target;
  * list items ("- 1)", "- a)", "- " after a colon) inherit act and target components
    from their lead-in; a component of equal or higher rank starts a new path;
  * components are read from the clause text before the action words, and for repeal
    and insert also from the words after them; "po X"/"przed X" give the anchor;
  * operation from the action words (table below); a clause may carry several.

Added in pl-effect/3 (dev round r2):
  * labels keep superscript digits and modifier letters (241²⁵ᵃ, 33ᵃ);
  * "ppkt", "poz."/"pozycja" and "kolumna" are components; "poz." inside a gazette
    parenthesis "(Dz. U. … poz. 12)" is not;
  * an annex named with no number ("w załączniku wprowadza się", "w załączniku „Tytuł”",
    "w załączniku do rozporządzenia") is ("załącznik", ""); "załącznik do niniejszego …"
    (the amending act's own annex, the source of new wording) is not a target;
  * a lead-in ending in ":" followed by numbered items is a group lead-in even without
    the words "wprowadza się zmiany";
  * inside a table cell (after lp., poz., kolumna, rubryka) "w X w Y" is read in written
    order, and list items descend from the whole cell path;
  * "tiret drugie", "tiret pierwsze i drugie" give ordinal labels 2 and 1,2.

Added in pl-effect/4 (dev round r3):
  * "wprowadzenie do wyliczenia" (any case) and "część wspólna" are components with an empty
    label, below every numbered unit; "zdanie drugie" is ("zdanie", "2");
  * "część II", "część A", "część 3" is ("część", label), between tabela and rozdział;
    "w części dotyczącej …" (no label) is not a unit;
  * "kolumna nr 4" is ("kolumna", "4");
  * a bare list item written with several dashes ("- - ") is one level deeper per dash;
  * a punctuation mark replaced by another ("kropkę zastępuje się średnikiem") records the
    two words as old and new text spans and the marks in "punctuation".

Added in pl-effect/5 (dev round r4):
- the component grupa; NAMED units (część, grupa) followed by a quoted title take the title as label
  ("w części „Grupa U - …”"); a quote right after część/grupa is not an insert anchor;
- dotted table labels with a letter prefix (poz. U.01.01); "lp. od 25 do 28" is the range 25-28;
  an ordinal before the word ("w II tabeli");
- the first token after "lit." is always a label, also i, o, u, w, z ("w lit. i średnik …");
  "lit. k oraz I" reads the capital I as l (masked copy only);
- new text without quotes after "brzmienie:" / "w brzmieniu:" ends at the next clause
  (" - w poz. …") or the segment end, trimmed; marked new_text_unquoted.

Added in pl-effect/14 (round r10):
- dotted numeric labels are kept whole for pkt, ppkt, ust., tabela, rozdział and rysunek
  ("w pkt 2.3.4 ppkt 2.3.4.4"), also in lists and ranges ("pkt 5.1-5.4"); "w pkt 2.3 pkt 2.3.5"
  refines to pkt 2.3.5; art. and § labels are still cut at the first dot;
- "zdanie wstępne" (any case) is a component with an empty label, like wprowadzenie do wyliczenia;
- rysunek / rys. with a number is a component below akapit; "opis (pod|nad) rysunku N" and
  "podpis pod rysunkiem N" are ("rysunek", N), ("opis"|"podpis", ""); a figure named without a
  number and "opis" not followed by a figure are not units.
Added in pl-effect/15 (full passes 13 and 14 compared row by row):
- a segment that begins inside unquoted new wording of the previous item starts after the list mark
  that follows the unmatched closing quote of that wording (" ” , patrz oryginał - w pkt …");
- "w zdaniu wstępnym w § 1" (an introductory part, "w", then a higher unit) is one path:
  § 1, zdanie wstępne.
The adapter (effect_rows) gives an effect that names no act the act named by the amending act's
title (ext.act_basis = "title") or marks it ext.act_unresolved.
"""
from __future__ import annotations

import re

GRAMMAR = "pl-effect/15"
MONTHS = {m: i + 1 for i, m in enumerate(
    "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia".split())}
OPEN, CLOSE = "\u201e", "\u201d"
UNQ_END_RE = re.compile(CLOSE + r"\s*[,;.]?\s*(?:patrz\s+oryginał\s*)?-\s+")  # unquoted new wording ends, a list mark follows
MASK = "\u00b7"

ACT_WORD = (r"(?:[Ww]\s+)?(?P<kw>ustaw(?:ie|a|y|ą)|rozporządzeni(?:u|e|a|em)|dekre(?:cie|t|tu)|"
            r"obwieszczeni(?:u|e)|[Pp]rocedur(?:a|y|ze|ę)|[Kk]odeks(?:u|ie)?|uchwa(?:le|ła|ły)|zarządzeni(?:u|e)|umow(?:ie|a)|konwencji|"
            r"Ustaw(?:ie|a)|Rozporządzeni(?:u|e)|Dekre(?:cie|t)|Uchwa(?:le|ła)|Zarządzeni(?:u|e)|Obwieszczeni(?:u|e))")
DATE = r"z\s+dnia\s+(?P<d>\d{1,2})\s+(?P<m>" + "|".join(MONTHS) + r")\s+(?P<y>\d{4})\s*r\."
ACT_RE = re.compile(ACT_WORD + r"\b(?P<mid>[^;:\n]{0,160}?)" + DATE)
# codes named without a date: (nominative, locative, genitive) of the words after "Kodeks"
CODES = [
    ("postępowania w sprawach o wykroczenia",) * 3, ("postępowania administracyjnego",) * 3,
    ("postępowania cywilnego",) * 3, ("postępowania karnego",) * 3, ("spółek handlowych",) * 3,
    ("wykroczeń",) * 3, ("pracy",) * 3, ("zobowiązań",) * 3,
    ("karny wykonawczy", "karnym wykonawczym", "karnego wykonawczego"),
    ("karny skarbowy", "karnym skarbowym", "karnego skarbowego"),
    ("karny wojskowy", "karnym wojskowym", "karnego wojskowego"),
    ("rodzinny i opiekuńczy", "rodzinnym i opiekuńczym", "rodzinnego i opiekuńczego"),
    ("rodzinny", "rodzinnym", "rodzinnego"), ("cywilny", "cywilnym", "cywilnego"), ("karny", "karnym", "karnego"),
    ("handlowy", "handlowym", "handlowego"), ("morski", "morskim", "morskiego"), ("celny", "celnym", "celnego"),
    ("wyborczy", "wyborczym", "wyborczego"), ("drogowy", "drogowym", "drogowego"), ("lotniczy", "lotniczym", "lotniczego"),
]
_CODE_FORM = {}
for _c in CODES:
    for _f in _c:
        _CODE_FORM.setdefault(_f, "Kodeks " + _c[0])
_ALT = "|".join(re.escape(f).replace(r"\ ", r"\s+") for f in sorted(_CODE_FORM, key=len, reverse=True))
_END = r"(?![\wąćęłńóśźż])"
# "W Kodeksie pracy", "ustawy - Kodeks karny"; a genitive "Kodeksu pracy" only at the start of a title rest
CODE_RE = re.compile(r"(?:(?<![\wąćęłńóśźż])[Ww]\s+(?P<kl>Kodeksie)|(?<=[-\u2013\u2014])\s*(?P<kn>Kodeks))\s+(?P<name>" + _ALT + ")" + _END)
CODE_PRE = re.compile(r"(?:\s|-|\d+[a-z]*\)|[a-z]{1,3}\)|Art\.\s*\d+[a-z]*\.|§\s*\d+[a-z]*\.)*")
CODE_GEN_RE = re.compile(r"\s*(?P<kn>Kodeksu)\s+(?P<name>" + _ALT + ")" + _END)
GAZ_RE = re.compile(r"\(\s*(?:Dz\.\s*U\.|M\.\s*P\.|Dz\.\s*Urz\.)")

GROUP_RE = re.compile(r"wprowadza\s+się\s+(?:następujące\s+)?zmian[yę]|ulega(?:ją)?\s+następującym\s+zmianom|"
                      r"ulega\s+następującej\s+zmianie|ulega(?:ją)?\s+zmianom\s+następującym|ulega\s+zmianie\s+następującej|"
                      r"wprowadza\s+się\s+następującą\s+zmianę")
VERBS = [  # (regex, action, kind) kind: unit = units named; words = quoted words
    (r"otrzymuj[eą]\s+oznaczenie", "renumber", "unit"),
    (r"otrzymuj[eą]\s+(?:następujące\s+)?brzmienie(?:\s+następujące)?", "substitute", "unit"),
    (r"[Zz]astępuje\s+się|[Zz]astępują\s+się", "substitute", "words"),
    (r"[Dd]odaje\s+się|[Dd]odają\s+się|[Dd]opisuje\s+się", "insert", "unit"),
    # "średnik zastępuje się przecinkiem i dodaje lit. h": a second verb sharing "się"
    (r"(?<= i )dodaj[eą](?=\s+(?:art\.|ust\.|pkt|lit\.|§|tiret|zdani|akapit|poz\.|lp\.|wyraz|kolumn|rubryk|załącznik|rozdział|oddział|dział))",
     "insert", "unit"),
    (r"[Uu]chyla\s+się|[Tt]raci\s+moc(?![a-ząćęłńóśźż])|[Tt]racą\s+moc(?![a-ząćęłńóśźż])", "repeal", "unit"),
    (r"[Ss]kreśla\s+się", "omit", "unit"),
]
VERB_RE = re.compile("|".join("(?P<v%d>%s)" % (i, v[0]) for i, v in enumerate(VERBS)))

# component keyword -> (canonical, rank); lower rank is higher in the hierarchy
COMP = [
    (r"[Zz]ałącznik(?:u|i|ów|a|om|iem)?(?:\s+nr)?", "załącznik", 0), (r"[Ss]pis(?:ie|u)?\s+treści", "spis treści", 1.4), (r"odnośnik(?:u|a|i)?(?:\s+nr)?", "odnośnik", 0),
    (r"tytu(?:łu|łem|le|ł)(?=\s)", "tytuł", 1.55), (r"księg(?:ach|om|a|i|ę|ą)|księdze", "księga", 1.52),
    (r"blok(?:u|iem|i)?\s+tematyczn(?:ym|ego|y|ych)", "blok tematyczny", 1.8),
    (r"badani(?:em|e|u|a)\s+o\s+symbolu", "badanie", 1.9), (r"akapi(?:tów|tem|tu|cie|ty|t)", "akapit", 8.5), (r"dzia(?:łu|ły|le|ł)", "dział", 1.6),
    (r"rozdzia(?:łów|łem|łu|ły|le|ł)", "rozdział", 2), (r"oddzia(?:łu|ły|le|ł)", "oddział", 3),
    (r"tabel(?:ach|ami|i|a|ę)(?:\s+nr)?", "tabela", 1),
    (r"[Aa]rt\.", "art.", 4), (r"§§?", "§", 5), (r"ust\.", "ust.", 6), (r"pkt", "pkt", 7),
    (r"ppkt", "ppkt", 7.5), (r"lit\.", "lit.", 8), (r"lp\.", "lp.", 8), (r"tiret", "tiret", 9),
    (r"poz\.|pozycj(?:a|i|ę|ach|om|ami)", "poz.", 8), (r"kolumn(?:a|ie|y|ę|ach|om)(?:\s+nr)?", "kolumna", 9),
    (r"rubryk(?:a|i|ę|ach|om)?", "rubryka", 9), (r"liczb(?:y|ie|ą|a)|L\.(?=\s*\d)", "liczba", 7),
    (r"artykuł(?:u|ie|em|y|ów)?", "art.", 4), (r"ustęp(?:u|ie|em|y|ów)?", "ust.", 6),
    (r"paragraf(?:u|ie|em)?", "§", 5), (r"punkt(?:u|cie|em|y|ów)?", "pkt", 7),
    (r"wprowadzeni(?:e|u|a|em)\s+do\s+wyliczenia", "wprowadzenie do wyliczenia", 10),
    (r"częś(?:ć|ci|cią)\s+wspóln(?:a|ej|ą)", "część wspólna", 10), (r"zdani(?:e|u|a|em)\s+wstępn(?:e|ym|ego)", "zdanie wstępne", 10), (r"zdani(?:e|u|a|em)", "zdanie", 10),
    (r"rysun(?:ek|ku|kiem|ki|ków|kach)|[Rr]ys\.", "rysunek", 8.6),
    (r"opis(?:ie|u|em)?(?:\s+(?:pod|nad))?(?=\s+(?:rysun|[Rr]ys\.))", "opis", 8.7),
    (r"podpis(?:ie|u|em)?(?:\s+(?:pod|nad))?(?=\s+(?:rysun|[Rr]ys\.))", "podpis", 8.7),
    (r"częś(?:ć|ci|cią)", "część", 1.5), (r"grup(?:a|ie|y|ę|ą)", "grupa", 1.7),
]
BARE = ("wprowadzenie do wyliczenia", "część wspólna", "spis treści", "zdanie wstępne", "opis", "podpis")  # components named without a label
INTRO = ("wprowadzenie do wyliczenia", "część wspólna", "zdanie wstępne")  # parts of the unit that may be named after them
PART_LBL = re.compile(r"\s*(?:nr\s+)?(?P<n>[IVXLC]+|[A-Z]|\d+[a-z]*)\.?(?![\wąćęłńóśźż])")
PUNCT = {"kropk": ".", "średnik": ";", "przecin": ",", "dwukrop": ":"}
PUNCT_OLD = re.compile(r"(?<![\wąćęłńóśźż])(?P<w>kropk[ęa]|średnik|przecinek|dwukropek)(?![a-ząćęłńóśźż])")
PUNCT_NEW = re.compile(r"\s+(?P<w>średnikiem|przecinkiem|kropką|dwukropkiem)(?![a-ząćęłńóśźż])")
NOTLBL = r"(?!(?:w|i|z|o|u|we|ze|do|po|na|od|za|oraz)(?![a-ząćęłńóśźż]))(?!(?:ust|pkt|lit|lp|poz|art|ppkt|rys)\.)"
# a unit abbreviation ("w załączniku ust. 1", "w załączniku pkt. 2") is the next unit, not a label
SPACED = (r"\d+ (?!(?:w|i|z|o|u|a|we|ze|do|po|na|od|za)(?![a-ząćęłńóśźż]))[a-z]{1,2}"
          r"(?=\s+(?:i|oraz|lub|dodaje|dodają|w\s+brzmieniu|otrzymuj|uchyla|skreśla)(?![a-ząćęłńóśźż])|\s*,|\s*$)")
LBL = r"(?:" + SPACED + r"|\d+(?:\.\d+)*[a-z]*[\u00b9\u00b2\u00b3\u2070-\u2079\u207f\u1d43-\u1dbf]*(?:\^\d+)?|" + NOTLBL + r"[a-z]{1,3}(?![a-ząćęłńóśźż]))"
LBL = r"(?:[A-Z]{1,2}\.\d+(?:\.\d+)*|" + LBL + ")"  # dotted table labels with a letter prefix (U.01.01)
LBL1 = LBL
LBL = "(?:" + LBL + r")(?:(?:-|\s*[\u2013\u2014]\s*)" + "(?:" + LBL + "))?"  # ranges 24a-24g
# the first token after "lit." is always a label, also the letters i, o, u, w, z (lit. i)
LIT_FIRST = r"(?:(?<=lit\. )|(?<=lit\.))[a-z]{1,3}(?![a-ząćęłńóśźż])(?:(?:-|\s*[\u2013\u2014]\s*)(?:" + LBL1 + "))?"
COMP_RE = re.compile(r"(?<![\wąćęłńóśźż])(?P<kw>" + "|".join("(?P<c%d>%s)" % (i, c[0]) for i, c in enumerate(COMP)) +
                     r")(?![a-ząćęłńóśźż])(?:\s*(?P<lbl>od\s+" + LBL1 + r"\s+do\s+" + LBL1 + "|" + "(?:" + LIT_FIRST + "|" + LBL + ")" +
                     r"(?:\s*(?:,|i|oraz|albo|lub)\s*" + LBL + r")*))?")
FROM_TO = re.compile(r"od\s+(\S+)\s+do\s+(\S+)$")
LIT_I = re.compile(r"(lit\.\s+[a-z]{1,3}(?:\s*(?:,|i|oraz|lub)\s*[a-z]{1,3})*\s*(?:,|\si|oraz|lub)\s+)I(?![\wąćęłńóśźż])")
CITE_BEFORE = re.compile(r"(?<![\wąćęłńóśźż])(?:wymienion|określon)[a-ząćęłńóśźż]*\s+w\s+$|(?<![\wąćęłńóśźż])mowa\s+w\s+$")
NAMED = ("część", "grupa")  # components that may be named by a quoted title: w części „Grupa U”, w grupie „…”
ROMAN = re.compile(r"[IVXLC]+$")
STRUCT = ("księga", "tytuł", "dział", "rozdział", "oddział")  # structural units, often numbered in roman figures (tytuł VI)
ROMAN_LBL = re.compile(r"\s*(?P<n>[IVXLC]+[a-z]?(?:\s*(?:,|i|oraz)\s*[IVXLC]+[a-z]?)*)(?![\wąćęłńóśźż])")
HEAD_BEFORE = re.compile(r"(?<![\wąćęłńóśźż])(?:nazw[aęy]|tytuł|tytule)\s+$")  # "nazwa tytułu VI": the heading
SCOPE_RE = re.compile(r"(?<![\wąćęłńóśźż])(?:użyt[eyaą]\s+w\s+(?:całej\s+)?(?:ustawie|rozporządzeniu|kodeksie)"
                      r"|w\s+całej\s+(?:ustawie|rozporządzeniu)|w\s+całym\s+(?:rozporządzeniu|kodeksie|tekście))(?![a-ząćęłńóśźż])")
LIST_LEAD = re.compile(r"[\s\-\u2013]*(?:(?:\d+[a-z]*|[a-z]{1,2})\)[\s\-\u2013]*)?")  # "1) " before a quote
NEW_COLON = re.compile(r"\s*(?:w\s+brzmieniu(?:\s+następującym)?)?\s*:[ \t]*\n?\s*")
TITLE_BEFORE = re.compile(r"(?:(?<![\wąćęłńóśźż])[Cc]zęś(?:ć|ci)|(?<![\wąćęłńóśźż])grup(?:a|ie|y|ę|ą))(?:\s+[A-Z0-9IVX]{1,4}\.?)?\s*$")
CLAUSE_START = re.compile(r"(?:\s-|\n[ \t]*(?:-[ \t]+)*(?:[a-z]{1,3}|\d+[a-z]*)\)|\s-[ \t]+(?:-[ \t]+)*(?:[a-z]{1,3}|\d+[a-z]*)\))"
                          r"\s+(?=(?:w|we|po|przed)\s|lp\.|poz\.|pkt\s|ust\.|art\.|lit\.|kolumn|rubryk|§|tiret"
                          r"|(?:część|grupa|jednostka|tabela|załącznik|akapit|ppkt|rozdział|oddział|dział|tytuł|odnośnik|wiersz)\s)")
# a list item that opens a new clause ("\n c) lp. 256 otrzymuje", "- c) lp.") ends an unquoted new text
WORD_UNITS = ("artyk", "ustęp", "parag", "punkt", "tiret", "zdani", "akapi")  # unit names written as full words
ORD = {"pierwsz": "1", "drug": "2", "trzec": "3", "czwart": "4", "piąt": "5", "szóst": "6", "siódm": "7",
       "ósm": "8", "dziewiąt": "9", "dziesiąt": "10"}
ORD_RE = "(?:" + "|".join(ORD) + r")[a-ząćęłńóśźż]*"
DOTNUM = ("pkt", "ppkt", "ust.", "tabela", "rozdział", "rysunek")  # units whose labels may be dotted numbers (pkt 2.3.4)
DOTNUM_LBL = re.compile(r"\d+(?:\.\d+)+[a-z]*(?:-\d+(?:\.\d+)+[a-z]*)?")  # one label or a range 5.1-5.4
DOTTED = ("lp.", "rubryka", "poz.", "blok tematyczny", "badanie")  # canonical components whose labels may be dotted (45.2)
TABLE = ("lp.", "poz.", "kolumna", "rubryka")  # table-cell components: inside a cell the path follows written order
ANNEX_BARE = re.compile(r"[Zz]ałącznik(?:u|a|iem)?$")  # singular forms; plural "załącznikach" is not one annex
GAZ_ANY = re.compile(r"(?:Dz\.\s*U\.|M\.\s*P\.|Dz\.\s*Urz\.)[^()]{0,80}$")
EXTRA_RE = re.compile(r"wprowadzenie\s+do\s+wyliczenia|część\s+wspólna|zdanie\s+(?:pierwsze|drugie|trzecie|\w+)|"
                      r"wyszczególnienie")
LIST_RE = re.compile(r":[ \t]*\n\s*-[ \t]+\d+[a-z]*\)")
# a dash after a comma (", - w opisie …") opens a sibling dash item as after a newline
MARK_RE = re.compile(r"(?:(?<=\n)|(?<=:)|(?<=;)|(?<=,))[ \t]*(?P<d>-(?:[ \t]+-)*)[ \t]+(?:(?P<n>\d+[a-z]*)\)|(?P<l>[a-z]{1,3})\)|(?=\S))")


def mask_quotes(s: str) -> tuple[str, list[tuple[int, int]]]:
    """Mask every top-level quote „…” (marks included) with MASK, keeping newlines and
    length; return the quote spans [start, end). An unclosed quote runs to the end."""
    out, spans, depth, start = list(s), [], 0, 0
    for i, ch in enumerate(s):
        if ch == OPEN:
            if depth == 0:
                start = i
            depth += 1
        if depth and ch != "\n":
            out[i] = MASK
        if ch == CLOSE and depth:
            depth -= 1
            if depth == 0:
                spans.append((start, i + 1))
    if depth:
        spans.append((start, len(s)))
    return "".join(out), spans


def _close_paren(m: str, i: int) -> int:
    depth = 0
    for j in range(i, len(m)):
        if m[j] == "(":
            depth += 1
        elif m[j] == ")":
            depth -= 1
            if depth == 0:
                return j + 1
    return -1


def find_act(m: str, lo: int, hi: int, genitive: bool = False):
    """First act named in m[lo:hi]: dict(kw, date, span) or None. span ends after the
    first gazette parenthesis that follows the date (if one comes before hi). A code named
    without a date ("W Kodeksie postępowania cywilnego") gives dict(kw="kodek", name, span);
    genitive=True also reads "Kodeksu pracy" at lo (the rest of an amending title)."""
    a = ACT_RE.search(m, lo, hi)
    k = CODE_GEN_RE.match(m, lo, hi) if genitive else None
    k = k or CODE_RE.search(m, lo, hi)
    if k and k.groupdict().get("kl") and not CODE_PRE.fullmatch(m, lo, k.start()):
        k = None  # "o których mowa w Kodeksie pracy": a mention inside the clause, not the amended act
    if k and (not a or k.start() < a.start()):
        end = k.end()
        sp = re.compile(r"\s*").match(m, end, hi).end()
        if GAZ_RE.match(m, sp, hi):  # "W Kodeksie pracy (Dz. U. …)": the span takes the parenthesis
            c = _close_paren(m, sp)
            if c > 0:
                end = c
        name = _CODE_FORM[re.sub(r"\s+", " ", k.group("name"))]
        return {"kw": "kodek", "name": name, "span": [k.start("kl") if k.groupdict().get("kl") else k.start("kn"), end]}
    if not a:
        return None
    end = a.end()
    g = GAZ_RE.search(m, a.end(), hi)
    if g and not VERB_RE.search(m, a.end(), g.start()) and not GROUP_RE.search(m, a.end(), g.start()):
        c = _close_paren(m, g.start())
        if c > 0:
            end = c
    kw = a.group("kw").lower()
    date = "%s-%02d-%02d" % (a.group("y"), MONTHS[a.group("m")], int(a.group("d")))
    return {"kw": kw[:5], "date": date, "span": [a.start("kw"), end]}


def components(m: str, lo: int, hi: int, anchors: list | None = None,
               spans: list | None = None, src: str | None = None) -> list[list[tuple[str, str]]]:
    """Component paths named in m[lo:hi]. A component whose rank is not below the last
    one starts a new path that keeps the higher-ranked prefix."""
    paths: list[list[tuple[str, str, int]]] = []
    cur: list[tuple[str, str, int]] = []
    last_end = lo
    cite_end = None
    for c in COMP_RE.finditer(m, lo, hi):
        lbl_raw = (c.group("lbl") or "").strip()
        lbl_raw = re.sub(r"(?<=\d) (?=" + SPACED[4:] + ")", "", lbl_raw)  # "1 ba" = 1ba
        kw0 = c.group("kw")[:5].lower()
        c_lo, c_hi = c.start(), c.end()
        if kw0 in WORD_UNITS and "wstępn" not in c.group("kw") and not (lbl_raw and (lbl_raw[0].isdigit() or kw0 == "tiret")):
            # "1 ustępu", "trzecim ustępie", "ustępu trzeciego"
            pre = re.search(r"(?:^|[\s(])(?P<n>\d+[a-z]?|" + ORD_RE + r")\s+$", m[max(lo, c.start() - 24):c.start()])
            post = re.match(r"\s+(?P<n>" + ORD_RE + r"(?:\s*(?:,|i|oraz)\s*" + ORD_RE + r")*)(?![a-ząćęłńóśźż])",
                            m[c.end("kw"):hi])
            if pre and c.start() - len(pre.group(0)) + pre.start("n") - pre.start() >= last_end:
                n = pre.group("n")
                c_lo = c.start() - len(pre.group(0)) + pre.start("n") - pre.start()
            elif post:
                n = post.group("n")
                c_hi = c.end("kw") + post.end()
            elif kw0 == "parag" and re.match(r"\s*" + MASK, m[c.end("kw"):hi]):
                n = None  # "w paragrafie „401 …”": named by its quoted title (below)
            else:
                last_end = c.end()
                continue
            lbl_raw = "" if n is None else n if n[0].isdigit() else ",".join(
                next(v for k, v in ORD.items() if w.lower().startswith(k))
                for w in re.split(r"\s*(?:,|oraz)\s*|\s+i\s+", n) if w)
            c_hi = max(c_hi, c.end("kw"))
            if not (c.group("lbl") or "").strip():
                c_hi = c_hi if post else c.end("kw")
        i = next(k for k in range(len(COMP)) if c.group("c%d" % k))
        named = None
        word_named = COMP[i][1] in ("§", "poz.") and re.match(r"paragraf|pozycj", c.group("kw"))
        if (COMP[i][1] in NAMED or word_named) and src is not None:
            qn = re.match(r"\s*" + MASK + "+", m[c.end("kw"):hi])
            if qn and word_named and ("\n" in qn.group(0).strip() or len(qn.group(0).strip()) > 300
                                      or re.match(r"\s*(?:w\s+brzmieniu|o\s+brzmieniu)", m[c.end("kw") + qn.end():hi])):
                qn = None  # "dodaje się pozycję „…”" / "pozycja „…” w brzmieniu": the quote is wording, not a name
            if qn and not (COMP[i][1] == "część" and PART_LBL.match(m, c.end("kw"), hi)):
                # "w części „Grupa U - …”", "w grupie „Stanowiska …”": the quoted title names the unit
                q0, q1 = c.end("kw") + len(qn.group(0)) - len(qn.group(0).lstrip()), c.end("kw") + qn.end()
                named = src[q0:q1].strip(OPEN + CLOSE + " \t\n")
                lbl_raw, c_hi = "\x01", q1
        if named is not None:
            pass
        elif COMP[i][1] in BARE:
            lbl_raw, c_hi = "\x00", c.end("kw")
        elif COMP[i][1] == "tabela" and not lbl_raw and PART_LBL.match(m, c.end("kw"), hi) \
                and not PART_LBL.match(m, c.end("kw"), hi).group("n")[0].isdigit():
            # "w tabeli B", "w tabeli II": a letter or roman label after the word
            pl = PART_LBL.match(m, c.end("kw"), hi)
            lbl_raw, c_hi = pl.group("n"), c.end("kw") + len(pl.group(0).rstrip("."))
        elif COMP[i][1] == "tabela" and not lbl_raw:
            # "w II tabeli": the ordinal is written before the word
            pt = re.search(r"(?:^|\s)(?P<n>[IVXLC]+)\s+$", m[max(lo, last_end, c.start() - 10):c.start()])
            if not pt:
                last_end = c.end()
                continue
            lbl_raw, c_lo = pt.group("n"), c.start() - len(pt.group(0)) + pt.start("n")
        elif COMP[i][1] in ("część", "księga") and re.match(r"\s+" + ORD_RE + r"(?![a-ząćęłńóśźż])", m[c.end("kw"):hi]):
            po = re.match(r"\s+(?P<n>" + ORD_RE + r")(?![a-ząćęłńóśźż])", m[c.end("kw"):hi])
            lbl_raw = next(v for k, v in ORD.items() if po.group("n").lower().startswith(k))
            c_hi = c.end("kw") + po.end()  # "w części pierwszej w księdze drugiej"
        elif COMP[i][1] in STRUCT and not (lbl_raw and lbl_raw[0].isdigit()):
            rl = ROMAN_LBL.match(m, c.end("kw"), hi)
            if rl:
                lbl_raw, c_hi = rl.group("n"), c.end("kw") + rl.end() - rl.start()
        elif COMP[i][1] == "część":
            pl = PART_LBL.match(m, c.end("kw"), hi)
            if not pl:
                last_end = c.end("kw")
                continue
            lbl_raw, c_hi = pl.group("n"), c.end("kw") + len(pl.group(0).rstrip("."))
        if COMP[i][1] == "załącznik" and re.match(r"\s*do\s+niniejsz", m[c.end():c.end() + 20]):
            last_end = c.end()  # the amending act's own annex (source of the new wording), not a target
            continue
        if COMP[i][1] == "poz." and _in_gazette(m, c.start()):
            last_end = c.end()  # "(Dz. U. z 2020 r. poz. 12)": a gazette position, not a unit
            continue
        if not lbl_raw and COMP[i][1] == "załącznik" and ANNEX_BARE.match(c.group("kw")):
            lbl_raw = "\x00"  # "w załączniku wprowadza się", "w załączniku „Tytuł”": the act's only annex
        if not lbl_raw:
            last_end = c.end()
            continue
        if CITE_BEFORE.search(m[max(lo, c.start() - 40):c.start()]) or (
                cite_end is not None and re.fullmatch(r"\s*", m[cite_end:c.start()])):
            # "Interwencja wymieniona w § 3 pkt 5 rozporządzenia": a unit cited inside a title, not a path
            cite_end = last_end = max(c.end(), c_hi)
            continue
        cite_end = None
        if anchors is not None:
            pre = m[max(0, c.start() - 7):c.start()]
            if re.search(r"(?:^|\s)(?:po|przed)\s+$", pre):
                anchors.append([(COMP[k][1], named if lbl_raw == "\x01" else "" if lbl_raw == "\x00" else lbl_raw)
                                for k in range(len(COMP)) if c.group("c%d" % k)][0])
                last_end = c.end()
                continue
        i = next(k for k in range(len(COMP)) if c.group("c%d" % k))
        canon, rank = COMP[i][1], COMP[i][2]
        ft = FROM_TO.match(lbl_raw)
        if ft:
            lbl_raw = ft.group(1) + "-" + ft.group(2)  # "lp. od 25 do 28": an inclusive range
        parts = [re.sub(r"\s*[\u2013\u2014]\s*", "-", x) for x in
                 re.split(r"\s*(?:,|oraz|albo|lub)\s*|\s+i\s+", lbl_raw) if x]
        if lbl_raw == "\x00":
            parts = [""]
        elif lbl_raw == "\x01":
            parts = [named]
        elif canon == "tabela" and (ROMAN.match(lbl_raw) or re.fullmatch(r"[A-Z]", lbl_raw)):
            parts = [lbl_raw]
        elif canon in STRUCT and re.match(r"[IVXLC]", lbl_raw):
            parts = [x for x in parts if ROMAN.match(x.rstrip("abcdefgh"))]
        elif canon not in ("lit.", "tiret", "część"):
            parts = [x for x in parts if x[0].isdigit() or (canon in DOTTED and re.match(r"[A-Z]{1,2}\.\d", x))]
        if canon not in DOTTED and lbl_raw != "\x01":
            parts = [x if canon in DOTNUM and DOTNUM_LBL.fullmatch(x) else re.sub(r"\.\d.*$", "", x) for x in parts]
        gap = m[last_end:c_lo]
        last_end = c_hi if canon in BARE or canon == "część" or named is not None else max(c.end(), c_hi)
        if not parts:
            continue
        if spans is not None:
            spans.append((c_lo, c_hi))
        lbl = ",".join(parts)
        if cur and cur[-1][0] == canon and (canon in DOTTED or canon in DOTNUM) and lbl.startswith(cur[-1][1] + "."):
            cur[-1] = (canon, lbl, rank)  # "w lp. 45: - w lp. 45.2": the dotted label refines
            continue
        if cur and any(k in TABLE for k, _, _ in cur) and rank > 3 and re.fullmatch(r"\s*(?::\s*(?:-\s*)*)?(?:we?\s+)?", gap) \
                and not (canon in TABLE and any(k == canon for k, _, _ in cur)):
            # inside a table cell, "w lp. 1 w lit. b w kolumnie 3 w ust. 7": written order is the path
            cur.append((canon, lbl, rank))
            continue
        if cur and any(k == "zdanie" for k, _, _ in cur) and canon in ("pkt", "lit.", "tiret") \
                and 10 + rank / 10 > cur[-1][2] and re.fullmatch(r"\s*(?:we?\s+)?", gap):
            # "w zdaniu drugim w pkt 5 lit. a": points of the enumeration inside the sentence
            cur.append((canon, lbl, 10 + rank / 10))
            continue
        if cur and cur[-1][0] in INTRO and rank < cur[-1][2] and re.fullmatch(r"\s*we?\s+", gap) \
                and all(r != rank for _, _, r in cur):
            # "w zdaniu wstępnym w § 1": the introductory part of the unit named after it
            cur.append((canon, lbl, rank))
            cur.sort(key=lambda x: x[2])
            continue
        if cur and rank < cur[-1][2] and not gap.strip() and all(r != rank for _, _, r in cur):
            # genitive chain "ust. 2 art. 5", "1 ustępu artykułu 12": the higher unit follows
            cur.append((canon, lbl, rank))
            cur.sort(key=lambda x: x[2])
            continue
        if cur and rank <= cur[-1][2]:
            paths.append(cur)
            cur = [x for x in cur if x[2] < rank]
        cur.append((canon, lbl, rank))
    if cur:
        paths.append(cur)
    return [[(a, b) for a, b, _ in p] for p in paths]


def _join(ctx, own):
    """Inherited path ctx combined with own paths. Inside a table cell (ctx holds lp., poz.,
    kolumna or rubryka) an own path descends from the whole ctx unless it names again a table
    component or a unit of the structural prefix (cut there)."""
    if not own:
        return [list(ctx)] if ctx else []
    out = []
    ti = next((k for k, c in enumerate(ctx) if c[0] in TABLE), None)
    for p in own:
        r0 = min(_rank(c) for c in p)
        if p[0][0] in NAMED and _titled(p[0]) and ctx and max(_rank(c) for c in ctx) > _rank(p[0]):
            # a part named by its title („Organizacja udzielania świadczeń”) inside a row, column or
            # paragraph context lies within it; a part of the same kind with a title is a sibling
            sib = next((k for k, c in enumerate(ctx) if c[0] == p[0][0] and _titled(c)), None)
            out.append(list(ctx[:sib] if sib is not None else ctx) + list(p))
        elif ti is not None and r0 > 3:
            cut = next((k for k, c in enumerate(ctx) if c[0] == p[0][0] and (k <= ti or c[0] in TABLE)), None)
            if cut is None:  # a unit inside the cell named again (lit. e, then lit. f) as the last unit: a sibling
                cut = len(ctx) - 1 if ctx[-1][0] == p[0][0] else len(ctx)
            out.append(list(ctx[:cut]) + list(p))
        elif p[0][0] == "tabela" and ti is None and any(0 < _rank(c) < 4 for c in ctx):
            # "w części A: - w dziale I: - - w tabeli A": a table named inside the parts named before it;
            # a later table ("- - w tabeli B") replaces the earlier one and keeps the parts; a unit of
            # the text of a part (ust. 2) does not hold its tables
            out.append([c for c in ctx if _rank(c) < 4 and c[0] != "tabela"] + list(p))
        else:
            out.append([c for c in ctx if _rank(c) < r0] + list(p))
    return out


def _in_gazette(m: str, pos: int) -> bool:
    """True when pos lies in a gazette citation: an open parenthesis holding "Dz. U.", "M. P."."""
    depth, j = 0, pos - 1
    while j >= max(0, pos - 3000):
        if m[j] == ")":
            depth += 1
        elif m[j] == "(":
            if depth == 0:
                return bool(GAZ_RE.match(m, j))
            depth -= 1
        j -= 1
    return bool(GAZ_ANY.search(m, max(0, pos - 90), pos))


def _titled(c):
    """A named part whose label is a title, not a designation (część „Pozostałe wymagania”, not część B)."""
    return not re.fullmatch(r"[IVXLC]+|[A-Z]|\d+[a-z]*", c[1] or "")


def _rank(c):
    return next(r for _, k, r in COMP if k == c[0])


def _quote_after(spans, pos, limit):
    for s, e in spans:
        if s >= pos and s < limit:
            return [s, e]
    return None


def _quote_before(spans, lo, pos):
    best = None
    for s, e in spans:
        if s >= lo and e <= pos:
            best = [s, e]
    return best


AFTER_STOP = re.compile(r"\n|,?\s+-\s+(?:-\s+)?(?=[a-ząćęłńóśźż])|w\s+brzmieniu|;|\.(?=\s*$|\s+[A-ZĄĆĘŁŃÓŚŹŻ\u201e\u00b7])|,\s+a\s+|\s+oraz\s+(?=w\s)|:")


def _segments(m: str, start: int):
    """(level, seg_start, body_start, seg_end, label) for the lead-in and each list item."""
    marks = [x for x in MARK_RE.finditer(m) if x.start() >= start]
    segs = [(0, 0, 0, marks[0].start() if marks else len(m), None)]
    for i, x in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(m)
        lvl = 1 if x.group("n") else 2 if x.group("l") else 2 + x.group("d").count("-")
        segs.append((lvl, x.start() + len(x.group(0)) - len(x.group(0).lstrip(" \t")), x.end(), end,
                     x.group("n") or x.group("l")))
    return segs


def extract(text: str) -> dict:
    """Effect assertions of one provision body. Returns {"effects": [...], "groups": [...]}.
    Spans are [start, end) character offsets into text."""
    m, quotes = mask_quotes(text)
    m = LIT_I.sub(lambda x: x.group(1) + "l", m)  # "lit. k oraz I": a capital I written for l
    effects, groups = [], []
    g = GROUP_RE.search(m)
    lst = None if g else LIST_RE.search(m)  # "w załączniku nr 1 do rozporządzenia:" + numbered items
    segs = _segments(m, g.end() if g else lst.start() + 1 if lst else len(m))
    stack = []  # (level, path, act, group index)
    for lvl, s0, b0, s1, label in segs:
        while stack and stack[-1][0] >= lvl:
            stack.pop()
        ctx, act, gi = (stack[-1][1], stack[-1][2], stack[-1][3]) if stack else ([], None, None)
        scope = stack[-1][5] if stack else None
        verbs = [v for v in VERB_RE.finditer(m, b0, s1)
                 if not re.search(r"(?:^|[^\wąćęłńóśźż])[Nn]ie\s+$", m[max(0, v.start() - 6):v.start()])]
        # "nie traci mocy", "nie uchyla się": a negated verb states no change
        first = verbs[0].start() if verbs else (g.start() if (g and lvl == 0) else s1)
        tail = list(UNQ_END_RE.finditer(m, b0, first))
        if tail:
            # the segment began inside unquoted new wording of the previous item, which ends with an
            # unmatched closing quote (and "patrz oryginał") before a list mark: the item starts there
            b0 = tail[-1].end()
        own_act = find_act(m, b0, first)
        sc = SCOPE_RE.search(m, b0, first)
        if sc:
            scope = [sc.start(), sc.end()]  # "użyte w ustawie w różnych przypadkach wyrazy": the whole act
        lo_parts = [(b0, first)]
        if own_act:
            act = own_act
            lo_parts = [(b0, own_act["span"][0]), (own_act["span"][1], first)]
        anchors: list = []
        osp: list = []
        own = [p for lo, hi in lo_parts for p in components(m, lo, hi, anchors, osp, src=text)]
        path0 = _join(ctx, own)
        clause = path0[0] if len(path0) == 1 else (path0[0] if path0 else ctx)
        if lvl == 0 and g:
            gi = len(groups)
            groups.append({"group_span": [g.start(), g.end()], "act": act, "path": clause})
        csp = [min(a for a, _ in osp), max(b for _, b in osp)] if osp else (stack[-1][4] if stack else None)
        stack.append((lvl, clause if path0 else ctx, act, gi, csp, scope))
        prev = b0
        for j, v in enumerate(verbs):
            k = next(i for i in range(len(VERBS)) if v.group("v%d" % i))
            action, vk = VERBS[k][1], VERBS[k][2]
            nxt = verbs[j + 1].start() if j + 1 < len(verbs) else s1
            st = AFTER_STOP.search(m, v.end(), nxt)
            a_end = min(nxt, st.start() if st else nxt)
            q_after = _quote_after(quotes, v.end(), nxt if j + 1 < len(verbs) else s1)
            if q_after and vk == "unit" and action in ("substitute", "insert"):
                nc0 = NEW_COLON.match(m, v.end())
                if nc0 and nc0.end() < q_after[0] and not LIST_LEAD.fullmatch(m, nc0.end(), q_after[0]):
                    q_after = None  # "otrzymują brzmienie: 52. AUTOSAN … 53. „BEZETEN” …": wording without quotes
            if q_after and q_after[0] < a_end:
                a_end = q_after[0]
            e = {"action": action, "action_span": [v.start(), v.end()], "acting_span": [s0, s1],
                 "item": label, "level": lvl, "within": gi, "basis": "rule", "grammar": GRAMMAR}
            if j == 0:
                bef_paths, anc, tsp = path0, anchors, list(osp)
            else:
                anc, tsp = [], []
                bp = components(m, prev, v.start(), anc, tsp, src=text)
                bef_paths = _join(clause if path0 else ctx, bp)
            tgt_act = act
            if action == "repeal" and re.match(r"[Tt]rac", m[v.start():v.end()]):
                a2 = find_act(m, v.end(), s1)
                if a2 and a2["span"][0] - v.end() < 4:
                    tgt_act = a2
                    e["whole_act"] = True
                    a_end = a2["span"][1]
            if action == "repeal" and not e.get("whole_act") and re.match(
                    r"\s+(?:obowiązując[aą]\s+)?(?:wszystkie|wszelkie)\s", m[v.end():v.end() + 40]):
                e["general_repeal"] = True  # "tracą moc wszystkie ustawy i przepisy ...": no named target
                a_end = v.end()
            asp: list = []
            aft = components(m, v.end(), a_end, None, asp, src=text) if not e.get("whole_act") else []
            if action != "renumber":
                tsp = tsp + asp
            if e.get("whole_act"):
                e["target_span"] = list(tgt_act["span"])
            elif tsp:
                e["target_span"] = [min(a for a, _ in tsp), max(b for _, b in tsp)]
            else:
                e["target_span"] = csp
                e["target_inherited"] = True
            base = bef_paths[0] if bef_paths else list(ctx)
            if action == "renumber" and aft:
                # subject keeps the old designation; the new one is a separate record
                e["new_designation"] = _join(base, aft)
                ws = v.end() + len(m[v.end():a_end]) - len(m[v.end():a_end].lstrip())
                we = a_end - (len(m[v.end():a_end]) - len(m[v.end():a_end].rstrip()))
                e["new_designation_span"] = [ws, we]
                aft = []
            if aft:
                paths = _join(base, aft)
            else:
                paths = bef_paths or ([list(ctx)] if ctx else [])
            e["act"] = tgt_act
            e["targets"] = paths
            if not paths and scope and vk == "words":
                e["scope"], e["scope_span"] = "act", scope
                e.pop("target_inherited", None)
            ts0 = e.get("target_span")
            if paths and ts0 and (HEAD_BEFORE.search(m, max(0, ts0[0] - 12), ts0[0]) or (
                    j == 0 and re.fullmatch(r"\s+(?:tytuł|nazwa)\s+", m[ts0[1]:v.start()]))) \
                    and paths[0][-1][0] in STRUCT + ("załącznik", "część"):
                e["heading"] = True  # "nazwa tytułu VI otrzymuje brzmienie": the heading of the unit
            rng = [{"component": c, "from": l.split("-")[0], "to": l.split("-")[1], "mode": "inclusive"}
                   for pth in paths for c, l in pth[-1:] for l in l.split(",") if l.count("-") == 1]
            if rng:
                e["ranges"] = rng
            if anc:
                e["anchor"] = _join(base, [[a] for a in anc])[0]
                e["position"] = "after" if re.search(r"\bpo\s", m[prev:v.start()]) else "before"
            if vk == "words" or action == "omit":
                qb = _quote_before(quotes, prev, v.start())
                if action == "substitute":
                    e["old_text_span"] = qb
                    e["new_text_span"] = q_after
                    po = [x for x in PUNCT_OLD.finditer(m, prev, v.start())]
                    po = po[-1] if po and not (qb and qb[0] > po[-1].start()) else None
                    pn = PUNCT_NEW.match(m, v.end()) if po else None
                    if po and pn:  # "kropkę zastępuje się średnikiem": a mark replaced by a mark
                        e["old_text_span"] = [po.start("w"), po.end("w")]
                        e["new_text_span"] = [pn.start("w"), pn.end("w")]
                        e["punctuation"] = {"old": next(v2 for k2, v2 in PUNCT.items() if po.group("w").startswith(k2)),
                                            "new": next(v2 for k2, v2 in PUNCT.items() if pn.group("w").startswith(k2))}
                elif action == "omit":
                    e["old_text_span"] = q_after
            elif action in ("substitute", "insert", "renumber"):
                e["new_text_span"] = q_after
                if action == "insert" and not aft:
                    qb = _quote_before(quotes, prev, v.start())
                    if qb and TITLE_BEFORE.search(m, max(0, qb[0] - 40), qb[0]):
                        qb = None  # "w grupie „Stanowiska …” dodaje się": the quote names the unit
                    if qb:
                        e["anchor_text_span"] = qb
                        e["position"] = "after" if re.search(r"\bpo\s+wyraz", m[prev:v.start()]) else e.get("position", "after")
            nt_end = None
            if action in ("substitute", "insert") and vk == "unit" and not q_after and not e.get("new_text_span"):
                nc = NEW_COLON.match(m, v.end()) or NEW_COLON.match(m, a_end)
                if nc and nc.end() < nxt:
                    cs = CLAUSE_START.search(m, nc.end(), nxt)
                    t1 = cs.start() if cs else nxt
                    t1 = nc.end() + len(m[nc.end():t1].rstrip(" \t\n;"))
                    if t1 > nc.end():
                        # "otrzymuje brzmienie: 114. S.01.02": new wording written without quotes
                        e["new_text_span"] = [nc.end(), t1]
                        e["new_text_unquoted"] = True
                        nt_end = t1
            if action == "insert":
                e.setdefault("position", "at_end")
            if e.get("general_repeal"):
                e["targets"], e["target_unresolved"] = [], True
                e.pop("ranges", None)
            elif (action == "omit" and not tgt_act and gi is None and not paths
                  and (q_after is None or q_after[0] > a_end)):
                prev = a_end  # ordinary wording ("ze spisu skreśla się osoby"): no amended act, unit or words
                continue
            effects.append(e)
            prev = nt_end if nt_end is not None else a_end
    return {"effects": effects, "groups": groups, "quotes": quotes}
