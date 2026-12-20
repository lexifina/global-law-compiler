"""Belgian and Swiss adapter: one tree per provision file of the held repositories at the pins.

Each file is one source (bytes by sha256) with one acquisition per repository path; the text
is the NFC form of the bytes (method as_received). Tree shapes:
  BE text.md / texte.md (whole act in one file):
    instrument (root, whole text)
      heading      lines before the first article and division lines between articles
      provision    one per article row of labels.segment (label from the text)
  BE article file (code/, constitution/, grondwet/, verfassung/, loi/, wetboek/):
    instrument > provision (whole body; the file has no heading line; label from the
    act README row, publisher_markup)
  CH article file:
    instrument > provision (between and closing) > heading (line 1 and explicit subsections)
    instrument > signature (optional treaty closing)
Language (Rule 4): the expression carries the language (root ext.lang, BCP 47, "und" when
not known); node.lang is written only where a provision's own text is confidently another
language. Authentic status only from twins.AUTHENTIC, else "unknown".
"""
from __future__ import annotations

import re
import bisect
import hashlib
import os
import unicodedata

from compiler.frontends.common.furniture import trailing_for
from compiler.frontends.common.heading_sets import headings_for
from compiler.frontends.common.span_close import close_span
from compiler.frontends.common import page_furniture

from . import corpus as C
from . import labels as L
from . import ch_labels as CL

PARSER = "multilang-1"
MEDIA = "text/markdown"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for f in ("adapter.py", "corpus.py", "labels.py", "ch_labels.py", "lang.py", "twins.py",
              "be_art.py", "run_bundle.py", "ids_bind.py", "idkeys.py"):
        with open(os.path.join(here, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read())
    for f in ("page_furniture.py", "furniture.py"):      # the shared page-line detector (BE)
        with open(os.path.join(here, "..", "common", f), "rb") as fh:
            h.update(b"common/" + f.encode() + b"\0" + fh.read())
    return h.hexdigest()


IMPL = _impl()
STATE = {"repealed": "repealed_marker", "empty": "reserved", "text": "text"}


def as_text(data: bytes) -> bytes:
    s = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode("utf-8")


_LINK_DIV = re.compile(r'<a name="LNK(\d+)" href="#LNKR\1">(?P<label>[^<>]{2,64})\.</a>(?:\s+[-–—]\s*\S|\s*$)')


def _linked_div(s):
    if s.startswith('<a ') and (tag := _LINK_DIV.match(s)):
        label = tag['label']
        return L.DIV.fullmatch(label) or L.SECT.fullmatch(label)


def _section_title(s):
    m = L.SECT.match(s)
    return bool(m and len(s) < 300 and not L.TOC.search(s) and
                not _AMEND.search(s) and
                re.match(r"^\s*(?:\.?\s*$|\.?\s*[-–—:]|\.?\s+[A-ZÀ-Ý])", s[m.end():]))


def _is_head_line(line: str) -> bool:
    s = line.strip()
    # A list may wrap before a chapter reference. Require the reference
    # immediately after the label: a later list can follow a genuine title.
    division = L.DIV.match(s)
    if division and re.match(r' +(?:du présent|de la présente|de ce|de cette|van dit|van deze)\b'
                             r'[^;\n]{0,110}; *\d+° ', s[division.end():]):
        return False
    if division and len(s) > 80 and s.endswith(":") and L._AMENDING_VERB.search(s):
        return False    # "Hoofdstuk VI/1 van het ministerieel besluit ... wordt vervangen door:": the
                        # amending article's sentence, not a division title
    return bool(s) and (s.startswith("#") or bool(_linked_div(s)) or bool(L.DIV.match(s.lstrip("#* ")))
                        or s.startswith("PARTIE ") and L._RUN_TITLE.match(s) and not L.TOC.search(s)
                        or _section_title(s.lstrip("#* ")) or bool(L.OPINION_TITLE.match(s))
                        or bool(L.OPINION_HEADER.match(s)))


_HEAD_SEP = re.compile(r"^\s*(?:$|[.\-\u2013\u2014:])")


def _heading_shaped(line: str) -> bool:
    """A division or section line inside a quotation that reads as a heading: a Markdown
    heading, a label alone or followed by a separator, or a short title. A label followed
    by a long running sentence ("Chapitre III Au chapitre III, section 3, ...") is prose."""
    s = line.strip()
    if s.startswith("#") or _linked_div(s):
        return True
    t = s.lstrip("* ")
    m = L.DIV.match(t) or L.SECT.match(t)
    if not m:
        return False
    rest = t[m.end():]
    return bool(_HEAD_SEP.match(rest)) or len(rest.strip()) <= 120


def _line_offsets(A: bytes) -> list[int]:
    offs, i = [0], 0
    while True:
        j = A.find(b"\n", i)
        if j < 0:
            return offs
        offs.append(j + 1)
        i = j + 1


def _rstrip_end(A: bytes, s: int, e: int) -> int:
    while e > s and A[e - 1:e] in (b"\n", b" ", b"\t"):
        e -= 1
    return e


def _node(tid, key, parent, ord_, kind, segs, basis="file_layout", state="text", **kw):
    n = dict(tree_id=tid, node_key=key, parent_key=parent, ord=ord_, ord_source="file_order",
             kind=kind, segments=segs, basis=basis, state_printed=state, quality="ok")
    n.update(kw)
    return n


def _pk(out, expression, lg, work, part, prefix, prov):
    """Provision candidate from the address. Provision keys are minted only by the registry
    and resolver (IDENTITY.md), so no provision_key is written here: the candidate is kept in
    ext.provision_candidate with identity_pending = no_resolver. A repeated address in one
    expression and language marks the whole group address_collision."""
    base = sha((work + "|" + part).encode())[:20]
    ext = prov.setdefault("ext", {})
    ext["provision_candidate"] = prefix + base
    first = out["_seen"].setdefault("pk", {}).setdefault((expression, lg, base), prov)
    if first is prov:
        ext.setdefault("identity_pending", "no_resolver")
    else:
        for row in (first, prov):
            row.setdefault("ext", {})["identity_pending"] = "address_collision"


# Treaty texts can end with a closing formula, parallel signature columns,
# or both. Match lines, not mentions of the federal authorities within prose.
_CH_DATE = re.compile(
    r"(?:(?:(?:So g|G)eschehen|Unterzeichnet|Ausgefertigt|Erstellt|Gegeben) "
    r"(?:zu|in|am|im|und|auf)|(?:Fait|Signé) à|(?:Fatto|Firmato) a)\b"
    r"[^\n]{0,320}?(?:(?<!\d)\d{1,2}(?:\.|er|°)?|\b(?:dritten|neunten))\s+"
    r"(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember|"
    r"janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|"
    r"gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|dicembre)"
    r"\s+(?:des Jahres )?(?:1[6-9]|20)\d\d\b")
_CH_WITNESS = re.compile(
    r"(?:Zu Urkund(?:e)? (?:dessen|dessen,|des)|En foi de quoi|In fede di che|In witness whereof)\b")
_CH_ROLE = re.compile(
    r"(?:Für (?:den [Ss]chweizerischen Bundesrat|den Bundesrat der Schweizerischen Eidgenossenschaft|"
    r"die (?:Regierung der )?Schweizerische[n]? Eidgenossenschaft|die [Ss]chweizerische Regierung|"
    r"das Eidgenössische [^:|\n]{3,100}|das Bundesamt für Sozialversicherungen?)|"
    r"Im Namen des Schweizerischen Bundesrates|Pour (?:le Conseil fédéral|la Confédération) suisse|"
    r"Per (?:il Consiglio federale svizzero|la Confederazione svizzera))\s*:\s*")
_CH_COLUMNS = re.compile(r"(?:Für|Pour|Per) [^:|\n]{2,120}:.*\|\s*(?:Für|Pour|Per) [^:|\n]{2,120}:")


_CH_ENACT = re.compile(r'(?m)^[ \t]*(?:verordnet|beschliesst|arrête|ordina)\s*:\s*\Z', re.I)


def _ch_signoff(s: str) -> int | None:
    """UTF-8 start of a separate closing after substantive article text."""
    heading, _, body = s.partition("\n")
    offset = len(heading.encode()) + 1
    content = False
    for line in body.splitlines(keepends=True):
        t = line.lstrip(" \t>*#–-").strip()
        if content and t:
            if (_CH_DATE.match(t) or _CH_WITNESS.match(t) or _CH_COLUMNS.match(t)):
                return offset
            role = _CH_ROLE.match(t)
            if role:
                value = t[role.end():]
                if not value or value[0].isupper() or value[0] in "[(…":
                    return offset
        content |= bool(t)
        offset += len(line.encode())
    return None


def emit(out: dict, jur: str, path: str, data: bytes, keys, run: str, act: str,
         label: dict | None = None, commit: str | None = None, observed_on: str | None = None,
         parser: str = PARSER) -> tuple[str, dict]:
    """Append the rows of one provision file to out (table -> rows; out["_blobs"]).

    act: the act folder (corpus.act_of). label: for article files, the key and label read by
    the caller from the act README / file name ({"key", "label", "source", "ambiguous",
    "identity_pending"}); BE whole-act texts are segmented here."""
    J = C.JUR[jur]
    commit = commit or J["pin"]
    observed_on = observed_on or J["observed_on"]
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    repo_path = C.real_path(jur, path)  # where the bytes sit at the pin (layout of the commit)
    aid = "acq:" + sha((jur + "|" + h + "|" + repo_path).encode())[:16]
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=J["holding"],
                            path=repo_path, robots_state="bulk_release", licence=J["licence"],
                            authority="third_party", retrieved_from=J["origin"], commit=commit,
                            observed_on=observed_on))
    A = as_text(data)
    th = sha(A)
    if (th, aid) not in seen["text"]:         # one text row per acquisition: equal layers from
        seen["text"].add((th, aid))           # distinct sources keep each derivation edge
        blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=parser,
                         offset_unit="utf8-bytes", method="as_received"))
    s = A.decode("utf-8")
    kind = C.kind(jur, path)
    if jur == "CH":
        first, rest = s.split("\n", 1) if "\n" in s else (s, "")
        lab = C.expr_lang(jur, path, rest)
    else:
        first, rest = "", s
        lab = C.expr_lang(jur, path, s)
    lg = lab["lang"]
    expression = C.expression(jur, lg)
    corpus_expression = expression            # provision candidates collide per corpus expression
    work, wpend = C.work_of(jur, act, path)
    if getattr(keys, "CORE", False):          # identity core contract (idkeys.py)
        # One tree per provision file: the provisional expression name carries the corpus
        # path. Gap (marked): provisional name, not a registry-minted expression key.
        expression = expression + "#" + path
        rend = keys.rendition_id(expression, th, parser)
        digests = keys.build_spec_digests(IMPL)
        spec = {"expression": expression, "work": work, "digests": digests}
        add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=th,
                              format=keys.FMT, components=[th], recipe=keys.recipe(parser)))
    else:                                     # reference profile (family tests)
        rend = "r:" + sha((work + "|" + expression + "|" + th + "|" + path).encode())[:24]
        digests = {"text": th, "parser": parser, "implementation": IMPL, "file": path}
        spec = {"expression": expression, "digests": digests}
        add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=th))
    tid = keys.tree_id(work, expression, rend, digests)
    tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built",
                first_run=run, build_spec=spec)
    add("tree", tree)
    k1 = keys.node_key(tid, [1])
    tree["root_key"] = k1
    rext = {"jur": jur, "act": act, "file": path, "lang": lab["tag"], "lang_basis": lab["basis"],
            "authentic": C.authentic(jur, act, lg), "expression": expression}
    if wpend:
        rext["work_pending"] = wpend
    if lab.get("detector") not in (None, "und", lg):
        rext["lang_detector"] = lab["detector"]
    root = _node(tid, k1, None, 1, "instrument", [[th, 0, len(A), None]], ext=rext)
    nodes = [root]
    info = {"path": path, "act": act, "lang": lg, "expression": expression, "provisions": 0,
            "counted": 0, "suffixes": 0, "state": "text"}
    p_end = len(A.rstrip(b"\n"))
    if kind == "text":
        nodes += _be_text(tid, k1, th, A, s, lg, J, work, corpus_expression, out, keys, info)
    else:
        st = C.text_state(rest)
        info["state"] = st
        label = label or {}
        k2 = keys.node_key(tid, [1, 1])
        if jur == "CH":
            nl = A.find(b"\n")
            h_end = len(A) if nl < 0 else nl
            # A preamble file is addressable like an article. Its final
            # enacting formula is a sibling, not part of that address.
            formula = _CH_ENACT.search(s) if path.endswith('praeambel.md') else None
            closing = len(s[:formula.start()].encode()) if formula else _ch_signoff(s)
            if closing is not None:
                p_end = closing
            headings = [(0, h_end)]
            pseg = []
            for m in re.finditer(rb"(?m)^#{2,6}[ \t]+[^\n]+$", A[h_end:p_end]):
                a, b = h_end + m.start(), h_end + m.end()
                pseg.append([th, headings[-1][1], a, "between"])
                headings.append((a, b))
            if p_end > headings[-1][1]:
                pseg.append([th, headings[-1][1], p_end, "closing"])
            if not pseg:                    # the file consists of its title alone
                pseg = [[th, 0, p_end, None]]
        else:
            h_end = None
            pseg = [[th, 0, p_end, None]]
        prov = _node(tid, k2, k1, 1, "provision", pseg, state=STATE[st])
        raw = label.get("label")
        if raw and label.get("source") == "heading" and h_end is not None and raw.encode() in A[:h_end]:
            prov["label_raw"], prov["label_source"] = raw, "text"
        elif raw and label.get("source") == "readme":
            prov["label_raw"], prov["label_source"] = raw, "publisher_markup"
        elif jur == "BE" and (label.get("from") == "file_name" or
                              re.fullmatch(r"(?:art-[0-9]+[a-z]*(?:-bis|-ter)?|disp-trans-[0-9]+)\.md",
                                           path.rsplit("/", 1)[-1])):
            # A publisher file stem is a witness, not an inferred ordinal.
            prov["label_raw"], prov["label_source"] = path.rsplit("/", 1)[-1][:-3], "file_name"
        else:
            prov["label_source"] = "counted"
            info["counted"] += 1
        key = label.get("key") or ("file:" + path.rsplit("/", 1)[-1])
        pext = {"label_key": key, "label_from": label.get("from", "file_name")}
        for f in ("ambiguous", "identity_pending"):
            if label.get(f):
                pext[f] = label[f]
        if st != "text":
            pext["text_state"] = st
        if "~" in key:
            info["suffixes"] += 1
        prov["ext"] = pext
        if not label.get("identity_pending"):
            _pk(out, corpus_expression, lg, work, key, J["prefix"], prov)
        nodes.append(prov)
        info["provisions"] = 1
        if jur == "CH":
            for i, (a, b) in enumerate(headings, 1):
                nodes.append(_node(tid, keys.node_key(tid, [1, 1, i]), k2, i, "heading",
                                   [[th, a, b, None]], basis="rule"))
            if closing is not None:
                nodes.append(_node(tid, keys.node_key(tid, [1, 2]), k1, 2,
                                   "enacting_words" if formula else "signature",
                                   [[th, closing, len(A), None]], basis="rule"))
        info["label_key"] = key
    if jur == "BE":                           # page numbers and running heads inside a provision
        _carve_pages(nodes, A, th, tid, keys)
    out.setdefault("node", []).extend(nodes)
    return tid, info


