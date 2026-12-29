"""One decision -> table rows for the courts of pilot P6 (fr-cass, nl-hr, pl-nsa, de-bverwg).

Text: the as_received text (NFC, LF) for text copies; for the Hoge Raad decision XML the text of the
<uitspraak> blocks (markup_stripped), paragraph numbers attached to their paragraphs, sections from the publisher's section roles
where present. Sections elsewhere come from rules.segment (character offsets), turned into byte
offsets once on the final text. A unit that straddles a section start is cut there, so the operative
part begins exactly at its mark. Citations come from cites.find; resolve.resolve gives each one its
resolution: an identified act or a cited decision is a coverage gap (not_held, no target, with the act
named and where a tree of it is held, if anywhere); an act that cannot be identified stays ambiguous,
explained. Parties are not extracted."""
import bisect, hashlib, os, re, unicodedata
import xml.etree.ElementTree as ET

from . import cites, common, resolve, rules

PARSER = "glc-p6-courts-0.1"
RECIPE = "glc-p6-courts@0.1"
LABELS = tuple(common.SECTIONS) + ("decision", "header", "facts", "reasoning", "operative_part", "opinion",
                                   "division", "paragraph", "heading", "note", "signature", "party", "furniture", "unparsed")


def _spec():
    from . import idkeys
    d = os.path.dirname(os.path.abspath(__file__))
    f = lambda *n: [os.path.join(d, x) for x in n]
    shared = [os.path.join(os.path.dirname(d), "common", x + ".py")
              for x in ("span_close", "heading_sets", "furniture", "latin_ordinals")]
    own = f("adapter.py", "common.py", "cites.py", "resolve.py", "__init__.py")
    return idkeys.build_spec(own + shared, f("rules.py"), LABELS)


SPEC = _spec()
IMPL = "compiler/frontends/p6courts"
RULES = {"fr-cass": rules.FR, "nl-hr": rules.NL, "pl-nsa": rules.PL, "de-bverwg": rules.DE}
SEG_SECTION = {"header": "header", "header_mark": "header", "headnote": "header", "procedure": "facts",
               "reasoning": "reasoning", "operative": "operative_part", "opinion": "opinion",
               "unparsed": "body"}
LEAF_SEGS = {"signature": "signature", "note": "note"}
NL_ROLES = {"procesverloop": "facts", "overwegingen": "reasoning", "beslissing": "operative_part"}
ECLI_RX = re.compile(r"ECLI:[A-Z]{2}:[A-Za-z][A-Za-z0-9]{0,6}:\d{4}:[A-Za-z0-9.]{1,25}")
# the form the acceptance checks (K05 "ECLI form", K06 "missing ECLI") take as scheme "ecli": upper-case
# court code. A mixed-case court code (BVerwG) is an ECLI under ECLI_RX and is kept as printed under
# scheme "official_id" (cited_as "official_id") until those checks read mixed case (FLAG-30128).
ECLI_SCHEME = re.compile(r"ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{1,25}")
_WS = re.compile(r"[ \t\r\n]+")
_BLOCK = {"para", "title", "parablock", "footnote", "table", "nr", "listitem", "list", "orderedlist",
          "itemizedlist", "informaltable", "mediaobject", "imageobject", "bridgehead", "blockquote"}
_CONTAINER = {"section", "paragroup", "uitspraak.info", "footnotes"}
NOTE = "#note"      # block marker: a publisher footnote, a note leaf in the section where it falls
# a unit that is only a decision identifier (a footnote's citation), never a signature
_LONE_CITE = re.compile(r"[\s\d.)]*(?:ECLI:[A-Z]{2}:[A-Za-z][A-Za-z0-9]{0,6}:\d{4}:[A-Za-z0-9.]{1,25}[\s.;,]*)+")


# a printed page line (page number or "Seite N von M") on a line of its own: furniture, never words of
# a paragraph; a paragraph broken by it continues after it (B1.7, de-bverwg)
PAGE_LINE = re.compile(r"[ \t]*[-\u2013\u2014][ \t]*\d{1,4}[ \t]*[-\u2013\u2014][ \t]*"
                       r"|[ \t]*(?:Seite|Page|Strona|Pagina)[ \t]+\d+(?:[ \t]+(?:von|of|z|van)[ \t]+\d+)?[ \t]*", re.I)
_SENT_END = re.compile(r"[.!?:;][\"'\u201c\u201d\u201e\u2019)\]\u00ab\u00bb]*\s*$")
_NUM_PAR = re.compile(r"\d+(?:[ \t]{2,}|\t|\.[ \t])|<rd nr=")
_COLUMNS = re.compile(r"\S[ \t]{5,}\S")   # a line set in columns (the judges' names)
_ENUM = re.compile(r"(?:([a-z])\1?|[ivx]+)[).][ \t]")


# an abbreviation or a word that cannot end a sentence, at the end of the text before a page line
_ABBR_END = re.compile(r"(?:^|[\s(\[])(?:vgl|v\.\s?H|Nr|S|Abs|i\.\s?V\.\s?m|z\.\s?B|u\.\s?a|Az|Bl|Art|Urt|Beschl"
                       r"|gem)\.\s*$|(?:^|\s)(?:vom|am|und|oder|des|der|die|das|im|in|zu|zur|zum)\s*$")
_DATE_START = re.compile(r"\d{1,2}\.[ \t]+(?:Januar|Februar|M\u00e4rz|April|Mai|Juni|Juli|August|September|Oktober"
                         r"|November|Dezember)\b")


def _open_paren(prev):
    t = prev[-300:]
    return t.count("(") > t.count(")")


def _continues(prev, nxt):
    """After a page line: the next unit continues the paragraph before it when that paragraph stops
    mid-sentence (no sentence end, an abbreviation such as "vgl." or a word such as "vom" at the end,
    or a parenthesis still open) or the next unit starts in lower case, unless the next unit opens a
    numbered paragraph (72   ..., 2. ...) or a lettered item (a) ..., bb) ...). A date ("13. Januar
    1993") after an open parenthesis or an abbreviation is not a paragraph number."""
    if _COLUMNS.search(prev.rsplit("\n", 1)[-1]):
        return False
    mid = _open_paren(prev) or bool(_ABBR_END.search(prev))
    if _ENUM.match(nxt) or (_NUM_PAR.match(nxt) and not (mid and _DATE_START.match(nxt))):
        return False
    return mid or not _SENT_END.search(prev) or nxt[:1].islower()


_RN = re.compile(r"(\d{1,4})(?:[ \t]{2,}|\t)")
_ROMAN = re.compile(r"[IVXL]+\.?|[A-Z]\.?")


# PL (FLAG-20332): a Roman numeral alone on its line (I, II., IV) and a short decimal caption whose next unit
# opens its first sub-point (1. Wyrok Sądu pierwszej instancji, then 1.1. ...) are section rubrics, not list items
_PL_ROMAN = re.compile(r"[IVXL]{1,7}\.?")
_PL_DECIMAL = re.compile(r"(\d{1,2})\.[ \t]+\S")


def _pl_rubric(t, nxt):
    if _PL_ROMAN.fullmatch(t.strip()):
        return True
    m = _PL_DECIMAL.match(t)
    # FX10 (V12 class P6): the caption may end in a full stop or a colon ("4. Skarga kasacyjna.",
    # "5. Naczelny Sąd Administracyjny zważył, co następuje:"): one line up to 120 characters whose next unit opens point N.1
    return bool(m and "\n" not in t and len(t) <= 120 and not t.rstrip().endswith((",", ";"))
                and re.match(re.escape(m[1]) + r"\.1(?:\.\d{1,2})*\.?[ \t]", nxt))


# PL (FX10, V12 classes P1, P4): the decision's own numbered paragraphs (1. Wyrokiem ..., 2. ...) and its
# hierarchical points (1.1., 2.3.) carry their printed numbers as labels; P2: the held text breaks a sentence
# with a blank line before a one-letter word ("... indywidualnie" / "i wykazywał ..."): one paragraph
_PL_POINT = re.compile(r"(\d{1,3})\.[ \t]+[A-ZĄĆĘŁŃÓŚŹŻ„\"(]")
_PL_SUBPOINT = re.compile(r"(\d{1,3}(?:\.\d{1,3}){1,3}\.?)[ \t]+\S")


def _pl_continues(prev, nxt):
    # a list item's own continuation joins it too ("- nie rozważenie ... nadobowiązkowych" / "podczas gdy ...")
    # or opening a parenthesis or quotation in lower case ("(na zasadzie art. 188 p.p.s.a.)", "\"niewłaściwe\" ..."),
    # not an item "(iii)", "(d)", "(2)"
    opens = nxt[:1].islower() or (nxt[:1] in '("\u201e\u201c' and nxt[1:2].islower()
                                  and not re.match(r"\((?:[a-z]|[ivx]{1,4}|\d{1,2})\)", nxt))
    return (bool(prev) and opens and not _SENT_END.search(prev) and not _ENUM.match(nxt)
            and not re.match(r"[a-z]{1,2}\)", nxt))


def _pl_points(units, labels, addresses):
    if addresses is None:
        return
    runs, run, subs = [], [], []
    for i, (sec, kind) in enumerate(labels):
        if sec not in ('facts', 'reasoning') or kind not in ('paragraph', 'heading'):
            continue
        t = units[i][2]
        m = _PL_SUBPOINT.match(t)
        if m and kind == 'paragraph':
            subs.append((i, m[1]))
            continue
        m = _PL_POINT.match(t)
        if not m:
            continue
        n = int(m[1])
        if n == len(run) + 1:
            run.append((i, m[1] + '.'))
        elif n == 1:
            runs.append(run)
            run = [(i, m[1] + '.')]
    runs.append(run)
    given = {i: nr for run in runs if len(run) >= 2 for i, nr in run}
    given.update(subs)
    # a numbered section rubric (typed heading) carries its number even where the series skips one
    for i, (sec, kind) in enumerate(labels):
        if kind == 'heading' and sec in ('facts', 'reasoning') and i not in given and (m := _PL_POINT.match(units[i][2])):
            given[i] = m[1] + '.'

    # a number printed twice in a row (a repeated line of the held text) labels only the first of the two
    # sibling paragraphs (absorb dup_label); a body the source prints twice keeps its labels in both copies
    prev = {}
    for i, (sec, kind) in enumerate(labels):
        if kind in ('note', 'heading', 'furniture'):
            continue
        key = (kind, given[i].rstrip('.') if i in given else '')
        if i in given and prev.get(sec) == key:
            del given[i]
        prev[sec] = key
    for i, nr in given.items():
        addresses[i] = (nr, 'text')


def _next_text(pieces, j):
    """The text of the next unit after pieces[j] that is not a page line, or ""."""
    for _, _, t in pieces[j + 1:]:
        if not PAGE_LINE.fullmatch(t):
            return t
    return ""


def _between_numbers(first, nxt, after):
    """Paragraphs numbered in the margin (Rn. layout): a plain unit after a page line that is followed by
    paragraph N+1 belongs to paragraph N, since a new paragraph would carry its own number. A Roman
    numeral, a single capital or a heading line is a section mark, not a continuation."""
    m, n = _RN.match(first), _RN.match(after)
    if not (m and n) or int(n.group(1)) != int(m.group(1)) + 1:
        return False
    t = nxt.strip()
    return not (_ROMAN.fullmatch(t) or _NUM_PAR.match(t) or _ENUM.match(t) or _is_heading(t) or len(t) < 40)


def _split_pages(data, units):
    """Units of one segment with every page line that sits inside a block made a unit of its own."""
    out = []
    for us, ue, t in units:
        if "\n" not in t or not any(PAGE_LINE.fullmatch(x) for x in t.split("\n")):
            out.append((us, ue, t)); continue
        cur = None
        for ls, le, lt in common.units(data[us:ue], mode="line"):
            if PAGE_LINE.fullmatch(lt):
                if cur:
                    out.append((cur[0], cur[1], data[cur[0]:cur[1]].decode("utf-8"))); cur = None
                out.append((us + ls, us + le, lt))
            else:
                cur = [us + ls, us + le] if cur is None else [cur[0], us + le]
        if cur:
            out.append((cur[0], cur[1], data[cur[0]:cur[1]].decode("utf-8")))
    return out


def sha(b):
    return hashlib.sha256(b).hexdigest()


def byte_offsets(s, chars):
    """Byte offset in s.encode() of each character offset in chars (any order), in one pass."""
    out, pos, prev = {}, 0, 0
    for c in sorted(set(chars)):
        pos += len(s[prev:c].encode("utf-8"))
        prev = c
        out[c] = pos
    return out


def _local(tag):
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""


def _flat(e):
    return _WS.sub(" ", "".join(e.itertext())).strip()


_NL_NR = re.compile(r"[0-9]+(?:\.[0-9]+)*\.?")
# Before the use of <title>, an enumerated caption may occupy one para or
# share it with the first sentence. Restrict the latter to specific openers.
_NL_OLD_TITLE = re.compile(
    r"([1-9][0-9]?\.)\s+(?:"
    r"(?P<facts>(?:Het (?:eerste |tweede )?)?geding (?:in (?:cassatie|feitelijke instanties?)|voor het Hof|na verwijzing)|"
    r"Tot verwijzing leidend geding|Loop van het geding tot dusverre|"
    r"(?:(?:Voorlopige |Naheffings|Navorderings)?aanslag(?:en)?|Beschikking(?:en)?|Inhouding)"
    r"(?:, bezwaar en geding voor het Hof| en (?:bezwaar|geding voor het Hof))?|"
    r"Uitgangspunten in cassatie|De bestreden (?:beschikking|(?:eind)?uitspraak)|"
    r"De uitspraak waarvan herziening is gevraagd|Het arrest in dit geding|Het cassatieberoep|"
    r"Het beroep van belanghebbende|De aanvrage tot herziening|Achtergrond van de aanvrage|"
    r"De conclusie van (?:de Procureur-Generaal|het Openbaar Ministerie))|"
    r"(?P<op>Beslissing)|Proceskosten|Slotsom|Inleidende beschouwingen|Na cassatie|"
    r"Ambtshalve aanwezig bevonden grond voor cassatie|"
    r"Aan de beoordeling van [^.,;:!?]{1,85} voorafgaande beschouwing(?:en)?|"
    r"Bewezenverklaring(?: en (?:bewijsvoering|gevoerd verweer))?|"
    r"Tenlastelegging en motivering van de gegeven (?:\(partiële\) )?vrijspraken|"
    r"(?:Ambtshalve )?Beoordeling van (?:de |het |'s )(?:[^.;:!?]|B\.V\.){1,175}?"
    r")\.?(?=$| (?-i:De Hoge Raad|De Staatssecretaris|Aan |Belanghebbende |Het Gerechtshof|[1-9]\.[1-9]\b))", re.I)
_NL_HEADER_FIELD = re.compile(
    r"(?:pag)?\d{1,2}\.? [a-z]+\.? \d{4}|N[ro]\.?(?: +)?[0-9./-]+", re.I)
_NL_SUB = re.compile(r"([1-9][0-9]?(?:\.[0-9]{1,2})+\.?)(?=\s)")
_NL_FACTS = re.compile(r"(?:Uitgangspunten|(?:Het (?:eerste |tweede )?)?geding|De oordelen|Procedure|"
                       r"De (?:prejudiciële procedure|beschikking|uitspraak)|Nader feitenonderzoek)\b", re.I)


# Some decisions mix section/title with a later numbered caption inside a
# para or parablock, even before the previous section has closed. Require
# an isolated caption, not a numbered sentence or an arbitrary bold run.
_NL_MIXED = re.compile(
    r"([1-9][0-9]?\.?)\s+(?:"
    r"(?P<facts>Procesverloop|Het geding in (?:cassatie|feitelijke instanties?)|"
    r"De bestreden uitspraken?|Het cassatieberoep|De conclusie van het Openbaar Ministerie)|"
    r"(?P<op>Beslissing)|Slotsom|Inleiding|Proceskosten|Vragen van uitleg|"
    r"Verwerping van gevoerde verweren|Bewezenverklaring en (?:bewijsvoering|gebezigd bewijsmiddel)|"
    r"(?:Beoordeling van|De prejudiciële vragen|(?:Nadere b|B)eslissing over de omvang|"
    r"Omschrijving van de (?:feiten|uitgangspunten)|De huidige werkwijze in de|"
    r"Aanleiding voor het stellen van prejudiciële|Verzoek om een prejudiciële beslissing|"
    r"De relevante nationale wettelijke|Toelaatbaarheid van de reactie)(?: [^.;:!?]{1,220})?"
    r")")