def _trim(A, s, e):
    while s < e and A[s:s + 1] in b" \t\r\n":
        s += 1
    while e > s and A[e - 1:e] in b" \t\r\n":
        e -= 1
    return (s, e) if s < e else None


def _carve_pages(nodes, A, th, tid, keys):
    """Hold the page lines that common/page_furniture.py finds inside a labelled provision as its
    furniture children (the provision's own words become lead_in / between / closing segments)."""
    path, ords = {}, {}
    for n in nodes:                           # a parent precedes its children
        path[n["node_key"]] = (path[n["parent_key"]] if n.get("parent_key") else []) + [n["ord"]]

    def child(kind, parent, s, e, **kw):
        k = parent["node_key"]
        ords[k] = ords.get(k, 0) + 1
        p = path[k] + [ords[k]]
        c = _node(tid, keys.node_key(tid, p), k, ords[k], kind, [[th, s, e, None]], basis="rule", **kw)
        path[c["node_key"]] = p
        nodes.append(c)
        return c
    return page_furniture.carve(nodes, A, th, child, _trim, labelled=True)


_FORM_DIV = re.compile(
    r"\b(?:(?:(?:Les Chambres ont|Le (?:Parlement|Conseil)(?: régional)?(?: wallon)? a) "
    r"adopté (?:et|en) )?Nous(?:, Gouvernement(?: wallon)?,)? sanctionnons ce qui suit|"
    r"Nous avons arr[êe]t[ée] et arr[êe]tons|Arr[êe]te|Besluit|D[ée]cr[èe]te|Decreteert)\s*:\s*"
    r"(?=" + L.DIV_TITLE.pattern + r"|(?:chapitre|hoofdstuk|kapitel|titre|titel|section|afdeling|abschnitt)\s+(?:Ier|[IVXLC]+|\d+(?:er|re|e)?)\b)", re.I)

# Additional formulas in a publication with a fresh Article 1. Some
# introduce an agreement in an attachment rather than the decree itself:
# keep those words with the attachment, not in an executive formula.
_JOINED_DIV = re.compile(
    r"\b(?:Arr[êe]tent|sanctionnons ce qui suit)\s*:\s*|"
    r"\b(?P<intro>(?:Il est convenu ce qui suit|dont la teneur suit)\s*:|"
    r"(?:décision|convention collective de travail) suivante\s*[:.])\s*", re.I)

# A single title word between a decree formula and the first article.
_FORM_WORD = re.compile(
    r'\b(?:Arr[êe]te|D[ée]cr[èe]te|Besluit|Decreteert)\s*:\s*'
    r'(?=[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ]{3,34}\s*$)')

RECITAL = ("Vu ", "Considérant", "Gelet op", "Overwegende", "In Erwägung", "Aufgrund")


_DATED_TITLE = re.compile(r"(?:(?<=[.\s])|^)\d{1,2}(?:er|\.)? ?[^\W\d]+\.? \d{4}\.? ?[-–]? ?(?:Arr[êe]t[ée]|Besluit|Koninklijk|"
                          r"Königliche[rn]?|Ministeriel|Erlass|Loi|Wet|D[ée]cret|Decreet|Ordonnance|Ordonnantie|Gesetz|Dekret|Verordnung)\b")
_FIRST_RECITAL = re.compile(r"(?<=[!.:;,] )(?:Aufgrund|Vu|Gelet op|Considérant|In Erwägung|Overwegende)\b")
_REPORT_AFTER = re.compile(r"\s*(?:\d{1,2}(?:er|\.)? ?[^\W\d]+\.? \d{4}|Vu |Gelet |Aufgrund |ALBERT|PHILIPPE|"
                           r"Conseil d['’][EÉ]tat|Raad van State|Staatsrat|AVIS|Avis|ADVIES|Advies|Gutachten|"
                           r"BAUDOUIN|BOUDEWIJN|LEOPOLD|Arr[êe]t[ée] |Besluit |Erlass )")


_SIGNER = re.compile(r"\s*(?:Le|La|De|Der|Die)\s+(?:Vice-)?(?:Premier |Eerste )?(?:Ministre|Minister|Secrétaire|"
                     r"Staatssecretaris|Staatssekretär)")
_ANNEX_LABEL = re.compile(r"(?:#+\s*)?(?:\*\*)?(?:ANNEXES?|Annexes?|BIJLAGEN?|Bijlagen?|ANLAGEN?|Anlagen?)"
                          r"(?:\s+(?:[IVXLC]+|\d+(?:/\d+)?|[A-Z]))?\.?")
_BODY_START = re.compile(r"\s(?=(?:La|Le|Les|L['’]|Un|Une|Il|Elle|Ce|Cet|Cette|De|Het|Een|Deze|Die|Der|Das|Ein|Eine)\s+[a-zà-ÿäöü])")
_SALUTATION = re.compile(r"\s+(?:Madame|Monsieur|Mevrouw|Mijnheer|Sehr geehrte|Geachte)\b")
_OPINION_BODY = re.compile(r"(?<=[.'\"»”)] )(?:Le \d{1,2}(?:er)? [a-zéû]+ \d{4}|Op \d{1,2} [a-z]+ \d{4}|Am \d{1,2}\. [A-ZÄÖÜ][a-zäöü]+ \d{4})\b")


def _caption_body(ln: str):
    """Offset where body text starts on a long annex caption or opinion title line, or None."""
    if (m := _OPINION_BODY.search(ln)) is not None and L.OPINION_TITLE.match(ln):
        return m.start()
    m = _ANNEX_LABEL.match(ln)
    if not m:
        return None
    rest = ln[m.end():]
    sep = re.match(r"\s*[-–—:]\s*", rest)
    if sep:
        body = _BODY_START.search(rest, sep.end())
        if body and body.start() - sep.end() <= 160 and len(rest) - body.end() >= 40:
            return m.end() + body.end()
        return None
    if _SALUTATION.match(rest):
        return m.end() + len(rest) - len(rest.lstrip())
    return None


def _lead_kind(block: str) -> str:
    t = block.strip()
    if L.CLOSING.match(t) or L.REPORT_CLOSING.match(t):
        return "signature"
    if t.startswith(RECITAL):
        return "recital"
    if L.FORMULA.search(t):
        return "enacting_words"
    return "note"


# A title can wrap across physical lines, or several levels can occur on
# the same line. A title must not run across another operative article.
_GLUE = re.compile(r'(?<=;) +(?=(?:CHAPITRE|Section|HOOFDSTUK|Afdeling) )|(?<=[.)»”"])\s+(?=[A-ZÀ-Ý])|(?<=[a-zà-ÿ0-9]) (?=Section (?:[IVX]+\.[A-Z]|\d+\. - Modification ))')
# Standalone editorial rubrics in the Markdown export, sometimes
# terminated by an empty amendment tag. Treat as markers, not prose.
_MD_RUBRIC = re.compile(r'^#{1,6}\s+(?:Toelichting|Exposé des motifs|Erläuterungen|'
                         r'Annexes?|Bijlagen?|Anlagen?)[.:]?<?\s*$', re.I)
_MD_DIV = re.compile(r'^\s*#{1,6}\s+')
_AMEND = re.compile(r"\b(?:est|sont) (?:remplacé|modifié|supprimé|abrogé|inséré|complété)[es]*\b|"
                    r"\b(?:wordt|worden) (?:vervangen|gewijzigd|opgeheven)\b|"
                    r"\bwird (?:ersetzt|geändert|aufgehoben)\b", re.I)
_ARTICLE_OPEN = re.compile(r'\bArt(?:\.|icle|ikel)\s*(?:[IVXLC]+\.)?\d+(?:[./-]\d+)*(?:\.?[-–—]|\.\s+[A-ZÀ-Ý])')


def _outside_at(lines, k, col, qd):
    """Replay the outer quotation: an inner closing mark may not end it."""
    stack = []
    if qd and qd[k]:
        j = k
        while j and qd[j - 1]:
            j -= 1
        for line in lines[max(0, j - 1):k]:
            stack = L._marks(line, stack)
        if not stack:
            return False
    before = lines[k][:col]
    return not L._marks(before, stack) and (before.count('"') % 2 == 0 or before.endswith('"'))


_TITLE_AUX = re.compile(r"^(?:\(Tableau [A-Z]\)\.|[A-Z]\. [A-ZÀ-Ý]|§\s*\d+\. [A-ZÀ-Ý]|"
                        r"(?:\*\s*)?\[|-----|\(\d+\)<|<Abrogé par )")


_MD_LATIN = re.compile(r'(?<=[IVXLC0-9])(?i:' + L.LATIN + r')(?=[. _-]|$)')


def _md_division(s):
    """Interpret Justel annotations only for the Markdown division test.

    The suffix may be a regional version, a revision marker or a Latin
    extension to the number. Keep the full printed title in the node.
    """
    title = re.sub(r'^\[-\d+\s+', '', s.lstrip('# '))
    title = _MD_LATIN.sub('', title, count=1)
    title = title.replace('_', ' ')
    return bool(L.DIV.match(title) or L.SECT.match(title))


def _marked_continuation(t):
    if not t:
        return True
    if _MD_DIV.match(t):
        return _md_division(t)
    return len(t) <= 280 and _TITLE_AUX.match(t)


# Justel also prints undashed titles, sometimes below the number.
_PLAIN_TITLE = re.compile(
    r"(?:CHAPITRE|Section|HOOFDSTUK|Afdeling) (?:[IVXLC]+|[0-9]+(?:re|er)?)\.?(?: +(?:- *)?|\n\n)"
    r"[A-ZÀ-Ý][^.!?;:|\n]{1,150}(?: (?:Section|Afdeling) (?:[IVX]+|\d+(?:re)?)\. (?:- )?[A-ZÀ-Ý][^.!?;:|\n]{1,100})?")


_SUBTITLE = re.compile(r" (?:Section|Afdeling) (?:[IVX]+|\d+(?:re)?)\. [A-ZÀ-Ý]")
_LIST_END = re.compile(r"Section [IVX]+\.[A-ZÀ-Ý][^.!?;:|\n]{1,100}\n\n[a-z][^.!?;:|\n]{1,100}")


def _inline_division(A, lines, offs, i0, e, b0, b1, qd=None, sibling=False, leaving_quote=False):
    """Return the byte offset of a trailing, glued or wrapped division title."""
    for k in range(max(i0, e - 24), e):
        line = lines[k]
        if not line or b1 - offs[k] > len(line.encode()) + 1400:
            continue
        md = _MD_DIV.match(line) if k > i0 else None
        # Prefer the outer heading over any subheading on the same line.
        physical = k > i0 and _is_head_line(line) and (md or _heading_shaped(line))
        for m in ([None] if physical else []) + list(_GLUE.finditer(line)):
            if m is None:
                title = line.lstrip("#* ")
                if not (L.DIV.match(title) or L.SECT.match(title) or md and _md_division(line)):
                    continue
                start = offs[k]
            else:
                if not line.startswith(('Section ', 'Afdeling ', 'CHAPITRE ', 'HOOFDSTUK '), m.end()) \
                        and not L.DIV_TITLE.match(line, m.end()):
                    continue
                start = offs[k] + len(line[:m.end()].encode())
                if not L.DIV_TITLE.match(line, m.end()) and not (
                        sibling and b0 < start < b1 and b1 - start <= 500
                        and (_PLAIN_TITLE.fullmatch(A[start:b1].decode())
                             or _LIST_END.fullmatch(A[start:b1].decode()))):
                    continue
            if not (b0 < start < b1 and b1 - start <= 1400):
                continue
            tail = A[start:b1].decode()
            if L.TOC.search(tail) or '|' in tail or _ARTICLE_OPEN.search(tail) or _AMEND.search(tail):
                continue
            if m is None:
                # A second line can finish a title or annotate it. Do not
                # treat a budget table or the article's next sentence as a title.
                body = re.split(r'(?m)^(?:-{5,}|<Abrogé par |\(\d+\)<)', tail)[0]
                more = body.splitlines()[1:]
                if not (md and all(map(_marked_continuation, tail.splitlines()[1:]))) and any(
                        t and (len(t) > 140 or t.endswith(('.', ';', ':')) or t[0].isdigit())
                        for t in more):
                    continue
            closes = (m and line[:m.start()].endswith(('".', '».')) and qd and qd[k]
                      and leaving_quote and L.DIV_TITLE.match(line, m.end()))
            if not closes and not _outside_at(lines, k, m.start() if m else 0, qd):
                # Peer articles can themselves be in a quoted replacement.
                # Check for a further opening within the preceding article.
                if not (sibling and m and L.DIV_TITLE.match(line, m.end())):
                    continue
                prefix = A[b0:start].decode()
                # Justel sometimes closes a straight opener with ».
                unpaired = prefix.count('"') % 2 and (
                    '»' not in prefix or prefix.rsplit('»', 1)[1].count('"') % 2)
                if L._marks(prefix, []) or unpaired:
                    continue
            # A quoted replacement may have opened on a preceding line,
            # with a straight closing mark still present after the title.
            if tail.count('"') % 2 or L._open_quote(A[b0:start].decode()):
                continue
            return start
    return None