def nl_xml_blocks(src, tags=None):
    """[(text, role section or None)] for the blocks inside <uitspraak>, in document order."""
    if tags is None:
        tags = {}
    root = ET.fromstring(src)
    u = next((e for e in root.iter() if _local(e.tag) == "uitspraak"), None)
    if u is None:
        return []
    out = []
    def walk(e, role):
        for c in e:
            t = _local(c.tag)
            if t in _CONTAINER:
                r = role
                if t == "uitspraak.info":
                    r = "header"
                elif t == "section" and NL_ROLES.get((c.get("role") or "").lower()):
                    r = NL_ROLES[c.get("role").lower()]
                elif t == "section" and not r:
                    caption = next((_flat(x) for x in c if _local(x.tag) == "title"), "")
                    if caption:
                        # A numbered section is outside uitspraak.info even if
                        # the flattened title has no space after its <nr>.
                        name = re.sub(r"^[0-9. ]+", "", caption)
                        r = ("facts" if _NL_FACTS.match(name) else
                             "operative_part" if name.lower() == "beslissing" else "reasoning")
                if (c.text or "").strip():
                    out.append((_WS.sub(" ", c.text).strip(), r))
                start = len(out)
                walk(c, r)
                # Retain the publisher's block separators in the projection. Only join
                # within the same group, never to the next section or a footnote.
                if (t == "paragroup" and len(c) >= 2 and _local(c[0].tag) == "nr"
                        and _local(c[1].tag) in {"para", "parablock"} and _flat(c[1])
                        and len(out) > start + 1 and out[start][0] == _flat(c[0])
                        and not (c[0].tail or "").strip()):
                    nr = _NL_NR.match(out[start][0])
                    if nr:
                        tags[start] = ("prefix", nr[0])
            elif t == "parablock":
                lines, pend = [], ""
                for k in c:
                    x = _flat(k)
                    if not x:
                        continue
                    if _local(k.tag) == "nr":
                        pend = (pend + " " + x).strip(); continue
                    if pend and (nr := _NL_NR.fullmatch(pend)):
                        tags[len(out) + len(lines)] = ("numbered", nr[0])
                    lines.append((pend + " " + x).strip() if pend else x); pend = ""
                if pend:
                    lines.append(pend)
                if not lines and _flat(c):
                    lines = [_flat(c)]
                out.extend((x, role) for x in lines)   # one unit per numbered paragraph / para
            else:
                x = _flat(c)
                if x:
                    if t == "title":
                        first = _flat(c[0]) if len(c) and _local(c[0].tag) == "nr" else ""
                        tags[len(out)] = ("heading", first if _NL_NR.fullmatch(first) and x.startswith(first) else None)
                    elif t == "footnote" and not role:
                        tags[len(out)] = ("endnote", None)
                    out.append((x, NOTE if t == "footnote" else role))   # a footnote is a note leaf
            if (c.tail or "").strip():
                out.append((_WS.sub(" ", c.tail).strip(), role))
    if (u.text or "").strip():
        out.append((_WS.sub(" ", u.text).strip(), None))
    walk(u, None)
    return [(unicodedata.normalize("NFC", t), r) for t, r in out]


def _section_of(segs):
    """Per segment: (section, leaf kind or None). Signature and note segments stay in the section
    before them (the header when they come first)."""
    out, prev = [], "header"
    for kind, *_ in segs:
        if kind in LEAF_SEGS:
            out.append((prev, LEAF_SEGS[kind]))
        else:
            sec = SEG_SECTION.get(kind, "body")
            out.append((sec, None)); prev = sec
    return out


# The first ground opens reasoning; subsequent grounds and their paired captions
# are independent units within that same section, not new section boundaries.
_FR_GROUND = re.compile(
    r"(?:[ÉE]noncé (?:du moyen|des moyens)|Réponse de la Cour|"
    r"Portée et conséquences de la cassation|Exposé du grief|"
    r"Sur le (?:(?:premier|second|deuxième|troisième|quatrième|cinquième|sixième|"
    r"septième|huitième|neuvième|dixième) moyen|moyen unique))[ \t\u00a0]*:?", re.I)


def _is_heading(t):
    return "\n" not in t and len(t) < 80 and not t.rstrip().endswith((".", ";", ",")) and any(c.isalpha() for c in t)


# A short order may have neither a number nor terminal punctuation. Only a
# stand-alone formula introduces the disposition; a formula with a run-in
# order still carries the decision and must remain substantive text.
_OP_CAPTION = {
    'pl-nsa': re.compile(r'(?:postanawia|orzeka|postanowił|orzekł|podjąłnastępującąuchwałę):?'),
    'fr-cass': re.compile(
        r"(?:parcesmotifs(?:[,;]?lacour)?|d[ée]cide|ordonne|encons[ée]quence):?|"
        r"parcesmotifs,?(?:et)?sansqu['’]il(?:yaitlieu|soit(?:besoin|nécessaire))[^:;]{1,150}:"),
    'de-bverwg': re.compile(r'(?:tenor|fürrechterkannt|beschlossen|entschieden):?'),
    'nl-hr': re.compile(r'(?:\d+(?:\.\d+)*\.?|\.)?beslissing:?'),
}


def _caption(court, sec, text):
    if court == 'nl-hr' and _NL_HEADER_FIELD.fullmatch(text):
        return False
    if sec != 'operative_part':
        if court == 'fr-cass' and (_FR_RECITAL.match(text) or _FR_ITEM.match(text)):
            return False
        return _is_heading(text)
    if "\n" in text:
        return False
    compact = ''.join(text.casefold().split()).lstrip('#')
    return _OP_CAPTION[court].fullmatch(compact) is not None


# The command-line runner imports this package under its short name.
if __package__ == "p6courts":
    from common.span_close import close_span
    from common.heading_sets import headings_for
    from common.furniture import trailing_for
else:
    from ..common.span_close import close_span
    from ..common.heading_sets import headings_for
    from ..common.furniture import trailing_for


# Some editions use only a single line break between paragraphs, including
# between the order and signature when annexes occupy most of the text.
_FR_SECTION = re.compile(
    r"(?:Faits et procédure|Exposé du litige|Vu la procédure suivante|Examen du grief|"
    r"Examen (?:du moyen|des moyens)|(?:[ÉE]noncé|Examen) (?:de la question prioritaire|"
    r"des questions prioritaires) de constitutionnalité)\s*:?", re.I)
_FR_TOPIC = re.compile(r"(?:Sur|SUR) (?:le |la |les |l['’]|un |une |LE |LA |LES |L['’]|UN |UNE )"
                       r"(?:[^;:]{1,143}[^;:.,!? ]\s*:|[^;:,]{1,143}[^;:.,!? ])")
_FR_CLOSING = re.compile(r"(?:Ainsi (?:fait et jugé|jugé|décidé)|En foi de quoi|Rendu public le)\b"
                         r"|Fait à [A-ZÀ-Ý][\w-]+, le \d|(?:Le|La) (?:greffi[eè]re?|conseill[eè]re? délégu[ée]+|"
                         r"(?:premi[eè]re? )?président(?:e)?)\s*,?\s*(?:\n|$)", re.I)
_FR_ANNEX = re.compile(r"(?:MOYENS? ANNEX[EÉ]S?\b|Moyens? produits? (?:par|au|pour|à)\b)", re.I)
_FR_ITEM = re.compile(r'[«“"]?\s*\d{1,3}(?:\.\s+(?=[A-ZÀ-ÖØ-ÞŒ«“"])|°[)/]?\s+(?=\S))')
# An ordered item printed "1) ..." (numbered pleas in an annex, a list of
# tasks). It opens a unit when it begins with a capital, or after a line that
# ends a sentence; a lower-case "2) du ..." in a wrap stays in its unit.
_FR_PAREN_ITEM = re.compile(r'[«“"]?\s*\d{1,3}\)\s+(?=\S)')
_FR_PAREN_CAP = re.compile(r'[«“"]?\s*\d{1,3}\)\s+[«“"]?[A-ZÀ-ÖØ-ÞŒ]')
# A caption standing alone on its line in an annex: the annex title and the
# captions of the quoted grounds of the judgment under appeal.
_FR_ANNEX_CAPTION = re.compile(
    r"(?:MOYENS? ANNEX[EÉ]S?|Moyens? annex[ée]s?)(?: (?:au|à l['’]) ?présent arrêt)?\s*[.:]?|"
    r"(?:Et |ET )?(?:AUX MOTIFS|Aux motifs)(?: (?:PROPRES|ADOPT[EÉ]S|propres|adoptés)"
    r"(?: (?:ET|et) (?:ADOPT[EÉ]S|adoptés))?)?(?: (?:QUE|que))?\s*:?")
# Ground captions include replies introduced by a conjunction, as well as
# the separate numbered grounds after the signing lines. Do not promote a
# run-in introduction followed by the pleading itself.
_FR_ORD = (r"(?:premier|second|deuxi[èe]me|troisi[èe]me|quatri[èe]me|cinqui[èe]me|"
           r"sixi[èe]me|septi[èe]me|huiti[èe]me|neuvi[èe]me|dixi[èe]me)")
_FR_PLEA_TITLE = re.compile(
    rf"(?:{_FR_ORD} moyen|moyen unique)(?:, (?:plus )?sub[si]{{1,4}}diaire,)? (?:de )?cassation"
    r"(?:(?:,? (?:plus )?sub[si]{1,4}diaire)| \([^()\n]{1,140}\))?\s*[.:]?", re.I)
_FR_RESPONSE = re.compile(
    r"(?:(?:(?:et|mais) sur (?:le |la |les |l['’])|sur (?:ce |sa |ses ))[^;:\n]{1,160}[^;:.,!? ]|"
    r"! - sur le moyen unique|(?:(?:et|mais) )?sur (?:le|les) [^;:\n]{0,75}moyens?[^;:\n]{0,98}(?:\.\.\. *:|branches?|annexés?)|"
    r"(?:bien-fondé|recevabilité) (?:du moyen|des moyens|du pourvoi)(?: examinée? d['’]office| contestée par la défense)?|"
    r"désistement(?: partiel)?|jonction)\s*:?", re.I)
_FR_RECITAL = re.compile(r"(?:Attendu|Consid[ée]rant)\b|Vu\s+(?!la procédure suivante\b)", re.I)
_FR_PLEA = re.compile(
    r"(?:(?:PREMIER|SECOND|DEUXIÈME|TROISIÈME|QUATRIÈME|CINQUIÈME|SIXIÈME|SEPTIÈME|"
    r"HUITIÈME|NEUVIÈME|DIXIÈME) MOYEN\b|Il est (?:fait grief|reproché)\b|"
    r"(?:Et |ET )?(?:Aux motifs|AUX MOTIFS)\b|(?:Alors|ALORS)(?:,| (?:que|QUE)\b))")
_FR_ORDER_LINE = re.compile(
    r"(?:Dit que|DIT (?:que|QUE|n[’']y|N[’']Y)|Condamne|CONDAMNE|REJETTE|CASSE ET ANNULE)\b")


# Ground and order openings printed without a caption form: the older
# criminal-chamber style ("Sur le moyen de cassation pris de ... ;"), a run-in
# topic ("Sur les troubles allégués : En application ..."), a claim opening
# ("Sur la demande de ...,") and the order formula ("Par ces motifs, ... ;").
# They open a new unit only after a line that ends a sentence, never in a wrap.
_FR_REQUEST = re.compile(r"Sur la demande de [^:;,!?\n.]{3,145},")
_FR_OPENING = re.compile(
    r"(?:[-*•] )?(?:Sur (?:le|les) (?:(?:premier|second|deuxième|troisième|quatrième|cinquième|"
    r"sixième|septième|huitième|neuvième|dixième) )?moyens?(?=[ ,;:]|\Z)|"
    r"Sur (?:le |la |les |l['’])[^;:\n]{1,143}[^;:.,!? ] ?: (?=\S)|"
    r"Sur la demande de [^:;,!?\n.]{3,145},\s*\Z|"
    r"(?:Par ces motifs|PAR CES MOTIFS)\b)")
# A ground caption with its scope ("Sur le moyen, pris en sa seconde branche").
_FR_CAPTION_GROUND = re.compile(
    r"Sur (?:le|les) (?:(?:premier|second|deuxième|troisième|quatrième|cinquième|"
    r"sixième|septième|huitième|neuvième|dixième) )?moyens?(?: unique| annexé)?"
    r"(?: (?:du|des) pourvois? [^;:!?,]{1,80})?"
    r"(?:,? (?:pris|ci-après|réunis|en (?:sa|ses) )[^;:!?]{0,150})?[^;:.!?, ]\s*")
_FR_SENTENCE_END = re.compile(r"[.;:!?»”\"')]\s*\Z")
# The same, allowing one stray glyph after the punctuation (an OCR remnant
# such as "ne peut être admis ; d" before an independent ground).
_FR_SENTENCE_END_OCR = re.compile(r"[.;:!?»”\"')]\s*(?:\s[^\W\d_]\s*)?\Z")


_FR_HEADS = tuple(re.compile(p) for p in headings_for("fr", default=False)) + (
    re.compile(_FR_GROUND.pattern + r"\Z", _FR_GROUND.flags),
    re.compile(_FR_SECTION.pattern + r"\Z", _FR_SECTION.flags),
    re.compile(_FR_TOPIC.pattern + r"\Z", _FR_TOPIC.flags))
_FR_TRAILING = trailing_for("fr")


# FX10 (V35 C2): a ground or rubric caption on its own line, older style ("I) Sur le pourvoi formé contre l'arrêt civil ;",
# "1) Sur la recevabilité du pourvoi ... :", "Sur le premier moyen de cassation, pris de la violation des articles ... ;")
_FR_GROUND_LINE = re.compile(r"(?P<enum>(?:[IVX]{1,5}|\d{1,2})[ \t]*(?:\)|-|\u2013|\.)[ \t]*)?"
                             r"(?:Sur|SUR|Et sur|ET SUR|Mais sur|MAIS SUR) [^\n;:]{3,400}[;:]")
_FR_NOT_GROUND = re.compile(r"Sur (?:le rapport|les? pourvois? formés? par|la requête|la demande de)\b", re.I)


def _fr_ground_line(text):
    m = _FR_GROUND_LINE.fullmatch(text.strip())
    # unnumbered, a clause with "que" is a sentence that runs on ("Sur le moyen soulevé par la défense, que celui-ci ...")
    return bool(m and "\n" not in text.strip() and not re.search(r"\b(?:en ce que|alors que|attendu que)\b", text, re.I)
                and (m["enum"] or not (_FR_NOT_GROUND.match(text.strip()) or re.search(r"\bque\b|\bqu['’]", text))))


def _fr_title(sec, text):
    if "\n" not in text and (_FR_PLEA_TITLE.fullmatch(text) or _FR_ANNEX_CAPTION.fullmatch(text)):
        return True
    if sec != 'header' and _fr_ground_line(text):
        return True
    if (sec != 'header' and re.fullmatch(r"(?-i:[A-ZÀ-ÖØ-ÞŒ][A-ZÀ-ÖØ-ÞŒ' ,\-]{3,76}) ?:", text.strip())
            and not _FR_RECITAL.match(text) and not re.search(r"\bQU(?:E|')", text)):
        return True     # a capitals rubric ending in a colon ("EXAMEN DE LA REQUÊTE :")
    if _FR_TOPIC.fullmatch(text) or _FR_SECTION.fullmatch(text) or _FR_RESPONSE.fullmatch(text):
        return True
    if _FR_CAPTION_GROUND.fullmatch(text):
        return True
    if sec == 'reasoning' and _FR_GROUND.fullmatch(text):
        return True
    return sec == 'operative_part' and _caption('fr-cass', sec, text)


def _fr_lines(data, pieces, sec):
    """Isolate full caption lines and start new units at printed list,
    recital, attestation and annex markers. Keep unmarked wraps together.
    Offsets are bytes on the original segment, including internal spacing.
    """
    out = []
    for start, end, text in pieces:
        if '\n' not in text:
            out.append((start, end, text))
            continue
        pos = stop = previous = None
        prior = ''
        lines = list(common.units(data[start:end], mode='line'))
        for j, (a, b, line) in enumerate(lines):
            a, b = start + a, start + b
            # Preserve printed boundaries even when the surrounding section
            # does not establish a heading role (e.g. in a quoted pleading).
            title = _fr_title(sec, line) or _FR_GROUND.fullmatch(line)
            # Quoted findings can end every recital with a comma. Only take a
            # comma-ended request as a caption here after a recital, before another or a block boundary.
            if (prior.endswith(',') and _FR_RECITAL.match(prior) and _FR_REQUEST.fullmatch(line)
                    and (j + 1 == len(lines) or _FR_RECITAL.match(lines[j + 1][2]))):
                title = True
            annex = _FR_ANNEX.match(line)
            # A two-line window keeps the shared running-reference guard and
            # linear work even when one block contains many numbered points.
            reason = None
            if previous is not None:
                _, reason = close_span(data, previous, b, headings=_FR_HEADS, trailing=_FR_TRAILING)
            previous = a
            last, prior = prior, line
            # A lost stop in the middle of a printed series, bounded on
            # both sides by dotted points on the same physical block.
            between = False
            if line[0].isdigit() and j and j + 1 < len(lines):
                prev = _FR_POINT.match(last)
                mid = _FR_POINT.match(line)
                nxt = _FR_POINT.match(lines[j + 1][2])
                if prev and mid and nxt and not mid[1].endswith('.'):
                    between = (prev[1] == f'{int(mid[1]) - 1}.' and nxt[1] == f'{int(mid[1]) + 1}.')
            if pos is not None and (between or reason or title or annex or _FR_CLOSING.match(line)
                                    or _FR_ITEM.match(line) or _FR_RECITAL.match(line)
                                    or _FR_PLEA.match(line) or _FR_PAREN_CAP.match(line)
                                    or (_FR_PAREN_ITEM.match(line) and _FR_SENTENCE_END.search(last))
                                    or (_FR_OPENING.match(line) and _FR_SENTENCE_END_OCR.search(last))
                                    or (sec == 'operative_part' and _FR_ORDER_LINE.match(line))):
                out.append((pos, stop, data[pos:stop].decode()))
                pos = None
            if title or annex or reason or line in _FR_TRAILING:
                out.append((a, b, line))
            else:
                if pos is None:
                    pos = a
                stop = b
        if pos is not None:
            out.append((pos, stop, data[pos:stop].decode()))
    return out