def _division_pieces(A, start, end):
    """Split an adjacent hierarchy. Keep editorial footnotes out of headings."""
    text = A[start:end].decode()
    cuts = [(0, 'heading')]
    if _PLAIN_TITLE.fullmatch(text) and (sub := _SUBTITLE.search(text)):
        cuts.append((sub.start() + 1, 'heading'))
    for m in L.DIV_TITLE.finditer(text):
        pre = text[:m.start()].rstrip()
        if not pre.strip('# ') or not text[m.start()].isupper():
            continue
        if not text[m.start() - 1].isspace() or L._open_quote(pre):
            continue
        at = m.start() if not pre.endswith('#') else len(pre.rstrip('#'))
        cuts.append((at, 'heading'))
    for mark in re.finditer(r'(?m)^(?:#{1,6}\s+|[A-Z]\. [A-ZÀ-Ý]|\(Tableau [A-Z]\)\.|\*?\[)', text):
        if mark.start():
            cuts.append((mark.start(), 'heading' if mark[0][0] not in '([*' else 'note'))
    for mark in re.finditer(r'(?m)^(?:-{5,}|\(\d+\)<|<Abrogé par |§\s+\d)', text):
        cuts.append((mark.start(), 'note'))
    last = end
    for off, kind in sorted(cuts, reverse=True):
        a = start + len(text[:off].encode())
        b = _rstrip_end(A, a, last)
        if b > a:
            yield [a, b, kind, None]
        last = a


def _report_quote_end(lines, offs, r, i0, e, c0):
    """In a report, an article quoted after a line ending in « ends at the matching »; the
    report's own prose resumes after it. Returns (line, byte after ») or None."""
    sc = r.get("scope") or []
    if not sc or not sc[0].startswith("rpt:"):
        return None
    prev = next((x for x in reversed(lines[:i0]) if x.strip()), "")
    if not prev.rstrip().endswith("\u00ab"):
        return None
    bal = 1
    for k in range(i0, e):
        x = lines[k]
        for p in range(c0 if k == i0 else 0, len(x)):
            if x[p] == "\u00ab":
                bal += 1
            elif x[p] == "\u00bb":
                bal -= 1
                if bal == 0:
                    if k == e - 1 and not x[p + 1:].strip():
                        return None          # the quotation ends with the article
                    return k, offs[k] + len(x[:p + 1].encode())
    return None


def _signed_single(lines, offs, qd, zn):
    """Single enactment and article printed together, with optional dated closing."""
    clauses = [(i, m) for i, line in enumerate(lines) if not qd[i] and not zn[i]
               for m in re.finditer(r"\b(?:(?:Arr[êe]te|sanctionnons ce qui suit|Prend la décision suivante)\s*:\s+|Modification du CHAPITRE [IVX]+\. - [^.:\n]{1,180} )(?=(?P<label>Article unique|Seul article)(?:\.|\s+[-–—])\s+\S)", line)
               if not L._open_quote(line[:m.start()])]
    if len(clauses) != 1:
        return None
    i, m = clauses[0]
    closing = annex = None
    for j in range(i + 1, len(lines)):
        if not lines[j].strip() or qd[j]:
            continue
        if closing is None and L.CLOSING.match(lines[j]):
            closing = offs[j]
        if zn[j] or lines[j].startswith("Annexe :"):
            if closing is None:
                return None                 # ambiguous undated annex reference
            annex = offs[j]
            break
    return (i, offs[i] + len(lines[i][:m.start()].encode()),
            offs[i] + len(lines[i][:m.end()].encode()), closing, annex, m["label"])


ANNEX_TITLE_MAX = 500   # bytes: a longer line opening an annex holds the annex text itself
# the heading of a sole article ("### Enig art.", "Article unique", "Einziger Artikel")
SOLE_HEAD = re.compile(r"^(?:#+\s*)?(?:\*\*)?(?P<l>Enig(?:e)? art(?:\.|ikel)|Article unique|Seul article|Einziger Artikel|"
                       r"(?<=# )Enig(?=\.$))(?:\.?(?:\*\*)?\s*$|\.\s+\S)")
# a short annex title inside an annex ("Annexe 4 - RID", "Bijlage 1 - Bevoegde overheden")
ANNEX_DASH_TITLE = re.compile(r"^(?:#+\s*)?(?:\*\*)?(?:Annexe|Bijlage|Anlage|ANNEXE|BIJLAGE|ANLAGE)\s+"
                              r"(?:\d+(?:re|er|e|ste|de)?|[IVXLC]+|[A-Z])\s*[-\u2013\u2014]\s*\S")


# Circulars sometimes have no article labels. A printed sequence of numbered
# divisions separated by dashes still gives us explicit structural boundaries.
_DIV_MARK = re.compile(
    r"(?P<word>Chapitre|Hoofdstuk|Kapitel|Section|Sous-section|Afdeling|Onderafdeling|Abschnitt|Unterabschnitt)"
    r"\s+(?P<lab>[IVXLC]+(?:er|re)?|\d+(?:er|re|e|ste|de)?)\.?\s*[-–—:]\s+", re.I)
_PROSE_START = re.compile(
    r"\s+(?=(?:Les?|La|L['’]|Dans|Pour|En|Au|Aux|Des|Un[es]?|Chaque|Cette|Lorsqu[e'’]|Conformément|"
    r"De|Het|Dit|Deze|Die|Der|Das|\d+\.\d+)\b)")


_AGENCY_TITLE = re.compile(
    r"(?:SERVICE PUBLIC F[ÉE]D[ÉE]RAL|FEDERALE OVERHEIDSDIENST|FÖDERALER ÖFFENTLICHER DIENST) "
    r"[A-ZÀ-ÖØ-Þ ,'-]{2,175}")


def _opening_titles(lines, offs, limit):
    """Return the heading run and the first non-title byte (if any)."""
    titles = []
    for i, line in enumerate(lines):
        if offs[i] >= limit:
            break
        if not line.strip():
            continue
        if not _MD_DIV.match(line):
            if len(titles) == 1 and _AGENCY_TITLE.fullmatch(line):
                # In unnumbered notices the issuing body and an exact
                # repetition of the title can precede the running text.
                first = next(x for x in lines if x.strip())
                title = first.partition(' - ')[2].strip().removesuffix('.')
                j = next((k for k in range(i+1, len(lines)) if lines[k].strip()), None)
                if (len(title) >= 20 and j is not None and lines[j].startswith(title + ' ')
                        and re.match(r'[A-ZÀ-ÖØ-Þ]', lines[j][len(title)+1:])):
                    stop = offs[j] + len(title.encode())
                    if stop + 1 < limit:
                        titles.extend([[offs[i], offs[i] + len(line.encode()), 'heading', None],
                                       [offs[j], stop, 'heading', None]])
                        return titles, stop + 1
            return titles, offs[i] if titles else 0
        titles.append([offs[i], offs[i] + len(line.encode()), "heading", None])
    return titles, limit if titles else 0


def _circular(lines, offs, A, zn, lg):
    """Split a text without articles at explicit chapter and section openings. Emit
    the title separately where the body starts on that same line. In doubt on a
    long line, keep the words after the printed marker with the body."""
    marks = [(i, m) for i, x in enumerate(lines) if zn[i] != "tbl" and
             (m := _DIV_MARK.match(x)) and not L.TOC.search(x[:150])]
    if len(marks) < 2:
        return []
    parts, body = _opening_titles(lines, offs, offs[marks[0][0]])
    scope, counts = [], {}
    annex = False

    def flush(until):
        if body >= until:
            return
        end = _rstrip_end(A, body, until)
        if end <= body:
            return
        if annex:
            parts.append([body, end, "annex", None])
        else:
            seq = counts.get(tuple(scope), 0)
            counts[tuple(scope)] = seq + 1
            parts.append([body, end, "provision", {"key": "text", "label_raw": None, "suffix": seq,
                         "scope": list(scope), "block_lang": lg, "lang": lg}])

    by_line = dict(marks)
    for i, ln in enumerate(lines):
        if offs[i] < body:
            continue
        if zn[i].startswith("ann:") and (not i or zn[i - 1] != zn[i] or L.numbered_annex(lines, i)):
            flush(offs[i])
            annex, body = True, offs[i]
            continue
        if annex or i not in by_line:
            continue
        flush(offs[i])
        m = by_line[i]
        while m:
            word = m["word"].lower()
            lvl = ("chap" if word in ("chapitre", "hoofdstuk", "kapitel") else
                   "subsec" if word in ("sous-section", "onderafdeling", "unterabschnitt") else "sec")
            order = {"chap": 0, "sec": 1, "subsec": 2}
            scope = [x for x in scope if order[x.split(":")[0]] < order[lvl]]
            scope.append(lvl + ":" + L.norm_label(m["lab"]))
            a = offs[i] + len(ln[:m.start()].encode())
            nxt = _DIV_MARK.search(ln, m.end(), m.end() + 200) if lvl == "chap" else None
            if nxt:
                cut = nxt.start()
            elif len(ln) - m.end() > 120:
                prose = _PROSE_START.search(ln, m.end() + 1, m.end() + 200)
                cut = prose.end() if prose else m.end()
            else:
                cut = len(ln)
            body = offs[i] + len(ln[:cut].encode())
            parts.append([a, _rstrip_end(A, a, body), "heading", None])
            m = nxt
        if body == offs[i] + len(ln.encode()):
            body = next((offs[k] for k in range(i + 1, len(lines)) if lines[k].strip()), len(A))
    flush(len(A))
    return parts if any(k == "provision" for _, _, k, _ in parts) else []


_BE_HEADINGS = (_DIV_MARK,) + headings_for("nl", "de", default=False)
_BE_TRAILING = trailing_for("fr", "nl", "de")
_PARAGRAPH = re.compile(r"\s+(?=§\s*\d)")
_ACT_TITLE = re.compile(
    r"\b\d{1,2} [A-ZÀ-Ý]{3,12} \d{4}\. - (?:Arrêté royal|Arrêté ministériel|Koninklijk besluit|"
    r"Arrêté du Gouvernement|Ministerieel besluit|Loi|Wet)\b")
_ACT_RECITAL = ("Vu la", "Vu le", "Vu les", "Vu l'", "Vu l’", "Gelet op")
_CITE = re.compile(r'(?:[«“„"]|\b(?:voir|zie|cf\.))\s*$', re.I)


def _dated_preamble(lines, offs, start, stop):
    """Within a prose run before an enacted division, locate the fresh act.

    A report may quote articles before the decree. Require the dateline
    *and* a separate first recital, not a date cited in the opinion.
    """
    following = None
    first = bisect.bisect_right(offs, start) - 1
    for k in range(stop - 1, first - 1, -1):
        x = lines[k]
        if not x.strip():
            continue
        if following is not None and lines[following].startswith(_ACT_RECITAL):
            for m in reversed(list(_ACT_TITLE.finditer(x))):
                prefix = x[:m.start()]
                if _CITE.search(prefix) or L._open_quote(prefix):
                    continue
                a = offs[k] + len(prefix.encode())
                if a >= start:
                    return a, offs[following]
        following = k
    return None


def _report_transition(A, lines, offs, i0, e, b0, b1):
    """After the last numbered part of an opinion, detach the actual act.

    The dateline can follow the last footnote or signature *on the same line*.
    Require a transition to the enacting zone (checked by caller); a quoted
    reference in the opinion is not a dateline.
    """
    for k in range(e - 1, i0 - 1, -1):
        x = lines[k]
        for m in reversed(list(_ACT_TITLE.finditer(x))):
            if _CITE.search(x[:m.start()]) or (L._open_quote(x[:m.start()]) and '»' in x[m.end():]):
                continue
            a = offs[k] + len(x[:m.start()].encode())
            if b0 < a < b1:
                return k, a, "heading"
    end, reason = close_span(A, b0, b1, headings=(), trailing=_ACT_RECITAL + _BE_TRAILING,
                             strip_md=True)
    if reason:
        k = bisect.bisect_left(offs, end)
        while k < e and not lines[k].strip():
            k += 1
        if k < e and _rstrip_end(A, b0, end) > b0:
            return k, offs[k], None
    return None


def _annex_end(A, lines, offs, i0, e, b0, b1, qd):
    """A separately numbered chapter and its list need not have any articles."""
    if not any(not qd[k] and _DIV_MARK.match(lines[k].lstrip("#* ")) for k in range(i0 + 1, e)):
        return e
    end, reason = close_span(A, b0, b1, headings=_BE_HEADINGS, trailing=_BE_TRAILING,
                             heading_max=650, strip_md=True)
    if reason:
        k = bisect.bisect_left(offs, end)
        while k < e and not lines[k].strip():
            k += 1
        if k < e and not qd[k] and not L.TOC.search(lines[k]):
            return k
    return e


# A disposition reproduced in the statute series is published text outside the
# article being discussed. Decision kinds are reserved for decision roots.
_EXCERPT = re.compile(r"^#\s+\d{1,2}(?:er)? \w+ \d{4}\. - (?:Extrait de l['’])?arrêt n[°º]\s*\d", re.I)
_DISPOSITION = re.compile(r'(?im)^Par ces motifs,\s+la Cour\b')
_PRONOUNCED = re.compile(r'(?im)^Ainsi (?:prononcé|rendu) en langue')


# In the multilingual Justel export, translations and related notices
# follow the act in the same record. The agency, date and instrument type
# are printed in a single header. Require a signature host for these.
_AGENCY_RECORD = re.compile(
    r"^(?:Annexe )?(?:(?:FÖDERALER ÖFFENTLICHER DIENST|MINISTERIUM|SERVICE PUBLIC F[ÉE]D[ÉE]RAL|FEDERALE OVERHEIDSDIENST) "
    r"[A-ZÀ-ÖØ-Þ ,'-]{2,175} )?\d{1,2}(?:er|\.)? [A-ZÀ-ÖØ-Þ]{3,10} \d{4}\.? [-–] "
    r"(?:Ministerieller Erlass|Königlicher Erlass|Arrêté royal|Koninklijk besluit|Avis [A-Z]+-\d+)\b")