_FR_POINT = re.compile(r'([1-9]\d{0,2}\.?)[ \t\u00a0]+(?!\s|[«“"]?\s*alors(?: que|,))(?=\S)', re.I)
# FX10 (V35 C1): a point printed without a space before its first word ("1.Selon", "9.Selon")
_FR_POINT_TIGHT = re.compile(r'([1-9]\d{0,2}\.)(?=[A-ZÀ-ÖØ-ÞŒ])')
_FR_PREFACE = re.compile(r"(?:Désistement|Recevabilité|Intervention|Jonction|Reprise)\b[^;:\n]{0,175}[^;., ]\s*:?")


def _fr_points(units, labels, addresses):
    """Follow the judgment's dotted paragraphs across section captions.
    A preliminary ruling may precede Faits et procédure. Include a missing
    stop only between two numbered paragraphs, not in a quoted list.
    """
    series = []
    for i, (sec, kind) in enumerate(labels):
        if sec not in ('header', 'facts', 'reasoning') or kind != 'paragraph':
            continue
        match = _FR_POINT.match(units[i][2]) or _FR_POINT_TIGHT.match(units[i][2])
        if not match:
            continue
        n, last = int(match[1].rstrip('.')), int(series[-1][1].rstrip('.')) if series else 0
        # one or two numbers the text does not print at a paragraph start do not end the series (V35 C1)
        if n != last + 1 and not (len(series) >= 2 and last + 1 < n <= last + 3 and match[1].endswith('.')):
            continue
        if not match[1].endswith('.') and (not series or not series[-1][1].endswith('.')):
            continue
        series.append((i, match[1]))
    if series and not series[-1][1].endswith('.'):
        series.pop()
    if len(series) < 2 or labels[series[-1][0]][0] == 'header':
        return
    first = series[0][0]
    if labels[first][0] == 'header':
        if first and _FR_PREFACE.fullmatch(units[first-1][2]):
            first -= 1
        for i in range(first, len(labels)):
            if labels[i][0] != 'header':
                break
            labels[i] = ('facts', 'heading' if _FR_PREFACE.fullmatch(units[i][2]) else labels[i][1])
    if addresses is not None:
        for i, nr in series:
            addresses[i] = nr, 'text'


def layout(court, src, media_type, addresses=None):
    """-> (data bytes, method, basis, units [(s, e, str)], groups [(section, [(unit, leaf kind)])])."""
    xml = court == "nl-hr" and src.lstrip()[:1] == b"<"
    if xml:
        tags = {}
        blocks = nl_xml_blocks(src, tags)
        s = "\n\n".join(t for t, _ in blocks)
        method, basis = "markup_stripped", "publisher_markup"
    else:
        s = common.text_of(src).decode("utf-8")
        method, basis = "as_received", "rule"
    data = s.encode("utf-8")
    segs = rules.segment(s, RULES[court])
    secs = _section_of(segs)
    starts = [g[1] for g in segs]
    units, labels = [], []
    if xml:
        pos, cpos = 0, 0
        legacy = mixed = None
        annex = False
        plain = not any(tag == "heading" for tag, _ in tags.values())
        for index, (t, role) in enumerate(blocks):
            b = t.encode("utf-8")
            i = max(0, bisect.bisect_right(starts, cpos) - 1)
            sec, leaf = secs[i] if segs else ("body", None)
            if role == NOTE:
                leaf = "note"
            elif role:
                # the publisher's role names the section; a signature segment keeps its signature leaf
                # (only on the unit that opens the signature segment: what follows it keeps the publisher's role)
                sec, leaf = role, ("signature" if leaf == "signature" and cpos == segs[i][1] else None)
            if leaf == "signature" and _LONE_CITE.fullmatch(t):
                leaf = "note"
            kind = leaf or ("heading" if cpos == segs[i][1] and _caption(court, sec, t) else "paragraph")
            tag, nr = tags.get(index, (None, None))
            source = "publisher_markup"
            if plain and not role and legacy and sec != "operative_part":
                sec = legacy[0]
            if tag in {"heading", "endnote"}:
                mixed = None
            if mixed and role != NOTE:
                sec = mixed[0]
            if tag == "heading":
                kind = "heading"
                if not nr and (prefix := re.match(r"([1-9][0-9]?\.)(?=\s|[A-Z])", t)):
                    nr, source = prefix[1], "text"
            elif tag == "endnote":
                sec, kind = "body", "note"
            elif (not plain and not tag and role != NOTE
                  and tags.get(index - 1, (None,))[0] != "prefix"):
                if title := _NL_MIXED.fullmatch(t):
                    sec = "operative_part" if title["op"] else "facts" if title["facts"] else "reasoning"
                    kind, nr, source = "heading", title[1], "text"
                    mixed = (sec, nr.rstrip(".") + ".")
                elif mixed and t.startswith(mixed[1]) and (sub := _NL_SUB.match(t)):
                    kind, nr, source = "paragraph", sub[1], "text"
            elif plain and not role and not tag and tags.get(index - 1, (None,))[0] != "prefix":
                title = _NL_OLD_TITLE.match(t)
                if title:
                    sec = "operative_part" if title["op"] else "facts" if title["facts"] else "reasoning"
                    legacy = (sec, title[1])
                    kind, nr, source = "heading", title[1], "text"
                    if title.end() < len(t):
                        end = pos + len(title[0].encode())
                        if addresses is not None:
                            addresses[len(units)] = (nr, source)
                        units.append((pos, end, title[0])); labels.append((sec, kind))
                        t = t[title.end() + 1:]
                        b = t.encode()
                        pos, cpos = end + 1, cpos + title.end() + 1
                        kind, nr = "paragraph", None
                # Require the active caption's prefix, not an arbitrary decimal.
                if legacy and not nr and t.startswith(legacy[1]) and (sub := _NL_SUB.match(t)):
                    kind, nr, source = "paragraph", sub[1], "text"
            # A final appendix may be inside the decision section or in a
            # sibling paragraph block. Neither it nor the associated notice
            # continues the order. Keep numbered quotations in the reasons.
            if (role != NOTE and tag not in {"endnote", "prefix"} and labels
                    and labels[-1][0] == "operative_part"
                    and tags.get(index - 1, (None,))[0] != "prefix"
                    and re.fullmatch(r"Bijlage(?: [IVX]+)?", t)):
                if units[-1][2].startswith("Bijlage:") and labels[-1][1] != "heading":
                    labels[-1] = ("body", "note")
                annex = True
                kind = "heading"
            if annex:
                sec = "body"
                if kind not in {"note", "heading"}:
                    kind = "paragraph"
            if tags.get(index - 1, (None,))[0] == "prefix":
                # Both original blocks constitute one numbered paragraph.
                start = units[-1][0]
                units[-1] = (start, pos + len(b), data[start:pos + len(b)].decode("utf-8"))
                labels[-1] = (sec, "paragraph")
            else:
                if addresses is not None and nr:
                    addresses[len(units)] = (nr, source)
                units.append((pos, pos + len(b), t)); labels.append((sec, kind))
            pos += len(b) + 2; cpos += len(t) + 2
    else:
        bo = byte_offsets(s, [x for g in segs for x in (g[1], g[2])])
        margins = _de_margins(data, bo, segs, secs) if court == 'de-bverwg' else {}
        de_tail, de_par = False, set()
        for (kind, cs, ce, _), (sec, leaf) in zip(segs, secs):
            bs, be = bo[cs], bo[ce]
            last, tail, pend = None, "", False
            pieces = _split_pages(data[bs:be], common.units(data[bs:be]))
            if court == 'fr-cass':
                pieces = _fr_lines(data[bs:be], pieces, sec)
            if margins:
                pieces = list(_de_lines(data, bs, pieces, margins))
            if court == 'de-bverwg':
                pieces = list(_de_rubrics(data, bs, pieces))
            if de_tail and leaf is None:
                de_tail = False   # a new section of the decision (an opinion) after the signed reasons
            annexed = False
            for j, (us, ue, t) in enumerate(pieces):
                usec = "body" if de_tail else sec
                if PAGE_LINE.fullmatch(t):
                    units.append((bs + us, bs + ue, t)); labels.append((usec, "furniture"))
                    pend = True
                    continue
                k = leaf or ("heading" if j == 0 and _caption(court, sec, t) else "paragraph")
                if court == "fr-cass":
                    if _FR_CLOSING.match(t):
                        k = "signature"
                    elif "\n" not in t and (_FR_PLEA_TITLE.fullmatch(t) or _FR_ANNEX_CAPTION.fullmatch(t)):
                        k = "heading"
                        annexed = annexed or _FR_ANNEX.match(t) is not None
                    elif _FR_ANNEX.match(t):
                        k = "note"
                        annexed = True
                    elif annexed and k == "signature":
                        # the annexed grounds printed after the signing lines are notes
                        k = "note"
                    elif _fr_title(sec, t) or _FR_REQUEST.fullmatch(t):
                        k = "heading"
                if k == "signature" and _LONE_CITE.fullmatch(t):
                    k = "note"
                if court == 'de-bverwg' and (_DE_CAPTION.fullmatch(t) or k == 'paragraph' and _DE_ROMAN.fullmatch(t)):
                    k = 'heading'
                if court == 'pl-nsa' and k == 'paragraph' and _pl_rubric(t, _next_text(pieces, j)):
                    k = 'heading'
                if (court == 'de-bverwg' and k in ('paragraph', 'note') and not margins.get(bs + us)
                        and (_de_signers(t) or labels and labels[-1][1] == 'signature' and _DE_HINDERED.match(t))):
                    # the judges' names under the reasons (FX10): a signature, and what the publisher prints
                    # after the signed decision (the order on the value in dispute, the documentation sheet)
                    # stands beside the reasons, not inside them or their last division
                    k = 'signature'
                    if sec in ('reasoning', 'operative_part') and sec in de_par:
                        de_tail = True
                if court == 'de-bverwg' and k == 'paragraph':
                    de_par.add(sec)
                margin = margins.get(bs + us)
                if margin and k == 'paragraph' and addresses is not None:
                    addresses[len(units)] = margin, 'text'
                if (court == 'pl-nsa' and not margin and last is not None and k == 'paragraph' and not pend
                        and _pl_continues(units[last][2].rsplit("\n", 1)[-1], t)):
                    # FX10 (V12 class P2): a sentence the held text broke with a blank line stays one paragraph
                    u = units[last]
                    if len(u) > 3:
                        units[last] = (u[0], bs + ue, u[2] + "\n" + t, u[3][:-1] + [(u[3][-1][0], bs + ue)])
                    else:
                        units[last] = (u[0], bs + ue, data[u[0]:bs + ue].decode("utf-8"))
                    tail = t
                    continue
                orphan = last is not None and units[last][2] == margins.get(units[last][0])
                if not margin and last is not None and k == "paragraph" and (orphan or pend and (
                        _continues(tail, t) or _between_numbers(units[last][2], t, _next_text(pieces, j)))):
                    # the paragraph broken by the page line: one more piece of the same unit
                    u = units[last]
                    units[last] = (u[0], bs + ue, u[2] + "\n" + t, (u[3] if len(u) > 3 else [(u[0], u[1])]) + [(bs + us, bs + ue)])
                    tail, pend = t, False
                    continue
                pend = False
                units.append((bs + us, bs + ue, t)); labels.append((usec, k))
                last, tail = (len(units) - 1, t) if k == "paragraph" else (None, "")
    if court == 'fr-cass':
        _fr_points(units, labels, addresses)
    if court == 'pl-nsa':
        _pl_points(units, labels, addresses)
    groups = []
    for i, (sec, k) in enumerate(labels):
        if groups and groups[-1][0] == sec:
            groups[-1][1].append((i, k))
        else:
            groups.append((sec, [(i, k)]))
    ops = [g for g in range(len(groups)) if groups[g][0] == "operative_part"]
    for g in ops[:-1]:                  # one operative part: the last run keeps it
        groups[g] = ("reasoning", groups[g][1])
    return data, method, basis, units, groups, s


_DE_CAPTION = re.compile(
    r"(?:Rechts(?:mittel|behelfs)belehrung|Stichworte|G *r *ü *n *d *e) *:?|## Sonstiger Langtext"
    r"|Beschluss|B e s c h l u s s *:?|(?:Rechtsquelle(?:n|/n)?|Leits(?:atz(?:/-sätze)?|ätze)|Titelzeile|Sachgebietsergänzung):"
    r"|Berichtigungsbeschluss vom \d+\. \w+ \d{4}"
)
# one judge's name in the signing columns: titles, a particle, one to three capitalised words (FX10)
_DE_SIGNER = re.compile(r"(?:(?:Prof\.|Dr\.|PD|habil\.|h\.[ \t]?c\.|Dr\.-Ing\.)[ \t]*)*"
                        r"(?:(?:von|van|de|zu|vom)(?:[ \t]der|[ \t]dem)?[ \t])?"
                        r"[A-ZÄÖÜ][\w'´`’.\-]*(?:[ \-](?:von[ \t]|van[ \t]|de[ \t])?[A-ZÄÖÜ][\w'´`’\-]*){0,2}")
_DE_HINDERED = re.compile(r"(?:Richter(?:in)?|Vorsitzende[r]?|Ri)\b[^\n]{0,160}\b(?:verhindert|gehindert)\b")


def _de_signers(t):
    """The judges' names set in columns: at most three lines, two to ten names apart by runs of three or
    more spaces, at least one such run, no digit, no colon, no field of law of the documentation sheet."""
    lines = [x.strip() for x in t.split("\n") if x.strip()]
    if not lines or len(lines) > 3 or re.search(r"[\d:]", t) or not any(re.search(r"\S[ \t]{3,}\S", x) for x in lines):
        return False
    cells = [c for x in lines for c in re.split(r"[ \t]{3,}", x)]
    return (2 <= len(cells) <= 10 and all(_DE_SIGNER.fullmatch(c) for c in cells)
            and not any(re.search(r"(?<![bp])recht$|Fachpresse|BVerwGE|Sachgebiet", c) for c in cells))


_DE_LINE = re.compile(rb"(?m)^([1-9][0-9]{0,2})(?:([ \t]+)(?=\S)|[ \t]*\r?$)")
_DE_RESTART = re.compile(r"(?m)^ *(?:G *r *ü *n *d *e *:|Beschluss) *$")


def _de_margins(data, bo, segs, secs):
    """The left column continues across facts and reasons. Look before
    joining across page lines: a marginal number can stand above the folio.
    A short run needs a printed gutter or the publisher's markdown layout.
    Only a separate order or reasons caption permits a new series starting at one.
    """
    marks, run = {}, []
    markdown = False
    blocks = []

    def accept():
        # In plain text also allow the two paragraphs to be the *entire*
        # reasons block. A third, non-sequential dated item defeats this cue.
        pair = (len(run) == 2 and len(blocks) == 1 and re.fullmatch(
            rb"\s*Gr\xc3\xbcnde:?\s*\n+1 [^\n]+\n+2 [^\n]+\s*", blocks[0]))
        if len(run) >= 3 or pair or run and (markdown or all(w >= 2 for _, _, w in run)):
            marks.update((pos, n) for pos, n, _ in run)

    for (_, cs, ce, _), (sec, _) in zip(segs, secs):
        if sec not in ('facts', 'reasoning'):
            continue
        a, b = bo[cs], bo[ce]
        blocks.append(data[a:b])
        markdown |= data.startswith(b'## ', a)
        for m in _DE_LINE.finditer(data, a, b):
            nr = m[1].decode()
            if nr == '1' and run and _DE_RESTART.search(data[run[-1][0]:m.start()].decode()):
                accept()
                run.clear()
            last = int(run[-1][1]) if run else 0
            if int(nr) == last + 1:
                run.append((m.start(), nr, len(m[2] or b'')))
            elif len(run) >= 3 and last < int(nr) <= last + 30 and len(m[2] or b'') >= 2:
                # FX10: a series of three continues past numbers the text does not print at a line start,
                # when the next number stands in the gutter (two or more spaces after it)
                run.append((m.start(), nr, len(m[2] or b'')))
    accept()
    return marks