_AGREEMENT_VERSION = re.compile(
    r"^Accord entre le Gouvernement du Royaume de Belgique et le Gouvernement\b")


_REGION_CAPTIONS = {"COMMUNAUTES ET REGIONS", "COMMUNAUTÉS ET RÉGIONS",
                    "GEMEENSCHAPPEN EN GEWESTEN", "REGION WALLONNE", "RÉGION WALLONNE"}
_CAPTION = re.compile(r"[A-ZÀ-Ý][a-zà-ÿ]+(?: [a-zà-ÿ]+){0,4}")


# Longer rubrics (elisions, compounds, qualified names) only in a
# series already established by independent short rubrics.
_LONG_CAPTION = re.compile(r"[A-ZÀ-Ý][a-zà-ÿ]+(?:[ ’'-][A-Za-zÀ-ÿ]+| « [a-zà-ÿ ]{1,36} »){1,18}")


_EXECUTIVE = re.compile(
    r'Rechtsgrond(?:en|\(en\))?|Vormvereiste(?:n|\(n\))?|Motivering|Juridisch kader|'
    r'Initiatiefnemer(?:s|\(s\))?')


def _justel_titles(lines, starts, zn, qd):
    """Map the first to last line of a Justel heading, inclusive."""
    titles = {}
    for i, line in enumerate(lines):
        if not qd[i] and zn[i] != 'tbl':
            if _EXECUTIVE.fullmatch(line):
                following = next((x for x in lines[i+1:i+5] if x.strip()), '')
                if following.startswith(('Dit besluit ', 'De volgende ', 'Het besluit ', 'Dit decreet ')):
                    titles[i] = i
            elif (line.startswith(('Commission paritaire ', 'Sous-commission paritaire '))
                  and L.TRANSLATION.match(line) and '(Convention enregistrée le ' in line):
                titles[i] = i
            elif (line.startswith('TITRE ') and re.fullmatch(r'TITRE [IVX]+\. - Recettes(?: en)?', line)
                  and i+2 < len(lines) and not lines[i+1] and lines[i+2].rstrip() in ('courantes', 'de capital', 'capital')):
                titles[i] = i + 2
        if (line.startswith('+++') and i + 2 < len(lines) and lines[i + 1] in _REGION_CAPTIONS
                and not line.strip('+') and re.fullmatch('={3,}', lines[i + 2])):
            titles[i] = i + 2
        # The line containing an opening guillemet has zero entry depth.
        # A replacement heading itself belongs to the inserted text too.
        if line.startswith(('"', '«', '“')) and _heading_shaped(line[1:].lstrip()):
            j = next((k for k in range(i + 1, min(len(lines), i + 5)) if lines[k].strip()), None)
            if j and qd[j] and zn[i] == zn[j] and (not qd[i] or qd[i] == qd[j]):
                qd[i] = qd[j]
                titles[i] = i
    # Plain nominal captions: require repetition at article boundaries
    # in one zone, following completed sentences. A lone phrase
    # in an article or at the end of a document isn't enough.
    series = {}
    for prev, after in zip(starts, starts[1:]):
        i = after - 1
        while i > prev and not lines[i].strip():
            i -= 1
        if i <= prev or zn[i] != zn[after]:
            continue
        line = lines[i]
        annex = zn[i].startswith('ann:')
        if (not qd[i] and not qd[after] and zn[prev] == zn[i] and i + 1 < after
                and (annex or not zn[i] and not qd[prev] and not lines[i-1].strip())
                and (_CAPTION.fullmatch(line) or len(line) <= 130 and _LONG_CAPTION.fullmatch(line))):
            j = i - 1
            while j > prev and not lines[j].strip():
                j -= 1
            if lines[j].endswith('.'):
                series.setdefault(zn[i], []).append(i)
    for zone, candidates in series.items():
        short = {lines[i] for i in candidates if _CAPTION.fullmatch(lines[i])}
        if len(short) >= (3 if zone else 2):
            titles.update((i, i) for i in candidates)
    titles.update((k, v) for k, v in _division_titles(lines, qd, zn).items() if k not in titles)
    return titles


# a division title alone on its line, number then a dash: "HOOFDSTUK 2. - Wijzigingen van ..."
_DIV_LINE = re.compile(r"(?:#{1,6}\s+)?(?:\*\*)?(?P<w>CHAPITRE|HOOFDSTUK|KAPITEL|TITRE|TITEL|Chapitre|Hoofdstuk|Kapitel|"
                       r"Titre|Titel)\s+(?P<n>\d{1,3}|[IVXLC]{1,7})(?:er|re|e|ste|de)?\.?\s*[-–—]\s+\S")


def _division_titles(lines, qd, zn):
    """The document's own division titles (first line -> last line) that continue its numbering
    (the previous title of the same word, outside quotation, has the number before) and follow
    a finished sentence: "HOOFDSTUK 2. - Wijzigingen ..." after "HOOFDSTUK 1. - ..." in a report's
    article comments, even when its own prose follows before the next article. A lower-case
    line right after it is the title's continuation ("... van titel XVI" / "van het decreet ...")."""
    last, out = {}, {}
    for k, x in enumerate(lines):
        if qd[k] or len(x) >= 300 or zn[k] == "tbl":
            continue
        m = _DIV_LINE.match(x)
        if not m:
            continue
        w = (m["w"].lower(), zn[k])
        n = int(m["n"]) if m["n"].isdigit() else L.roman_int(m["n"])
        p = next((t for t in reversed(lines[max(0, k - 4):k]) if t.strip()), "")
        if last.get(w) == n - 1 and re.search(r"[.;!?)»”]\s*$", p) and not L._open_quote(x):
            end = k
            j = next((y for y in range(k + 1, min(len(lines), k + 3)) if lines[y].strip()), None)
            if (j is not None and not qd[j] and len(lines[j]) < 250 and re.match(r"[a-zà-ÿ]", lines[j])
                    and not re.search(r"[.;:]\s*$", lines[j])):
                end = j
            out[k] = end
        last[w] = n
    return out


# In this series line breaks can disappear between a table (sometimes
# just the image pointer) and its attestation. Require a complete dating
# formula followed by a byline or a terminal execution formula. Do not
# cut at a cited date or at a month continuing a German date list.
_DATED_END = re.compile(
    r"(?<!\S)(?:(?:Donné à |Donn' \. )?(?:Bruxelles|Namur|Eupen|\*{4}),? le "
    r"\d{1,2}(?:er)? [a-zà-ÿ']{3,12}(?: \([^()\n]{1,70}\))? \d{4}"
    r"(?:\.\n+| (?=Par le Gouvernement))(?=[A-ZÀ-Ý*])|"
    r"(?:Nous )?[Pp]romulguons l[ae] présent\w*\b|Vu pour être annexé à )")
_POINTER = re.compile(r'(?<!\S)Pour la consultation du tableau, voir image\.?\s*$')
_GERMAN_RECITAL = re.compile(r'(?<=[,!] )Aufgrund (?:de[rs]|von) ')
_OPINION = re.compile(r"(?<!\S)AVIS DU CONSEIL D['’][EÉ]TAT (?=Le Conseil d['’][EÉ]tat, section de législation)")
_COMMENT = re.compile(r'Chapitre ([IVX]+|\d+) (?=Au chapitre \1, )')
_RANK = re.compile(r'(?m)^(?:NIVEAU [IVX]+(?:bis)?|Afdeling [A-Z]: [^\n]+)$')
_PAY = re.compile(r'(?<!\S)Annexe (\d+)\.? - Tarif des? ')


_BYLINE = re.compile(
    r"(?:Par (?:le|la) |Pour (?:le|la) |L(?:e|a|es) (?:Premier |Vice-)?(?:Ministre|Président|Fonctionnaire)|"
    r"[A-ZÀ-Ý][a-z]?\. (?:[A-ZÀ-Ý]{2}|Pour la consultation)|[A-ZÀ-Ý]{3,} Par le Roi|\*{4} )")


# A single annex designation, a table placeholder and the attestation
# often share a physical line. Require both published formulae.
_ATTESTED_IMAGE = re.compile(
    r'(?<!\S)Pour la consultation du tableau, voir image\.?\s+'
    r'(?P<attest>Vu pour être annexé à |Gesehen, um de[mr] )')
_ANNEX_INTRO = re.compile(r'(?m)^(?:Pr[ée]ambule|Präambel)\.?[ \t]*\r?$')


def _image_boundary(text):
    if text.startswith(('Annexe ', 'ANLAGE ', 'Anlage ')):
        m = _ATTESTED_IMAGE.search(text)
        if m and not L._open_quote(text[:m.start()]):
            return m


_DE_DATED_END = re.compile(
    r'(?<=[.?!)]\s)Brüssel, den \d{1,2}\. (?:Januar|Februar|März|April|Mai|Juni|Juli|August|'
    r'September|Oktober|November|Dezember) \d{4}\.?\s+'
    r"[A-ZÄÖÜ]\.(?:[- ]?[A-ZÄÖÜ]\.){0,3} [A-ZÀ-ÖØ-Þ][a-zA-ZÀ-ÖØ-öø-ÿ'-]+"
    r"(?: [A-ZÀ-ÖØ-Þ][a-zA-ZÀ-ÖØ-öø-ÿ'-]+){0,3}\.?\s*$")


def _signed_end(body, quoted):
    if not quoted and 'Brüssel, den ' in body[-160:]:
        german = _DE_DATED_END.search(body, max(0, len(body) - 160))
        if german and not L._open_quote(body[:german.start()]):
            yield german.start(), 'signature', True
            return
    for m in _DATED_END.finditer(body, max(1, len(body) - 2400)):
        prefix = body[max(0, m.start()-64):m.start()]
        if not prefix.strip() and not body[:m.start()].strip():
            continue
        if (prefix.endswith((' à ', ' à: ', ' à\n', ' de ', ' le ', ' : « ', '« ', '" '))
                or m[0].startswith('promulguons')):
            continue
        tail = body[m.start():]
        if ('»' in tail or '”' in tail or '«' in tail or '“' in tail or '"' in tail or
                re.search(r'(?m)^(?:Art\.|Article |CHAPITRE |Annexe |§ )', tail)):
            continue
        if not (L.CLOSING.match(tail) or m[0].startswith(('Nous promulguons ', '****, ',
                                                        'Donn\' . ', 'Bruxelles le '))
                or '(' in m[0]):
            continue
        if '\n' in m[0] and not _BYLINE.match(body, m.end()):
            continue
        if L._open_quote(body[:m.start()]):
            continue
        if quoted and not (prefix.endswith('\n') and '\n' in m[0] and
                           re.search(r'\n(?:[A-Z]\. [A-Z]{2}|Pour le (?:Collège|Gouvernement) |La Ministre|Le Ministre)', tail)):
            continue
        yield m.start(), 'signature', True
        return


_SIGNER_ANNEX = re.compile(r"\b[A-ZÀ-Ý]\.(?:[ -]?[A-ZÀ-Ý]\.)*\s*[A-ZÀ-Ý][A-ZÀ-Ý'’-]{2,}(?: [A-ZÀ-Ý][A-ZÀ-Ý'’-]{2,})? (?=(?:Annexe|Bijlage|Anlage)"
                           r"(?: (?:Annexe|Bijlage|Anlage))? (?:à l['’]arrêté|au décret|à l['’]ordonnance|à la loi|bij het besluit|bij het decreet|"
                           r"zum|zur|n[°º] ?\d|[IVX]+\b|\d+\b))")


def _local_breaks(text, kd, report, quoted, circular):
    if kd == 'heading' and not quoted and re.match(r'### Chapitre \d+(?:\.\d+)+\. ', text):
        nota = re.search(r'(?<= )NOTA(?: \d+)?\. (?=[A-ZÀ-Ý])', text)
        if nota and not L._open_quote(text[:nota.start()]):
            yield nota.start(), 'note', True
            return
    if kd == 'heading' and not quoted and (m := _image_boundary(text)):
        yield m.start(), 'annex', True
        yield m.start('attest'), 'signature', True
        return
    if not quoted and kd == 'signature' and (m := _SIGNER_ANNEX.search(text)) and len(text) - m.end() >= 200:
        yield m.end(), 'annex', True     # "W. BORSUS Annexe Annexe à l'arrêté ministériel du 17 avril
        return                           # 2024 ...": the annex printed on the signer's line
    if not quoted and kd == 'annex':
        for m in _ANNEX_INTRO.finditer(text):
            if not L._open_quote(text[:m.start()]):
                yield m.start(), 'heading', True
                if text[m.end():].strip():
                    yield len(text) - len(text[m.end():].lstrip()), 'annex', True
    if report and kd in ('note', 'enacting_words', 'provision', 'recital'):
        for m in _OPINION.finditer(text):
            yield m.start(), 'heading', False
            yield m.end(), 'note', False
        for m in re.finditer(r'(?m)^Par ces motifs, Vu ', text):
            yield m.start(), 'note', False
        if quoted:
            for m in re.finditer(r'(?m)^' + _COMMENT.pattern, text):
                yield m.start(), 'heading', False
                yield m.end(), 'note', False
    if kd in ('provision', 'annex'):
        if circular:
            # A circular may carry several pages of published footnotes
            # after the cabinet's subscription. The formula here is exact.
            mark = re.search(r'(?m)^Bruxelles, le \d{1,2}(?:er)? [a-zà-ÿ]+ \d{4}\.\n+Le Premier Ministre, ', text)
            if mark:
                yield mark.start(), 'signature', True
                return
        if not quoted and kd == 'provision' and text.startswith('Article '):
            annex = re.search(r'(?<=\. )Annexe [IVXL]+ auprès du Règlement ', text)
            if annex and not L._open_quote(text[:annex.start()]):
                yield annex.start(), 'annex', True
        yield from _signed_end(text, quoted)
    if not quoted and kd == 'provision' and 'NIVEAU ' in text and 'uitvoering van dit besluit' in text:
        schedule = re.search(r'(?m)^NIVEAU I\n+Afdeling [A-Z]: [^\n]+\n+Rang \d+: ', text)
        if schedule and len(re.findall(r'(?m)^Rang \d+: ', text[schedule.start():])) >= 2:
            end = None
            for m in _RANK.finditer(text, schedule.start()):
                if end is not None and text[end:m.start()].strip():
                    yield end, 'annex', True
                yield m.start(), 'heading', True
                end = m.end() + 1
                while end < len(text) and text[end].isspace():
                    end += 1
            if end is not None and text[end:].strip():
                yield end, 'annex', True
    if 'Annexe 1' in text and 'voir image' in text and kd in ('heading', 'annex', 'provision'):
        tariffs = list(_PAY.finditer(text))
        if (len(tariffs) >= 2 and (not tariffs[0].start() or
                text[:tariffs[0].start()].rstrip().endswith(('comme suit :', 'comme suit:')))
                and all(int(m[1]) == i and (i == 1 or text[:m.start()].rstrip().endswith('voir image'))
                        for i, m in enumerate(tariffs, 1))):
            for m in tariffs:
                yield m.start(), 'annex', False


_PART_SCHEDULE = re.compile(r'^(?:Partie|Deel|Teil) ([0-9]{1,3}) ')
_DIVISION = re.compile(r'(?<!\S)([0-9]{1,3}(?:\.[0-9]{1,3}){1,7}) +'
                       r'(?!(?:EUR|BEF|ECU|USD|CHF|GBP)\b)'
                       r'(?=[A-ZÀ-ÖØ-Þ]|\((?:supprimé|vervallen|aufgehoben)\))')


def _packed_heads(line):
    """A printed part and its contents can share one physical line."""
    part = _PART_SCHEDULE.match(line)
    if not part and not _DIVISION.match(line):
        return []
    root = part[1] if part else line.partition('.')[0]
    hits = [(m.start(), tuple(map(int, m[1].split('.')))) for m in _DIVISION.finditer(line)
            if m[1].startswith(root + '.')]
    heads = []
    prev = ()
    for i, (pos, key) in enumerate(hits):
        # Ignore repeated references and jumps followed by a return to
        # the sequence (e.g. a reference to a later chapter).
        if key <= prev or i+1 < len(hits) and prev < hits[i+1][1] < key:
            continue
        heads.append(pos)
        prev = key
    if len(heads) < 3 or not part and heads[0] != 0:
        return []
    return ([0] if part else []) + heads


def _divisions(pieces, data, contents=frozenset()):
    """Separate contents entries and runs of standalone decimal titles.

    Only split non-article material. A numeric reference in running
    text or a numbered sentence is not a new heading or address.
    contents: start offsets of lines inside a table of contents ("TABLE DES MATIERES"); a line
    there that packs a part and its entries ("Partie 1 ... 1.1 ... 1.1.1 ...") is the contents
    itself, kept whole as a note, not split into headings (the text prints them again later).
    """
    for a, b, kind, row in pieces:
        if (kind in ('heading', 'note', 'enacting_words', 'recital') and data.startswith(b'In ', a)
                and (lead := L.GERMAN_RECITAL.fullmatch(data[a:b].decode()))):
            formula = a + len(lead[0][:lead.start('form')].encode())
            yield a, _rstrip_end(data, a, formula), 'recital', None
            yield formula, b, 'enacting_words', None
            continue
        if kind not in ('heading', 'annex', 'note') or b-a < 18 or b'.' not in data[a:b]:
            yield a, b, kind, row
            continue
        spans, short = [], {}
        off = a
        toc = False
        for raw in data[a:b].split(b'\n'):
            line = raw.decode().rstrip()
            start = off
            off += len(raw)+1
            heads = _packed_heads(line)
            if heads and start in contents:
                heads, toc = [], True        # run-in contents entries: one contents row
            if heads:
                for pos, stop in zip(heads, heads[1:] + [len(line)]):
                    end = start + len(line[pos:stop].encode())
                    spans.append((start, _rstrip_end(data, start, end)))
                    start = end
            elif ((hit := _DIVISION.match(line)) and len(line) <= 130 and line[-1] not in '.,;:!?'
                  and not re.search(r'\d,\d+(?:\s+\d[\d ,]*)?$', line)):  # columns of amounts
                group = short.setdefault(hit[1].partition('.')[0], [])
                group.append((start, start + len(line.encode()), hit[1]))
        for group in short.values():
            if len({key for _, _, key in group}) >= 2:
                spans.extend((u, v) for u, v, _ in group)
        if toc and kind == 'heading':
            kind = 'note'
        cursor = a
        for start, end in sorted(spans):
            stop = _rstrip_end(data, cursor, start)
            if cursor < stop:
                yield cursor, stop, kind, row
            yield start, end, 'heading', None
            cursor = end
            while cursor < b and data[cursor] in b' \r\n\t':
                cursor += 1
        if cursor < b:
            yield cursor, b, kind, row


def _justel_pieces(pieces, A, offs, zn, qd, detached):
    prev = None
    for a, b, kd, row in pieces:
        if (kd == 'annex' and prev and prev[2] == 'heading' and b'voir image' in A[prev[0]:prev[1]]
                and b - a < 300 and b'\n' not in A[a:b] and _BYLINE.match(A[a:b].decode())
                and not qd[bisect.bisect_right(offs, prev[0]) - 1]
                and _image_boundary(A[prev[0]:prev[1]].decode())):
            # Keep the separate subscription with its attestation.
            prev[1] = b
            continue
        if kd == 'annex' and prev and prev[2] == 'annex' and A.startswith('Donné à . . .'.encode(), a):
            # A blank certificate belongs to its parent form, not a new
            # attachment. Keep the combined leaf for attestation detection.
            prev[1] = b
            continue
        if prev:
            yield from _break_host(*prev, A, offs, zn, qd, detached)
        prev = [a, b, kd, row]
    if prev:
        yield from _break_host(*prev, A, offs, zn, qd, detached)


def _break_host(a, b, kd, row, A, offs, zn, qd, detached):
    if ((b - a < 26 and kd != 'annex') or
            (kd == 'heading' and b'Annexe 1' not in A[a:b] and b'voir image' not in A[a:b]
             and b' NOTA' not in A[a:b])):
        yield a, b, kd, row
        return
    i = bisect.bisect_right(offs, a) - 1
    text = A[a:b].decode()
    circular = a in detached and row and row.get('key') == 'text'
    report = zn[i].startswith('rpt:')
    if not report and 'AVIS DU CONSEIL' in text:
        # Preamble and report can share a run without any article boundary.
        report = any(zn[bisect.bisect_right(offs, a + len(text[:m.start()].encode())) - 1].startswith('rpt:')
                     for m in _OPINION.finditer(text))
    cuts = list(_local_breaks(text, kd, report, qd[i], circular))
    if kd == 'signature' or any(role == 'signature' for _, role, _ in cuts):
        m = _POINTER.search(text) if 'voir image' in text else None
        if m and m.start() and not L._open_quote(text[:m.start()]):
            cuts.append((m.start(), 'annex', True))
    start = a
    for pos, role, detach in sorted(cuts):
        offset = a + len(text[:pos].encode())
        if offset >= b or not pos and row:
            continue
        if offset > start:
            stop = _rstrip_end(A, start, offset)
            if stop > start:
                yield start, stop, kd, row
        if detach:
            detached.add(offset)
        kd, start, row = role, offset, None
    yield start, b, kd, row


# the printed designation that opens an annex ("Annexe 1re", "ANNEXE II", "Bijlage 3", "Anlage 2")
_ANNEX_DESIG = re.compile(r"[ \t#*>]*(?:<a name=\"LNK\d+\"[^>]*>)?((?:Annexes?|ANNEXES?|Annex|ANNEX|Bijlagen?|BIJLAGEN?|Anlagen?|ANLAGEN?)"
                          r"(?:[ \t]*(?:\d{1,4}(?:ère|ème|er|re|e)?(?![0-9A-Za-zÀ-ÿ])|[IVXLC]{1,7}(?:er|ère|re)?(?![A-Za-z0-9])"
                          r"|unique(?![a-z])|UNIQUE(?![A-Z])))?)(?![\wÀ-ÿ])")
# an abbreviated annex label alone on its line, after a sign-off: "AN. 1. 2.", "An. 1.6bis."
_ANNEX_ABBR = re.compile(r"[ \t]*((?:AN|An)\.[ \t]?\d{1,2}(?:\.[ \t]?\d{1,2}){0,3}(?:bis|ter)?)\.?[ \t]*(?:\n|$)")
# a caption in capitals (three words or more) that opens prose: "CONDITIONS LEGALES D'ACCES A LA FONCTION Les ..."
_CAPS_LEAD = re.compile(r"[A-ZÀ-Ý][A-ZÀ-Ý'’-]*(?: [A-ZÀ-Ý'’-]+){2,} (?=[A-ZÀ-Ý][a-zà-ÿ])")


def _signoff_run(A, run) -> bool:
    """An open prose run that is a sign-off: a closing or dated line, then at least one more line."""
    text = A[run[0]:run[1]].decode("utf-8", "ignore")
    return run[2] is None and "\n" in text.strip() and bool(L.CLOSING.match(text))


def _signoff_head(A, run) -> bool:
    """The first line of a sign-off run is a sign-off line itself (a short place and date or
    formula line, or an execution formula), not prose that cites dates ("Les lois des 20 décembre
    2024, 25 mars 2025 et 30 juin 2025 fixent ...")."""
    first = A[run[0]:run[1]].split(b"\n", 1)[0].decode("utf-8", "ignore").strip()
    return len(first) <= 100 or bool(L.EXECUTION.match(first) or _DATED_LINE.fullmatch(first))


def _annex_caption(A, b0, b1):
    """The printed designation (lower case) of a piece that opens its line with an annex
    designation ("### ANNEXES.", "Annexe Commission paritaire ...", "Annexe 1re à l'arrêté ...",
    "Bijlage."), else None."""
    ls = A.rfind(b"\n", 0, b0) + 1
    if A[ls:b0].strip():
        return None
    m = _ANNEX_DESIG.match(A[b0:min(b1, b0 + 200)].decode("utf-8", "ignore"))
    return m.group(1).lower() if m else None


def _merge_captions(final, A, offs, qd):
    """An annex caption heading followed on its own line by the annex text ("Annexe II Pour la
    consultation du tableau, voir image", "Annexe 2. - Classes énergétiques La quantité ...") after
    the act's first article or signature: one annex node from the caption on (review ruling,
    18 Dec), which carries the printed label."""
    body = next((j for j, p in enumerate(final) if p[2] in ("provision", "signature")), None)
    if body is None:
        return
    j = len(final) - 2
    while j > body:
        a, b = final[j], final[j + 1]
        if (a[2] == "heading" and b[2] == "annex" and b"\n" not in A[a[1]:b[0]]
                and _annex_caption(A, a[0], a[1]) is not None):
            li = bisect.bisect_right(offs, a[0]) - 1
            if not (0 <= li < len(qd) and qd[li]):
                b[0] = a[0]
                del final[j]
        j -= 1


def _caption_annexes(final, A, offs, qd) -> set:
    """Indexes of heading pieces that are annex nodes (review ruling, 18 Dec): a caption that
    opens with an annex designation and introduces an attached document after the act's last
    article or its signature, outside quotation. The act's own numbering must not go on after
    it (the article after the caption is not the exact successor of the article before it)."""
    out = set()
    provs = [(j, L._lead_int(str(p[3].get("key"))) if p[3] else None)
             for j, p in enumerate(final) if p[2] == "provision"]
    body = None                           # index of the first provision or signature
    for j, p in enumerate(final):
        if p[2] in ("provision", "signature"):
            body = j
            break
    if body is None:
        return out
    last = None                           # label of the labelled sibling just before (as last_kind)
    for j, (b0, b1, kd, r) in enumerate(final):
        if kd == "annex":
            ls = A.rfind(b"\n", 0, b0) + 1
            lab = _ANNEX_DESIG.match(A[ls:min(b1, max(ls, b0) + 200)].decode("utf-8", "ignore"))
            last = lab.group(1).lower() if lab and lab.group(1).lower() != last else ""
            continue
        d = _annex_caption(A, b0, b1) if j > body and kd == "heading" else None
        if (d is None and j > body and kd == "heading" and final[j - 1][2] == "signature"
                and not A[final[j - 1][1]:b0].strip()):
            # "... Le Ministre de l'Emploi, F. VANDENBROUCKE Annexe Commission paritaire ...":
            # the agreement's caption on the sign-off's last line
            m = _ANNEX_DESIG.match(A[b0:min(b1, b0 + 200)].decode("utf-8", "ignore"))
            d = m.group(1).lower() if m else None
        if d is None:
            if kd not in ("heading", "note", "furniture", "editorial", "carried"):
                last = None
            continue
        li = bisect.bisect_right(offs, b0) - 1
        if 0 <= li < len(qd) and qd[li]:
            continue
        k = bisect.bisect_left(provs, (j,))
        before = provs[k - 1][1] if k else None
        after = provs[k][1] if k < len(provs) else None
        if before is not None and after is not None and after == before + 1:
            continue                      # "Annexe" as a division of the act's own articles
        k = j + 1                         # the next annex piece, past headings and notes
        while k < len(final) and final[k][2] in ("heading", "note", "furniture", "editorial", "carried"):
            k += 1
        nxt = final[k] if k < len(final) and final[k][2] == "annex" else None
        if nxt is not None:
            ls = A.rfind(b"\n", 0, nxt[0]) + 1
            lab = _ANNEX_DESIG.match(A[ls:min(nxt[1], max(ls, nxt[0]) + 200)].decode("utf-8", "ignore"))
            nxt = lab.group(1).lower() if lab else None
        if d == last or nxt == d:
            continue                      # a second caption of the same annex, or a caption whose
                                          # annex piece prints the same designation (on its line or
                                          # the caption's): that piece is the labelled annex node
        out.add(j)                        # carries its label (no duplicate labels)
        last = d
    return out