def _de_lines(data, base, pieces, margins):
    """Some margin lines follow a single newline, without a paragraph gap."""
    for a, b, t in pieces:
        if '\n' in t:
            for m in _DE_LINE.finditer(data, base + a + 1, base + b):
                if m.start() in margins:
                    left = data[base + a:m.start()].rstrip()
                    yield a, a + len(left), left.decode()
                    a = m.start() - base
                    t = data[m.start():base + b].decode()
        yield a, b, t


# FX10: a Roman division mark or a section caption alone on a line inside a block (one newline before or after it)
_DE_ROMAN = re.compile(r"(?:I{1,3}|IV|VI{0,3}|IX|X)\.?|[A-H]\.")
_DE_RUBRIC = re.compile(rb"[ \t]*(?:(?:I{1,3}|IV|VI{0,3}|IX|X)\.?|[A-H]\.|G *r *\xc3\xbc *n *d *e *:?|B *e *s *c *h *l *u *s *s *:?"
                        rb"|Tatbestand *:?|Entscheidungsgr\xc3\xbcnde *:?|Rechtsmittelbelehrung *:?|Tenor *:?|Leits\xc3\xa4tze? *:?"
                        rb"|f\xc3\xbcr Recht erkannt *:|beschlossen *:|Im Namen des Volkes|IM NAMEN DES VOLKES)[ \t]*\r?")


def _de_rubrics(data, base, pieces):
    """The mark or caption becomes a unit of its own; the lines around it stay units."""
    for a, b, t in pieces:
        if "\n" not in t:
            yield a, b, t
            continue
        blob = data[base + a:base + b]
        lines, pos = [], 0
        for ln in blob.split(b"\n"):
            lines.append((pos, pos + len(ln), ln))
            pos += len(ln) + 1
        if not any(_DE_RUBRIC.fullmatch(ln) for _, _, ln in lines):
            yield a, b, t
            continue
        run = []

        def flush():
            s = min(x for x, _, ln in run if ln.strip())
            e = max(y for _, y, ln in run if ln.strip())
            seg = blob[s:e]
            lead = len(seg) - len(seg.lstrip())
            seg = seg.strip()
            return a + s + lead, a + s + lead + len(seg), seg.decode("utf-8")
        for x, y, ln in lines:
            if _DE_RUBRIC.fullmatch(ln) and ln.strip():
                if any(l2.strip() for _, _, l2 in run):
                    yield flush()
                run = []
                lead = len(ln) - len(ln.lstrip())
                mark = ln.strip()
                yield a + x + lead, a + x + lead + len(mark), mark.decode("utf-8")
            else:
                run.append((x, y, ln))
        if any(l2.strip() for _, _, l2 in run):
            yield flush()


def _de_divisions(members, units):
    if len(members) < 4 or members[0][1] != "heading":
        return {}
    texts = [units[i][2].strip() for i, _ in members]
    # FX10: the first mark may follow an opening paragraph of the reasons (Gründe: / 1 ... / I / 2 ...)
    first = next((j for j in range(1, min(len(texts), 4)) if texts[j] in {"I", "I."}), None)
    if first is None:
        return {}
    divisions = {first: texts[first]}
    suffix = texts[first][1:]
    start = first + 2
    for roman in ("II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"):
        try:
            j = texts.index(roman + suffix, start)
        except ValueError:
            break
        divisions[j] = texts[j]
        start = j + 2
    return divisions if len(divisions) >= 2 else {}


def build(keys, tid, th, data, units, groups, basis, court=None, addresses=None):
    addresses = dict(addresses or {})
    nodes, leaf_of = [], {}
    root = keys.node_key(tid, [])
    mk = lambda key, parent, o, kind, s, e: dict(tree_id=tid, node_key=key, parent_key=parent, ord=o,
                                                 ord_source="file_order", kind=kind, segments=[[th, s, e, None]],
                                                 basis=basis, state_printed="text", quality="ok")
    nodes.append(mk(root, None, 1, "decision", 0, len(data)))
    def piece(n, i):
        # a paragraph broken by a page line: one segment per piece, the page line a sibling between them
        if i in addresses:
            n["label_raw"], n["label_source"] = addresses[i]
        if len(units[i]) > 3:
            n["segments"] = [[th, a, b, None] for a, b in units[i][3]]
        return n
    top = 0
    for sec, members in groups:
        if sec == "body":
            for i, k in members:
                top += 1
                n = piece(mk(keys.node_key(tid, [top]), root, top, k if k != "party" else "paragraph", *units[i][:2]), i)
                nodes.append(n); leaf_of[i] = n
            continue
        top += 1
        ck = keys.node_key(tid, [top])
        nodes.append(mk(ck, root, top, sec, units[members[0][0]][0], max(units[i][1] for i, _ in members)))
        divisions = _de_divisions(members, units) if court == "de-bverwg" and sec == "reasoning" else {}
        parent, path, o = ck, [top], 0
        stops = iter([*list(divisions)[1:], len(members)])
        div_ord = min(divisions) if divisions else 1  # the caption (and an opening paragraph) precede the first division
        for j, (i, k) in enumerate(members):
            if j in divisions:
                div_ord += 1
                path, o = [top, div_ord], 0
                parent = keys.node_key(tid, path)
                end = max(units[m][1] for m, _ in members[j:next(stops)])
                div = mk(parent, ck, div_ord, "division", units[i][0], end)
                div.update(label_raw=divisions[j], label_source="text")
                nodes.append(div)
                k = "heading"
            o += 1
            if sec == "header" and k not in common.LEAVES_IN_HEADER and k != "furniture":
                k = "note"
            n = piece(mk(keys.node_key(tid, path + [o]), parent, o, k, *units[i][:2]), i)
            nodes.append(n); leaf_of[i] = n
    return nodes, root, leaf_of


def _identity_regions(data, nodes):
    """The header nodes, else the bytes before the first facts/reasoning/operative/opinion node, else
    none: undivided prose (no header and no body node) has no identity region, as in the K05 check, so
    nothing is stated from it (FLAG-20232: 13 fr-cass trees held on K05 in gen4)."""
    hdr = [n for n in nodes if n["kind"] == "header"]
    if hdr:
        return [data[g[1]:g[2]] for n in hdr for g in n["segments"]]
    body = [n["segments"][0][1] for n in nodes if n["kind"] in ("facts", "reasoning", "operative_part", "opinion")]
    return [data[:min(body)]] if body else []


def _dockets(rec):
    """The catalogue case numbers, split at ";" or ", " (several numbers of one decision), as listed."""
    out = []
    for v in re.split(r"\s*;\s*|,\s+", (rec.get("case_number") or "").strip()):
        if v and v not in out and re.search(r"\d", v):
            out.append(v)
    return out


_NL_ZAAKNR = re.compile(rb"<psi:zaaknummer\b[^>]*>([^<]*)<")


def _nl_markup_dockets(src):
    """The case numbers in the publisher's zaaknummer element of a Dutch decision XML, split at "," and
    ";" (several numbers of one decision), as printed there."""
    out = []
    for m in _NL_ZAAKNR.finditer(src[:20000]):
        for v in re.split(r"\s*[,;]\s*", m.group(1).decode("utf-8", "replace").strip()):
            if v and v not in out:
                out.append(v)
    return out


def _printed(v, regions, court="", data=None):
    """The printed form of catalogue number v when a region states it as a whole token: the same
    characters, where only the spaces (none, one or several, no-break) around "/" and between parts
    may differ. Only the identity regions are searched: a number printed in the body (as the Polish
    reasons open with "II OSK 1465/12") is not a statement of the copy's identity. Returns the printed
    text or None."""
    parts = re.split(r"\s+", v)
    pat = r"[ \u00a0]+".join(re.escape(p).replace("/", r"[ \u00a0]?/[ \u00a0]?") for p in parts)
    if court == "fr-cass" and re.fullmatch(r"\d\d-\d{5}", v):
        # the Court prints its pourvoi numbers with a thousands dot: 66-13816 as "66-13.816"
        pat = re.escape(v[:5]) + r"\.?" + re.escape(v[5:])
    rx = re.compile(r"(?<![\w/.\-])" + pat + r"(?![\w]|[./\-]\w)")
    for r in regions:
        m = rx.search(r.decode("utf-8", "replace"))
        if m:
            return m.group(0)
    return None