_ART_CAPTION =re.compile(r"[A-ZÀ-ÝÄÖÜ][^.,;:!?«»“”\"|()\[\]<>#*_=\d]{2,110}")
_CAPTION_PREV = re.compile(r"[.;!?)»”\"][ \t]*$")
_ROMAN_CAPS = re.compile(r"[IVXLC]{1,7}\.[ \t]+[A-ZÀ-ÝÄÖÜ][A-ZÀ-ÝÄÖÜ '’-]{2,100}")   # "II. BUREAU"
_SOVEREIGNS = {"ALBERT", "PHILIPPE", "FILIP", "BAUDOUIN", "BOUDEWIJN", "LEOPOLD", "LÉOPOLD", "ALBERT II"}
_STATUS_WORD = re.compile(r"(?i)(?:opgeheven|abrog[ée]e?s?|aufgehoben|vervallen|supprim[ée]e?s?|gestrichen|ingetrokken|retir[ée]e?s?)\b")
_IMAGE_NOTE = re.compile(r"voir image|zie beeld|siehe Bild|consultation du tableau|raadpleging van de tabel", re.I)


_ROMAN_OF = {n: r for n, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split(), 1)}


def _trailing_caption(lines, qd, zn, i0, e, i1, nxt):
    """Index of a caption line that ends the article lines [i0, e) and belongs to the next
    article (line i1): a short title of its own (at most 12 words, capital start, no sentence
    punctuation, figures or quotation marks) after a finished sentence, with only blank lines
    between it and the next article, which starts its line outside quotation."""
    k = e - 1
    if (k <= i0 + 1 or i1 >= len(lines) or nxt.get("col") or nxt.get("hcol")
            or any(x.startswith("quote:") for x in (nxt.get("scope") or []))
            or qd[k] or qd[i1] or not (zn[k] == zn[i0] == zn[i1]) or zn[k] == "tbl"
            or any(lines[x].strip() for x in range(e, i1))):
        return None
    t = lines[k].strip()
    if (t.isupper() or len(t.split()) == 1) and t.endswith(".") and not t.endswith(".."):
        t = t[:-1]                       # "MAATSCHAPPELIJKE ZETEL.", "Convocation.": a rubric's stop
    lettered = re.fullmatch(r"([B-H])\. [A-ZÀ-Ý][^.;:!?«»\"]{2,100}", t)
    if lettered and not any(re.search(r"(?:^|\s)%s\. [A-ZÀ-Ý]" % chr(ord(lettered[1]) - 1), lines[x])
                            for x in range(max(0, i0 - 300), k)):
        lettered = None                  # "B. Prépension à mi-temps à l'âge de 55 ans" after "A. ...":
                                         # the next lettered title, figures allowed
    if not lettered and len(t) < 200 and t[-1:] not in ".;:," and (dm := re.search(
            r"(?:^|\s)(?:CHAPITRE|HOOFDSTUK|KAPITEL|TITRE|TITEL) (?:[IVXLC]+|\d+)(?:er|re)?\.? [-–—] [A-ZÀ-Ý]", t)) \
            and not re.search(r"[.;:!?»”\"]", t[:dm.start()]):
        lettered = True                  # "Division II Actualisation ... CHAPITRE V. - Champ d'application"
                                         # (no sentence before the title on the line)
    roman = None if lettered else re.fullmatch(r"([IVXLC]{1,6})\. [-–—] [A-ZÀ-Ý][^.;:!?«»\"]{2,100}", t)
    if roman and (n := L.roman_int(roman[1])) > 1:
        prev = _ROMAN_OF.get(n - 1)
        if prev and any(re.search(r"(?:^|\s)%s\. [-–—] [A-ZÀ-Ý]" % prev, lines[x]) for x in range(max(0, i0 - 300), k)):
            lettered = roman             # "III. - Identification des clients" after "II. - ..."
    if (not (lettered or _ART_CAPTION.fullmatch(t) or _ROMAN_CAPS.fullmatch(t)) or len(t.split()) > (20 if lettered else 12)
            or t in _SOVEREIGNS
            or _IMAGE_NOTE.search(t) or _STATUS_WORD.match(t) or L.CLOSING.match(t) or L.FORMULA.search(t)
            or t.startswith(RECITAL) or L.heading(t) or _is_head_line(t)):
        return None
    p = next((x for x in range(k - 1, i0 - 1, -1) if lines[x].strip()), None)
    if p is None or qd[p] or not _CAPTION_PREV.search(lines[p]) or p == i0 and len(lines[i0].split()) < 5:
        return None                      # "Art. 5." then "Opgeheven": the article's own text
    return k


def _schedule_title(lines, qd, zn, i0, e):
    """First line of a title block in capitals (with a year line, if any) that ends the article
    lines [i0, e) when the act's numbering restarts after it: "BAREME DES HONORAIRES EN MATIERE
    REPRESSIVE" / "2011" / "SCHAAL DER HONORARIA IN STRAFZAKEN" before "CHAPITRE Ier." and
    "Article 1er." of the schedule. None when there is no such block."""
    k, first, caps = e - 1, None, False
    while k > i0:
        t = lines[k].strip()
        if not t:
            k -= 1
            continue
        if qd[k] or zn[k] != zn[i0] or len(t) > 150:
            break
        if re.fullmatch(r"(?:1[89]|20)\d\d", t):
            first = k
        elif (t.upper() == t and len(re.findall(r"[A-ZÀ-ÝÄÖÜ]{2,}", t)) >= 2 and not re.search(r"[\d|«»\"“”]", t)
              and not t.endswith((":", ",", ";")) and not _is_head_line(t) and not L.CLOSING.match(t)
              and t not in _SOVEREIGNS):
            first, caps = k, True
        else:
            break
        k -= 1
    if not caps or first is None or lines[first].strip()[:4].isdigit():
        return None
    return first


# a line of a sign-off: an office, a sovereign or a signer's name
_SIGNOFF_LINE = re.compile(
    r"(?i:minist|secr[ée]tai|staatssecretaris|staatssekret|\broi\b|koning|könig|pr[ée]sident|voorzitter|"
    r"gouverneur|bourgmestre|burgemeester|greffi|griffi|sceau|zegel|siegel|namens|\bau nom\b|gouvernement|regering|regierung|coll[èe]ge|kabinet|chancel|kanselier|"
    r"\bsecr[ée]tari|\bsigné|\bget\.|\bgez\.|\(s\.\)|\(sé\)|\(get\.\)|\(gez\.\))"
    r"|^[ \t]*(?:Pour l[ae'’]|Pour les|Voor (?:de|het)|Für (?:die|den|das)|Par l[ae'’]|Van |Von |Namens)\b"
    r"|\b[A-ZÀ-Ý]\.(?:[ -]?[A-ZÀ-Ý]\.)*\s*[A-ZÀ-Ý][A-ZÀ-Ý'’ -]{2,}"
    r"|^[ \t]*[A-ZÀ-Ý][A-ZÀ-Ý'’ .-]{1,40}[ \t]*$")
# a publication note, a reference or another act's recitals after a sign-off (not an attached document)
_SIGNOFF_NOTE = re.compile(
    r"[ \t#*>]*(?:\(\d+\)|\(\*+\)|\*|\[|_{3,}|-{3,}|Notes?\b|Nota\b|NOTES?\b|Documents?\b|Dokumente|Annales|Session|Compte rendu|"
    r"Stukken|Handelingen|Zitting|Gewone zitting|Buitengewone zitting|Parlement|Moniteur|Belgisch Staatsblad|Belgischen Staatsblatt|"
    r"Kamer|Chambre|Sénat|Senaat|Lois? |Loi-programme|Arrêtés? |Wet(?:ten)? |Wetboek|Programmawet|Koninklijke? besluit|Besluit van|"
    r"Décret |Decreet |Ordonnance |Ordonnantie |Fußnote|Sitzung|Ausführlicher|Gesetz|Königliche|Erlass|Dekret|"
    r"Références|Referenties|Verweisungen|AR/CIR|Wettelijke|Aufgrund|Vu |Gelet |Considérant|Overwegende|In Erwägung|"
    r"Rapport au|Verslag aan|Bericht an|Avis|Advies|Gutachten|Errat|Pour la consultation|Voor de raadpleging|Zur Einsicht|"
    r"Vote\b|Séance|Vergadering|Stemming|Discussion|Bespreking|Projet de loi|Wetsontwerp|Proposition de|Voorstel van|Texte adopté|Aangenomen tekst|Integraal verslag|Beknopt verslag)")
# an opinion's title or another act's first recital after a sign-off
_SIGNOFF_DOC = re.compile(r"[ \t]*(?:(?:Avis|Advies|Gutachten) (?:de la|du|des|de l['’]|van de|van het|der|des) [A-ZÀ-ÝÄÖÜ]"
                          r"|(?:Vu (?:la|le|les|l['’])|Gelet op|Aufgrund (?:de[rs]|von)) )")
# the attestation of an annex: "Vu pour être annexé à ...", "Gezien om gevoegd te worden ..."
_ANNEX_ATTEST = re.compile(r"[ \t]*(?:Vu pour être annexé|Gezien om (?:te worden )?gevoegd|Gesehen,? um\b)")


_DATED_LINE = re.compile(r"[A-ZÀ-Ý][\w'’ .-]{1,40}, (?:le |den |op |am )?\d{1,2}(?:er|\.)? [^\W\d_]{3,12}\.? \d{4}\.?")


def _closing_tail(final, A, detached, qd, offs):
    """The act's sign-off ("Bruxelles, le 26 septembre 2008." or "Donné à ..." after a blank line,
    then at most 11 short lines and no article) at the end of its last provision is a signature,
    when no signature follows that provision."""
    idx = max((i for i, p in enumerate(final) if p[2] == "provision"), default=None)
    if idx is None or any(p[2] == "signature" for p in final[idx + 1:]):
        return
    b0, b1, _, r = final[idx]
    if r is None or r.get("key") == "text" and not r.get("scope"):
        return                                # a text held whole (no article, no section) stays whole
    text = A[b0:b1].decode("utf-8", "ignore")
    for m in re.finditer(r"\n[ \t]*\n[ \t]*", text):
        st = m.end()
        nl = text.find("\n", st)
        line = text[st:nl if nl >= 0 else len(text)].strip()
        if not (_DATED_LINE.fullmatch(line) or L.EXECUTION.match(line)):
            continue
        tail = [x for x in text[st:].split("\n") if x.strip()]
        if len(text[st:].encode()) > 1500 or len(tail) > 12 or any(L.heading(x) for x in tail):
            continue
        li = bisect.bisect_right(offs, b0 + len(text[:st].encode())) - 1
        if (qd[li] or L._open_quote(text[:st])) and re.search(r"[»”]", text[st:]):
            return                            # the date is inside a quotation that closes after it
        cut = b0 + len(text[:st].encode())
        final[idx][1] = _rstrip_end(A, b0, cut)
        final.insert(idx + 1, [cut, b1, "signature", None])
        detached.add(cut)
        return


def _be_text(tid, k1, th, A, s, lg, J, work, expression, out, keys, info):
    """Children of a BE whole-act text, in byte order."""
    lines = s.split("\n")
    offs = _line_offsets(A)
    rows, zn, qd = L.segment_ex(s, lg if lg != "und" else "und", J["langs"])
    starts = [r["line"] - 1 for r in rows]
    first_articles = {r["line"] - 1 for r in rows if r["key"] == "1"}
    seq_start = {r["line"] - 1 for r in rows if any(x.startswith("seq:") for x in (r.get("scope") or []))}
    pieces = []                       # (start byte, end byte, kind, row or None)

    titles = _justel_titles(lines, starts, zn, qd)
    detached = set()  # headings following an outer closing quotation mark
    captions = set()  # caption lines detached from the end of the previous article
    attest = [k for k, x in enumerate(lines) if x[:12].lstrip()[:3] in ("Vu ", "Gez", "Ges")
              and not qd[k] and _ANNEX_ATTEST.match(x)]   # annex attestations

    def lead(i0, i1, run=None):
        """Lines i0..i1-1 outside any provision: head lines -> heading, prose runs -> one leaf.
        run: an open prose run (start, end) that the following prose lines extend."""
        skip = i0
        for i in range(i0, i1):
            if i < skip:
                continue
            if i in titles and titles[i] < i1:
                if run:
                    pieces.append(run)
                    run = None
                end = titles[i]
                pieces.append([offs[i], offs[end] + len(lines[end].rstrip(" \t").encode()), "heading", None])
                skip = end + 1
                continue
            ln = lines[i]
            if not ln.strip():
                continue
            b0, b1 = offs[i], offs[i] + len(ln.encode())
            formula = _FORM_DIV.search(ln) if starts and i < starts[0] and not qd[i] else None
            # The first article of the *act* may not be the first one in
            # the file: numbered opinions and signed decrees can precede it.
            intro = False
            if (not formula and i1 in first_articles and not qd[i] and not qd[i1]
                    and (':' in ln or 'suivante.' in ln)
                    and not any(x.strip() for x in lines[i+1:i1])):
                candidate = _FORM_DIV.search(ln) or _JOINED_DIV.search(ln)
                if candidate and L.DIV_TITLE.match(ln, candidate.end()):
                    formula = candidate
                    intro = bool(candidate.groupdict().get('intro'))
            if (not formula and starts and i < starts[0] and not qd[i] and ':' in ln
                    and not any(x.strip() for x in lines[i+1:starts[0]])):
                formula = _FORM_WORD.search(ln)
            if formula and not L._open_quote(ln[:formula.start()]):
                f = b0 + len(ln[:formula.start()].encode())
                h = b0 + len(ln[:formula.end()].encode())
                a = run[0] if run else b0
                rk = run[2] if run else None   # an attached document's run keeps its kind
                if intro:
                    role = rk
                    if zn[i].startswith("ann:") and (not i or zn[i] != zn[i - 1]):
                        if run:
                            pieces.append(run)
                            a = b0
                        role = "annex"
                    pieces.append([a, _rstrip_end(A, a, h), role, None])
                else:
                    dated = run and _dated_preamble(lines, offs, a, i)
                    if dated:
                        title, recital = dated
                        if title > a and A[a:title].strip():
                            pieces.append([a, _rstrip_end(A, a, title), rk, None])
                        detached.add(title)
                        pieces.append([title, _rstrip_end(A, title, recital), "heading", None])
                        a = recital
                    if a < f and A[a:f].strip():
                        pieces.append([a, _rstrip_end(A, a, f), rk if a == (run or [None])[0] else None, None])
                    pieces.append([f, _rstrip_end(A, f, h), "enacting_words", None])
                run = None
                pieces.extend(reversed(list(_division_pieces(A, h, b1))))
                continue
            if (run and not qd[i] and _AGENCY_RECORD.match(ln)
                    and L.CLOSING.match(A[run[0]:run[1]].decode())):
                pieces.append(run)
                run = None
            if not qd[i] and L.REPORT_CLOSING.match(ln):
                # A report to the King ends with its signature formula and the signers'
                # short lines; the decree's title, recitals and formula follow it.
                if run:
                    pieces.append(run)
                    run = None
                if (title := _DATED_TITLE.search(ln, 30)) is not None:
                    cut = b0 + len(ln[:title.start()].encode())   # "... J. X. 2 JUIN 1997. Arrêté royal ..."
                    pieces.append([b0, _rstrip_end(A, b0, cut), "signature", None])
                    pieces.append([cut, b1, "heading", None])
                    continue
                end, k = b1, i + 1
                while k < i1:
                    nx = lines[k]
                    if not nx.strip():
                        k += 1
                        continue
                    if (len(nx) >= 120 or qd[k] or _is_head_line(nx) or L.FORMULA.search(nx)
                            or _REPORT_AFTER.match(nx) or nx.rstrip().endswith((".", ";", ":"))
                            and not _SIGNER.match(nx)):
                        break
                    end, skip, k = offs[k] + len(nx.encode()), k + 1, k + 1
                pieces.append([b0, end, "signature", None])
                if k < i1 and not qd[k] and _DATED_TITLE.match(lines[k]):
                    t = lines[k].rstrip()        # the decree's dated title line; a first
                    r = _FIRST_RECITAL.search(t)  # recital on the same line opens the recitals
                    cut = offs[k] + len(t[:r.start()].encode()) if r else offs[k] + len(t.encode())
                    pieces.append([offs[k], _rstrip_end(A, offs[k], cut), "heading", None])
                    if r:
                        run = [cut, offs[k] + len(t.encode()), None, None]
                    skip = k + 1
                continue
            # A collective agreement can start on the last publication line.
            annex = ln.rfind(". Annexe ") + 2
            chapter = ln.rfind(" CHAPITRE Ier") + 1
            if (run and 1 < annex < chapter and not qd[i]
                    and ln.startswith(("CHAPITRE Ier. - ", "CHAPITRE Ier - "), chapter)
                    and L.CLOSING.match(A[run[0]:run[1]].decode())
                    and not L._open_quote(ln[:annex])):
                a = b0 + len(ln[:annex].encode())
                h = b0 + len(ln[:chapter].encode())
                pieces.append([run[0], a - 1, "signature", None])
                pieces.append([a, h - 1, "heading", None])
                pieces.append([h, b1, "heading", None])
                run = None
                continue
            nxt = next((k for k in range(i + 1, len(lines)) if lines[k].strip()), None)
            if (run and annex > 1 and chapter < annex and not qd[i] and nxt in seq_start
                    and re.match(r"Annexe [A-ZÀ-Ý]", ln[annex:])
                    and L.CLOSING.match(A[run[0]:run[1]].decode())
                    and not L._open_quote(ln[:annex])):
                a = b0 + len(ln[:annex].encode())   # "... 15 janvier 1969. Annexe Commission
                pieces.append([run[0], a - 1, "signature", None])  # paritaire ...", then the
                pieces.append([a, b1, "heading", None])            # annexed agreement's articles
                run = None
                continue
            if (run and not qd[i] and _signoff_run(A, run) and _signoff_head(A, run) and not L.CLOSING.match(ln)
                    and not _SIGNOFF_LINE.search(ln) and not _is_head_line(ln) and (
                        (x := bisect.bisect_right(attest, i)) < len(attest) and attest[x] < i1
                        and (not _SIGNOFF_NOTE.match(ln) or _IMAGE_NOTE.search(ln))
                        or len(ln) >= 25 and not _SIGNOFF_NOTE.match(ln)
                        and (offs[i1] if i1 < len(offs) else len(A)) - b0 >= 1000)):
                # an attached document printed right after the signers with no caption (a table:
                # "Numéro de la zone Zonenummer", ...; a schedule, a model, a letter), which its own
                # attestation may end ("Vu pour être annexé à l'arrêté ..."): the signature ends
                # with the signers; publication notes and another act's recitals stay where they are
                pieces.append(run)
                run = [b0, b1, "annex", None]
                continue
            if (run and not qd[i] and _SIGNOFF_DOC.match(ln) and _signoff_run(A, run)
                    and not L.CLOSING.match(ln) and (offs[i1] if i1 < len(offs) else len(A)) - b0 >= 1000):
                # another document after the signers (an opinion: "Avis de la Commission régionale
                # ...", or another act's recitals: "Vu l'arrêté ..."), 1 KB or more: its own run,
                # not text of the signature
                pieces.append(run)
                run = [b0, b1, None, None]
                continue
            if run and not qd[i] and not zn[i] and (
                    _ANNEX_ABBR.match(ln) and (run[2] == "annex" or _signoff_run(A, run))
                    or _CAPS_LEAD.match(ln) and len(ln) >= 300 and _signoff_run(A, run)):
                # the attached documents after a sign-off ("Fait à Bruxelles, le ...",
                # "Parties signataires ...: ..."): a caption in capitals that opens prose, or an
                # abbreviated annex label ("AN. 1. 2.", "An. 1.6bis."), starts an annex
                pieces.append(run)
                run = [b0, b1, "annex", None]
                continue
            opens = zn[i].startswith("ann:") and i and zn[i] != zn[i - 1] and not qd[i]
            if (not opens and zn[i].startswith("ann:") and not qd[i] and
                    (len(ln) < 200 and ANNEX_DASH_TITLE.match(ln) or
                     len(ln) >= 200 and L.numbered_annex(lines, i))):
                opens = True                 # the annex's own short title line
            sect = bool(L.SECT.match(ln.lstrip("#* "))) and len(ln) < 300 and not opens and not L.TOC.search(ln) and bool(qd[i])
            if zn[i].startswith("ann:") and not qd[i] and _DIV_MARK.match(ln.lstrip("#* ")):
                if para := _PARAGRAPH.search(ln):
                    if run:
                        pieces.append(run); run = None
                    pieces.append([b0, b0 + len(ln[:para.start()].encode()), "heading", None])
                    run = [b0 + len(ln[:para.end()].encode()), b1, "annex", None]
                    continue
            if (run and len(ln) < 200 and L.FORMULA.search(ln) and not qd[i] and
                    A[run[0]:run[0]+32].decode("utf8", "ignore").startswith(RECITAL)):
                pieces.append(run); run = None
                pieces.append([b0, b1, "enacting_words", None])
                continue
            if (opens and (ln.startswith('Bijlage ') and ' - Annexe ' in ln[:48] or
                           ln.startswith('Annexe ') and ' - Bijlage ' in ln[:48])
                    and (rec := _GERMAN_RECITAL.search(ln))):
                if run:
                    pieces.append(run)
                a = b0 + len(ln[:rec.start()].encode())
                pieces.append([b0, a - 1, 'heading', None])
                run = [a, b1, 'recital', None]
                continue
            if _is_head_line(ln) or opens or sect or i in captions:
                if run:                      # a heading, or the line opening an annex: its
                    pieces.append(run); run = None   # title, or the annex text on one line
                body = _caption_body(ln) if (opens or L.OPINION_TITLE.match(ln)) and len(ln) > 120 else None
                if body is not None:         # "Annexe 2. - Classes énergétiques La quantité ...",
                    cut = b0 + len(ln[:body].encode())   # "Avis 52.526/2 ... ' Le 6 décembre 2012, ..."
                    pieces.append([b0, _rstrip_end(A, b0, cut), "heading", None])
                    run = [cut, b1, None, None]
                    continue
                pieces.append([b0, b1, "annex" if opens and not _is_head_line(ln)
                               and b1 - b0 > ANNEX_TITLE_MAX else "heading", None])
            elif run:
                run[1] = b1
            else:
                run = [b0, b1, None, None]
        if run:
            pieces.append(run)

    if not rows:
        b = len(A.rstrip(b"\n"))
        single = _signed_single(lines, offs, qd, zn)
        sole = next(((k, m) for k in range(len(lines)) if not qd[k] and zn[k] == ""
                     for m in [SOLE_HEAD.match(lines[k])] if m), None) if not single else None
        if single:
            i, f, p, closing, annex, label = single
            closing = closing or b
            lead(0, i)
            if A[offs[i]:f].strip():
                pieces.append([offs[i], _rstrip_end(A, offs[i], f), None, None])
            role = "heading" if A.startswith(b"Modification du CHAPITRE ", f) else "enacting_words"
            pieces.append([f, _rstrip_end(A, f, p), role, None])
            pieces.append([p, _rstrip_end(A, p, closing), "provision",
                           {"key": "text", "label_raw": label, "suffix": 0,
                            "scope": [], "block_lang": lg, "lang": lg}])
            if closing < b:
                pieces.append([closing, _rstrip_end(A, closing, annex or b), "signature", None])
            if annex:
                pieces.append([annex, b, "annex", None])
        elif sole is not None:
            i, m = sole
            e = next((k for k in range(i + 1, len(lines)) if not qd[k] and (
                zn[k] != zn[i] or L.CLOSING.match(lines[k]))), len(lines))
            while e > i + 1 and (not lines[e - 1].strip() or _is_head_line(lines[e - 1])):
                e -= 1
            lead(0, i)
            pieces.append([offs[i], _rstrip_end(A, offs[i], offs[e - 1] + len(lines[e - 1].encode())),
                           "provision", {"key": "text", "label_raw": m.group("l"), "suffix": 0,
                                         "scope": [], "block_lang": lg, "lang": lg}])
            lead(e, len(lines))
        elif circular := _circular(lines, offs, A, zn, lg):
            pieces.extend(circular)
            detached.update(p[0] for p in circular)
        elif A.strip():
            # Even unnumbered instruments can have separately headed annexes.
            e = next((i for i in range(1, len(lines)) if zn[i].startswith("ann:") and not qd[i]
                      and zn[i] != zn[i - 1] and A[:offs[i]].strip()
                      and (_MD_DIV.match(lines[i]) or L.numbered_annex(lines, i))), None)
            stop = _rstrip_end(A, 0, offs[e]) if e is not None else b
            # A Markdown title and any immediately following rubrics introduce
            # the unnumbered text; they are not part of its operative span.
            # Retain a single text address in a title-only publication.
            titles_at, start = _opening_titles(lines, offs, stop)
            if start < stop:
                pieces.extend(titles_at)
            else:
                start = 0
            pieces.append([start, stop, "provision", {"key": "text", "label_raw": None, "suffix": 0,
                                                      "scope": [], "block_lang": lg, "lang": lg}])
            if e is not None:
                lead(e, len(lines))
    else:
        lead(0, starts[0])
        for j, r in enumerate(rows):
            i0 = starts[j]
            i1 = starts[j + 1] if j + 1 < len(rows) else len(lines)
            nh = rows[j + 1].get("hcol") if j + 1 < len(rows) else None
            # trailing division/heading lines belong to what follows, not to this article
            e = i1
            quoted = any(x.startswith("quote:") for x in (r.get("scope") or []))
            for k in range(i0 + 1, i1):
                if k in titles:
                    e = k
                    break
                if not qd[k] and r["block_lang"] == "de" and L.TRANSLATION.match(lines[k]):
                    e = k
                    break
                if (not qd[k] and _AGREEMENT_VERSION.match(lines[k]) and
                        next((t for t in reversed(lines[max(i0, k-4):k]) if t.strip()), "").startswith("Done in ")):
                    e = k
                    break
                if not qd[k] and L.REPORT_CLOSING.match(lines[k]):
                    e = k                    # "J'ai l'honneur d'être, Sire, ...": the report's signature
                    break
                if not qd[k] and (zn[k] != zn[i0] or L.CLOSING.match(lines[k])
                                  or _MD_RUBRIC.match(lines[k])
                                  or _PART_SCHEDULE.match(lines[k]) and _packed_heads(lines[k])):
                    e = k
                    break
            # The translated annex can begin on the same physical line as its
            # first article. Only a continuation in the same zone is operative.
            inline = nh is not None and e == i1 and (i0 == i1 or (
                zn[i1] == zn[i0] and not L.CLOSING.match(lines[i1][:nh])))
            while not inline and e > i0 + 1 and (not lines[e - 1].strip() or
                    ((_is_head_line(lines[e - 1]) or (quoted and L.SECT.match(lines[e - 1].lstrip("#* "))))
                     and (not qd[e - 1] or ((quoted or (i1 < len(lines) and qd[i1] == qd[e - 1]))
                                           and _heading_shaped(lines[e - 1]))))):
                e -= 1
            if (not inline and not quoted and j + 1 < len(rows) and rows[j + 1]["key"] == "1"
                    and not rows[j + 1].get("col") and str(r["key"]).isdigit() and int(r["key"]) > 1):
                k = _schedule_title(lines, qd, zn, i0, e)
                if k is not None:            # the title of a schedule whose numbering restarts
                    titles[k] = max(x for x in range(k, e) if lines[x].strip())
                    e = k
            if not inline and not quoted and j + 1 < len(rows):
                k = _trailing_caption(lines, qd, zn, i0, e, i1, rows[j + 1])
                if k is not None:            # the next article's caption, printed before it
                    e = k
                    captions.add(k)
            b0 = offs[i0]
            c0 = r.get("col", 0)
            hc = r.get("hcol")
            if c0:                           # "Abschnitt 2 - ... Art. 25 - ...": the division
                h0 = hc or 0                 # heading before a mid-line article is a heading
                h = lines[i0][h0:c0].rstrip()
                hb = b0 + len(lines[i0][:h0].encode()) + len(h.encode()) - len(h.lstrip().encode())
                if not j and h0 and lines[i0][:h0].strip():
                    # In a report the prose before the first comment heading is not
                    # an enacting formula: its kind is read like any other lead.
                    report = any(x.startswith("rpt:") for x in r.get("scope") or [])
                    pieces.append([b0, _rstrip_end(A, b0, hb), None if report else "enacting_words", None])
                if h.strip():
                    end = b0 + len(lines[i0][:h0].encode()) + len(h.encode())
                    if "\xa0" in lines[i0][h0 + len(h):c0]:   # "Le management\xa0\xa0Art. 4.": the
                        end = b0 + len(lines[i0][:c0].encode())   # separator stays with the heading
                    if opening := L.GERMAN_OPEN.match(h):
                        cut = hb + len(h[:opening.end()].encode())
                        pieces.append([hb, _rstrip_end(A, hb, cut), "heading", None])
                        hb = cut
                    if h.startswith("Chapitre ") and (sub := re.search(r" § \d+(?:er)?\. [-–] ", h)):
                        cut = hb + len(h[:sub.start()+1].encode())
                        pieces.append([hb, _rstrip_end(A, hb, cut), "heading", None])
                        hb = cut
                    if L._ALLOCATION.match(lines[i0], c0) and h.startswith(("CHAPITRE ", "HOOFDSTUK ")):
                        for title in L._BUDGET_DIV.finditer(h):
                            if title[2]:
                                cut = hb + len(h[:title.start()].encode())
                                pieces.append([hb, _rstrip_end(A, hb, cut), "heading", None])
                                hb = cut
                    pieces.append([hb, end, "heading", None])
                b0 += len(lines[i0][:c0].encode())

            def finish(b1, e):
                sibling = (j + 1 < len(rows) and rows[j + 1].get("scope") == r.get("scope")
                           and (inline or not A[b1:offs[i1]].strip()))
                following = (j + 1 < len(rows) and (inline or not A[b1:offs[i1]].strip())
                             and (sibling or quoted and not qd[i1]))
                title = _inline_division(A, lines, offs, i0, e, b0, b1, qd, following,
                                         following and quoted and not qd[i1])
                if title:
                    pieces.append([b0, _rstrip_end(A, b0, title), "provision", r])
                    for part in reversed(list(_division_pieces(A, title, b1))):
                        if not (quoted and sibling and qd[i0] == qd[i1]):
                            detached.add(part[0])
                        pieces.append(part)
                else:
                    pieces.append([b0, b1, "provision", r])

            if inline:                       # the next article starts inside line i1
                b1 = _rstrip_end(A, b0, offs[i1] + len(lines[i1][:nh].encode()))
                finish(b1, i1 + 1)
                continue
            b1 = _rstrip_end(A, b0, offs[e - 1] + len(lines[e - 1].encode()))
            if not quoted and A[max(b0, b1-4):b1] == b'</a>' and b1 > b0:
                a = A.rfind(b'<a name="LNK', b0, b1)
                if a > b0 and L._LINK_ANNEX.fullmatch(A[a:b1].decode()):
                    pieces.append([b0, _rstrip_end(A, b0, a), "provision", r])
                    pieces.append([a, b1, "heading", None])
                    lead(e, i1)
                    continue
            if zn[i0].startswith("ann:") and not quoted:
                e = _annex_end(A, lines, offs, i0, e, b0, b1, qd)
                b1 = _rstrip_end(A, b0, offs[e - 1] + len(lines[e - 1].encode()))
            transition = None
            if (zn[i0].startswith("rpt:") and i1 < len(lines) and zn[i1] == ""
                    and any(L.FORMULA.search(lines[k]) for k in range(e, i1 + 1))):
                transition = _report_transition(A, lines, offs, i0, e, b0, b1)
            elif (not zn[i0] and not quoted and not qd[i0] and i1 < len(lines) and not zn[i1] and not qd[i1]
                    and j + 1 < len(rows) and str(rows[j + 1]["key"]) == "1"
                    and any(not qd[k] and len(lines[k]) < 600 and L.FORMULA.search(lines[k]) for k in range(i0 + 1, e))
                    and any(lines[k].startswith(_ACT_RECITAL) and not qd[k] for k in range(i0 + 1, e))):
                # the act's own title, recitals and enacting formula after the last commented article
                # of an opinion (or the last article of an earlier act) printed before it, with its
                # first article next: they are not that article's text
                transition = _report_transition(A, lines, offs, i0, e, b0, b1)
            cut = _report_quote_end(lines, offs, r, i0, e, c0)
            if transition and (not cut or transition[1] <= cut[1]):
                k, a, kind = transition
                pieces.append([b0, _rstrip_end(A, b0, a), "provision", r])
                detached.add(a)
                if kind:
                    pieces.append([a, offs[k] + len(lines[k].encode()), kind, None])
                    k += 1
                lead(k, i1)
            elif cut:                        # a report quotes an article and resumes its prose
                k, b = cut
                pieces.append([b0, _rstrip_end(A, b0, b), "provision", r])
                rest = lines[k].encode()[b - offs[k]:].decode()
                rb = b + len(rest.encode()) - len(rest.lstrip().encode())
                lead(k + 1, i1, [rb, offs[k] + len(lines[k].encode()), None, None] if rest.strip() else None)
            else:
                finish(b1, e)
                lead(e, i1)
            if nh and lines[i1][:nh].strip():
                prefix = lines[i1][:nh].rstrip()
                kind = "heading" if L.ANNEX_START.match(prefix) or _is_head_line(prefix) else None
                end = offs[i1] + len(prefix.encode())
                # Keep the complete registration prefix with its host for
                # the common boundary pass, including a wrapped byline.
                a, b, host, _ = pieces[-1]
                if (host in (None, "signature") and L.REGISTERED.search(lines[i1])
                        and not A[b:offs[i1]].strip() and L.CLOSING.match(A[a:b].decode())):
                    pieces[-1][1] = end
                else:
                    pieces.append([offs[i1], end, kind, None])
    excerpt = None
    if _EXCERPT.match(s) and pieces:
        a, b, kind, r = pieces[-1]
        if kind == 'provision':
            tail = A[a:b].decode()
            disposition = next(reversed(list(_DISPOSITION.finditer(tail))), None)
            if disposition and tail[:disposition.start()].strip():
                excerpt = a + len(tail[:disposition.start()].encode())
                pieces[-1][1] = _rstrip_end(A, a, excerpt)
                detached.add(excerpt)
                sign = _PRONOUNCED.search(tail, disposition.end())
                z = a + len(tail[:sign.start()].encode()) if sign else b
                pieces.append([excerpt, _rstrip_end(A, excerpt, z), 'note', None])
                if sign:
                    pieces.append([z, b, 'signature', None])
                    detached.add(z)
    for p in pieces:
        if p[2] is None:
            p[2] = _lead_kind(A[p[0]:p[1]].decode())
            if p[2] == "note" and zn[bisect.bisect_right(offs, p[0]) - 1].startswith("ann:"):
                p[2] = "annex"
    # A Justel publication can join another document to a signature
    # line or to the preceding text. Use only confirmed attachments;
    # don't infer new article labels from shared boundary suggestions.
    from compiler.frontends.common.boundaries import partition, split_points
    runs = []
    for b0, b1, kd, r in _justel_pieces(pieces, A, offs, zn, qd, detached):
        if ((kd == 'signature' or kd == 'provision' and b'\n' in A[b0:b1])
                and (b0 in detached and kd == "signature" or not qd[bisect.bisect_right(offs, b0) - 1])):
            text = A[b0:b1].decode()
            pts = split_points(text, country='BE', host=kd)
            if (not pts and kd == 'signature' and b0 in detached and 'Liste de contrôle' in text
                    and 'Le Premier Ministre, ' in text):
                # The signed circular has publisher notes interposed. Limit
                # shared attachment detection to a separate, unquoted line.
                for line in text.splitlines():
                    if 'Liste de contrôle' not in line or L._open_quote(line) or 'comme suit :' in line:
                        continue
                    check = split_points(line, country='BE', host=kd)
                    if len(check) == 1 and check[0].kind == 'annex':
                        cut = b0 + len(text[:text.index(line)].encode()) + check[0].offset
                        runs.append([b0, _rstrip_end(A, b0, cut), 'signature', None])
                        detached.add(cut)
                        b0, kd = cut, 'annex'
                        break
            if pts and all(p.kind == 'annex' and not qd[bisect.bisect_right(offs, b0 + p.offset) - 1]
                           for p in pts):
                for u, v, role in partition(text, pts, kd):
                    runs.append([b0 + u, _rstrip_end(A, b0 + u, b0 + v), role, r if not u else None])
                    if u:
                        detached.add(b0 + u)
                continue
        runs.append([b0, b1, kd, r])
    # Recheck only the run immediately before a confirmed attachment or
    # byline. The first pass cannot assume where the attachment starts.
    pieces = []
    for a, b, kind, row in runs:
        if kind in ('annex', 'signature') and pieces and pieces[-1][2] == 'provision':
            u, v, _, _ = pieces[-1]
            end = b if kind == 'signature' else v
            if b' le ' in A[max(u, v-300):v] and not qd[bisect.bisect_right(offs, u) - 1]:
                body = A[u:end].decode()
                for pos, _, _ in _signed_end(body, False):
                    start = u + len(body[:pos].encode())
                    if start >= v or (kind == "signature" and b"\n" in A[start:v]):
                        break
                    pieces[-1][1] = _rstrip_end(A, u, start)
                    detached.add(start)
                    if kind == 'signature':
                        a = start
                    else:
                        pieces.append([start, v, 'signature', None])
        pieces.append([a, b, kind, row])
    nodes = []
    # text inside a quotation (an inserted or replaced part) is a child of the enacted
    # article that quotes it, never its sibling
    top = None                        # (node key, ord) of the last enacted article
    o_top = m_in = 0
    last_kind = {}                    # parent -> (kind, label) of its last labelled sibling
    from .rubrics import subdivide
    contents = frozenset(offs[i] for i in range(min(len(lines), len(offs), len(zn))) if zn[i] == "tbl")
    final = [list(x) for x in subdivide(_divisions(pieces, A, contents), A, lines, offs, qd, zn, lg,
                                        bool(_EXCERPT.match(s)))]
    _closing_tail(final, A, detached, qd, offs)
    _merge_captions(final, A, offs, qd)
    captions_annex = _caption_annexes(final, A, offs, qd)
    for j, (b0, b1, kd, r) in enumerate(final):
        if j in captions_annex:
            kd = "annex"                  # review ruling: the caption of an attached document
        li = bisect.bisect_right(offs, b0) - 1
        inq = bool(qd[li]) if 0 <= li < len(qd) else False
        if inq and kd == "provision" and r and b0 > offs[li] and not any(
                str(x).startswith("quote:") for x in (r.get("scope") or [])):
            inq = False                   # "... Verwendungszwecke. » Art. 2 - Vorliegender Erlass ...": an
                                          # article the segmenter read outside the quotation closed before it
        if top is not None and inq and b0 not in detached:
            m_in += 1
            par, o = top[0], m_in
            k = keys.node_key(tid, [1, top[1], m_in])
        else:
            o_top += 1
            par, o = k1, o_top
            k = keys.node_key(tid, [1, o_top])
            top, m_in = ((k, o_top) if kd == "provision" else None), 0
        if kd != "provision":
            n = _node(tid, k, par, o, kd, [[th, b0, b1, None]], basis="rule")
            ls = A.rfind(b"\n", 0, b0) + 1    # an annex body can follow its caption on one line
            head = A[b0 if j in captions_annex else ls:min(b1, max(ls, b0) + 200)].decode("utf-8", "ignore")
            if kd == "annex" and (lab := _ANNEX_DESIG.match(head) or _ANNEX_ABBR.match(head)) \
                    and last_kind.get(par) != ("annex", lab.group(1).lower()):   # a second piece of one annex
                n["label_raw"], n["label_source"] = lab.group(1), "text"   # "Annexe 1re", "Bijlage II"
            if kd == "note":
                n["ext"] = {"note": "published_disposition" if b0 == excerpt else "text_outside_articles"}
            if kd not in ("note", "editorial", "furniture", "carried", "heading"):
                last_kind[par] = (kd, (n.get("label_raw") or "").lower())
            nodes.append(n)
            continue
        body = A[b0:b1].decode()
        st = C.text_state(body.split("\n", 1)[1] if "\n" in body else "")
        n = _node(tid, k, par, o, "provision", [[th, b0, b1, None]], basis="rule", state=STATE[st]
                  if st != "empty" else "text")
        raw = r.get("label_raw")
        nl = A.find(b"\n", b0, b1)
        head = A[b0:b1 if nl < 0 else nl]
        printed = L.printed_anchor(head.decode()) if r.get("how") == "anchor" else None
        markup = L.ANCHOR.match(head.decode()) if r.get("how") == "anchor" and not printed else None
        if printed and raw == printed["label_raw"] or markup and raw == markup['n']:
            n["label_raw"], n["label_source"] = raw, "publisher_markup"
        elif raw and raw.encode() in head:     # head-local witness only
            n["label_raw"], n["label_source"] = raw, "text"
        else:
            n["label_source"] = "counted"
            info["counted"] += 1
        key = r["key"] + ("~%d" % r["suffix"] if r.get("suffix") else "")
        if r.get("suffix"):
            info["suffixes"] += 1
        part = "/".join(list(r.get("scope") or []) + [key])
        blk = r.get("block_lang") or lg
        ext = {"label_key": key, "label_from": r.get("how", "text")}
        if r.get("scope"):
            ext["scope"] = list(r["scope"])
        if blk != lg:
            ext["block_lang"] = blk
        if r.get("lang") not in (None, lg, "und"):
            n["lang"] = C.G.tag(r["lang"])
        if st == "repealed":
            ext["text_state"] = st
        n["ext"] = ext
        _pk(out, expression, blk, work, (blk + ":" if blk != lg else "") + part, J["prefix"], n)
        info["provisions"] += 1
        last_kind[par] = ("provision", (n.get("label_raw") or "").lower())
        nodes.append(n)
    # an enacted article holding quoted pieces: its own words precede them, so its segment is
    # the lead_in and its extent (the hull of lead_in and children) holds the quoted bytes
    holders = {n["parent_key"] for n in nodes if n["parent_key"] != k1}
    for n in nodes:
        if n["node_key"] in holders:
            n["segments"] = [[t, a, b, "lead_in"] for t, a, b, _ in n["segments"]]
    return nodes