def _official_ids(rec, data, nodes, xml, src=b"", court=""):
    """Identifiers the held copy states itself (FLAG-60127), each with its scheme.
    ["ecli", v]: the record's identifier is an ECLI (court code 1 to 7 letters or digits, mixed case as printed, FLAG-30128) given in the publisher's identifier
    markup (decision XML) or as a whole token in the identity region.
    ["docket", printed]: a catalogue case number printed whole in the identity region (header nodes,
    else the bytes before the first facts/reasoning/operative/opinion node), kept as printed.
    A number found only in the body or only in the catalogue is not stated by the copy and is left
    out. Other numbers in the header (the decision under appeal, cited cases) are never taken: only
    the catalogue's own numbers are sought."""
    ids, regions = [], None
    v = (rec.get("official_identifier") or "").strip()
    if ECLI_RX.fullmatch(v):
        if xml:
            ids.append(["ecli" if ECLI_SCHEME.fullmatch(v) else "official_id", v])
        else:
            regions = _identity_regions(data, nodes)
            tok = re.compile(rb"(?<![A-Za-z0-9.:])" + re.escape(v.encode()) + rb"(?![A-Za-z0-9:]|\.[A-Za-z0-9])")
            if any(tok.search(r) for r in regions):
                ids.append(["ecli" if ECLI_SCHEME.fullmatch(v) else "official_id", v])
    # The zaaknummer element is not one of the identifier fields K05 accepts (ecli, identifier, docket,
    # case number, official id), so a number printed only there is not stated as an official id: 135 NL
    # trees were held on K05 in the cc98dc5 full pass. Numbers are sought in the identity region only.
    for d in _dockets(rec):
        if regions is None:
            regions = _identity_regions(data, nodes)
        got = _printed(d, regions, court, data)
        if got and ["docket", got] not in ids:
            ids.append(["docket", got])
    return ids


def catalogue_ids(rec):
    """FLAG-60127: the identifiers the held catalogue (the holding's decisions.csv) lists for the
    decision, kept as listed, with their scheme, apart from official_ids. official_ids holds only what
    the copy itself prints (K05); these are publisher metadata and are not checked against the text.
    {"source": "decisions.csv", "basis": "publisher_metadata", "ids": [[scheme, value], ...],
     "row": {column: value as listed}}. Schemes: "ecli" (ECLI form, court code in mixed case as
    listed), "docket" (each case number of case_number, split as _dockets does), "official_id" (any
    other official_identifier, e.g. the Polish publisher path /doc/B4984CED3A or a JURITEXT id)."""
    ids, row = [], {}
    for col in ("case_number", "official_identifier"):
        v = (rec.get(col) or "").strip()
        if v:
            row[col] = v
    v = row.get("official_identifier", "")
    if v:
        ids.append(["ecli" if ECLI_RX.fullmatch(v) else "official_id", v])
    for d in _dockets(rec):
        if ["docket", d] not in ids:
            ids.append(["docket", d])
    if not ids:
        return None
    return {"source": "decisions.csv", "basis": "publisher_metadata", "ids": ids, "row": row}


def emit(out, keys, run, rec, src):
    """Add the rows of one decision to out (table -> rows; out['_blobs']). rec: court_id, key, path,
    holding, licence, authority, media_type, decision_type, date, official_identifier, and
    retrieved_from / commit / release / retrieved_at / robots_state where recorded. Returns (tree_id, stats)."""
    court = rec["court_id"]
    blobs = out.setdefault("_blobs", {})
    add = lambda t, r: out.setdefault(t, []).append(r)
    addresses = {}
    data, method, basis, units, groups, s = layout(court, src, rec.get("media_type"), addresses)
    xml = method == "markup_stripped"
    sh, th = sha(src), sha(data)
    blobs[sh] = src; blobs[th] = data
    add("source", dict(source_sha256=sh, bytes=len(src)))
    # one acquisition per held file: identical bytes held under two paths stay two acquisitions
    aid = "acq:" + sha((sh + "|" + rec["holding"] + "|" + rec["path"]).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=sh, media_type=rec.get("media_type") or ("application/xml" if xml else "text/plain"),
               holding=rec["holding"], path=rec["path"], robots_state=rec.get("robots_state", "not_recorded"),
               licence=rec["licence"], authority=rec["authority"])
    for f in ("retrieved_from", "commit", "release", "retrieved_at", "retrieved_at_basis"):
        if rec.get(f):
            acq[f] = rec[f]
    # how the retrieval is evidenced (never an invented fetch time); rights are the licence as the holding records it
    acq["retrieval_basis"] = ("commit" if rec.get("commit") else "release" if rec.get("release")
                              else "retrieved_at" if rec.get("retrieved_at") else "none recorded")
    acq["rights_basis"] = "licence as recorded by the holding; terms not separately held"
    add("acquisition", acq)
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=sh, extractor=PARSER,
                     offset_unit="utf8-bytes", method=method))
    did = court + "/" + rec["key"]
    # the expression is scoped to its work: one decision's version of a date, never a bare shared date
    work = "w:" + did
    expr = "e:" + did + "@" + (rec.get("date") or "undated")
    fmt = "marked_text" if xml else "plain_text"
    rend = keys.rendition_id(expr, fmt, th, RECIPE)
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th, format=fmt,
                          components=[[th, RECIPE]], recipe=RECIPE, acquisition=aid))
    digests = dict(SPEC)
    tid = keys.tree_id(work, expr, rend, digests)
    nodes, root, leaf_of = build(keys, tid, th, data, units, groups, basis, court, addresses)
    # the origin acquisition is carried explicitly: never re-derived from a text hash shared by other copies
    add("tree", dict(tree_id=tid, rendition=rend, root_key=root, origin="built", first_run=run, acquisition=aid,
                     build_spec={"expression": expr, "digests": digests}))
    out.setdefault("node", []).extend(nodes)
    dtype = rec["decision_type"]
    if court == "nl-hr" and dtype == "judgment" and re.search(r"^\s*BESCHIKKING\s*$", s[:3000], re.M | re.I):
        dtype = "order"
    drow = dict(decision_id=did, court_id=court, decision_type=dtype, held_form="full_text", tree_id=tid,
                official_ids=_official_ids(rec, data, nodes, xml, src, court))
    if rec.get("date"):
        drow["decision_date"] = rec["date"]
    cat = catalogue_ids(rec)
    if cat:
        drow["ext"] = {"catalogue": cat}
    add("decision", drow)
    for n in nodes:
        if n["kind"] == "opinion":
            add("opinion", dict(node=n["node_key"], opinion_type="unspecified"))
    # references
    found = cites.find(court, s)
    bo = byte_offsets(s, [x for f in found for x in f[:2]])
    leaves = sorted(((g[1], g[2], n) for n in nodes if n["parent_key"] is not None for g in n["segments"]),
                    key=lambda x: (x[0], -x[1]))
    lstarts = [x[0] for x in leaves]
    nref, kinds_ref = 0, {"legislation": 0, "decision": 0}
    for cs, ce, role, kind, cas in found:
        bs, be = bo[cs], bo[ce]
        j = bisect.bisect_right(lstarts, bs) - 1
        best = root
        for a, b, n in leaves[max(0, j - 3): j + 1][::-1]:
            if a <= bs and be <= b and (best == root or b - a < best_len):
                best, best_len = n["node_key"], b - a
        if best == root:
            for n in nodes:
                if n["parent_key"] and any(g[1] <= bs and be <= g[2] for g in n["segments"]):
                    best = n["node_key"]; break
        nref += 1; kinds_ref[kind] += 1
        res, why, work = resolve.resolve3(court, kind, s[cs:ce])
        row = dict(ref_id=f"{tid}:r{nref}", from_key=best, span=[th, bs, be], role="citation",
                   temporal_mode="unstated", resolution=res, explanation=why, basis="rule",
                   grammar="p6-%s-cite/1" % court)
        if work:
            row["target_instrument"] = work
        if kind == "decision":
            if cas == "ecli" and not ECLI_SCHEME.fullmatch(s[cs:ce]):
                cas = "official_id"
            row["cited_as"] = cas
        add("reference", row)
    kinds = {}
    for n in nodes:
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    op = next((n for n in nodes if n["kind"] == "operative_part"), None)
    # a decision has no provisions; its counted units are judgment paragraphs, reported apart with all node kinds
    st = dict(nodes=len(nodes), provisions=0, judgment_units=kinds.get("paragraph", 0),
              unit_kinds=dict(sorted(kinds.items())), stated=0,
              sha_ok=(None if not rec.get("sha256") else rec["sha256"] == sh),
              unparsed=kinds.get("unparsed", 0), references=nref, refs_legislation=kinds_ref["legislation"],
              refs_decision=kinds_ref["decision"], tree_id=tid, method=method,
              operative=kinds.get("operative_part", 0), operative_start=(op["segments"][0][1] if op else None),
              reasoning=kinds.get("reasoning", 0), facts=kinds.get("facts", 0), opinions=kinds.get("opinion", 0),
              official_ids=len(drow["official_ids"]),
              body_only=not any(kinds.get(k) for k in ("facts", "reasoning", "operative_part")))
    return tid, st
