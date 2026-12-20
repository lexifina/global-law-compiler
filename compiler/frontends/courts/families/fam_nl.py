"""Netherlands, Rechtspraak open data (CRvB, RvS). Structure: the printed section headings on a line of
their own (Procesverloop, Overwegingen/Motivering/Beoordeling, Beslissing), optionally numbered "1." or "I.";
the closing formula opens the signature. Everything before the first heading (court, number, date, parties)
is the header. A heading word inside prose is never a heading. Citations: every match is a candidate
(resolution ambiguous, holdings unchecked); the RDF block is never text."""
import re
from .jx import Rule, segment
from ...common.furniture import trailing_for
from ...common.span_close import close_span
LID = r"(?:eerste|tweede|derde|vierde|vijfde|zesde|zevende|achtste|negende|tiende|\d{1,2}e)"
# a paragraph number is read to its printed end (lid 150, lid 14b, lid 3.1): never cut inside the token
LIDNUM = r"\d{1,3}(?:\.\d{1,3})*[a-z]?(?![^\W_])"
SUB = (r"(?:,?\s(?:" + LID + r"\slid|lid\s" + LIDNUM + r")|,?\s(?:aanhef\sen\s)?(?:onder|sub)\s(?:[a-z]|\d{1,2})\b"
       r"|,?\s(?:onderdeel|aanhef)\s?[a-z\d]?\b)*")
# printed titles of several words, or one long word, tried before the single capital token (FLAG-20242):
# "van de Algemene wet bestuursrecht" is cited whole, never clipped after "Algemene"
TITLES = sorted([
    "Algemene wet bestuursrecht", "Algemene wet inzake rijksbelastingen", "Algemene wet gelijke behandeling",
    "Algemene Ouderdomswet", "Algemene Kinderbijslagwet", "Algemene nabestaandenwet", "Algemene Bijstandswet",
    "Burgerlijk Wetboek", "Wetboek van Strafrecht", "Wetboek van Strafvordering",
    "Wetboek van Burgerlijke Rechtsvordering", "Vreemdelingenwet 2000", "Vreemdelingenbesluit 2000",
    "Voorschrift Vreemdelingen 2000", "Participatiewet", "Werkloosheidswet", "Wegenverkeerswet 1994",
    "Wet werk en bijstand", "Wet werk en inkomen naar arbeidsvermogen", "Wet maatschappelijke ondersteuning 2015",
    "Wet maatschappelijke ondersteuning", "Wet ruimtelijke ordening", "Wet op de ruimtelijke ordening",
    "Wet algemene bepalingen omgevingsrecht", "Wet openbaarheid van bestuur", "Wet open overheid",
    "Wet op de rechterlijke organisatie", "Wet arbeid vreemdelingen", "Wet inkomstenbelasting 2001",
    "Wet op de omzetbelasting 1968", "Wet op de arbeidsongeschiktheidsverzekering",
    "Wet structuur uitvoeringsorganisatie werk en inkomen", "Wet langdurige zorg", "Wet kinderopvang",
    "Wet basisregistratie personen", "Wet natuurbescherming", "Wet bodembescherming", "Wet geluidhinder",
    "Wet milieubeheer", "Wet bescherming persoonsgegevens", "Wet waardering onroerende zaken",
], key=len, reverse=True)
# one or two white-space characters between title words (line breaks in the published text, FLAG-20242)
TITLE = r"(?:" + "|".join(t.replace(" ", r"\s{1,2}") for t in TITLES) + r")(?![^\W_])"
OF = (r"(?:,?\s(?:van\s(?:de|het|die)\s)?(?:" + TITLE + r"|[A-Z][A-Za-z\-]{1,12}\b(?:\s\d{4})?"
      r"|(?:wet|verordening|besluit|regeling|richtlijn|verdrag)\b))?")
# number with a lower-case suffix (8:69a) or a capital suffix printed against it (23A, 1F), whole token only;
# the same capital suffix closes the second part of a compound number (2:33A, FLAG-20229), never a word (2:33Algemene)
# a lower-case suffix is a whole token: a Latin ordinal (10bis, 95ter, 250ter) or one or two letters (8:69a);
# dotted parts (1A.1.7, 3.1) belong to the number, which never stops inside its digits (FLAG-20246, FLAG-20262);
# a capital word glued to the number stays outside it (2:33Algemene)
UP = r"[A-Z]{1,2}(?![^\W\d_])"
LOW = r"(?:bis|ter|quater|quinquies|sexies|septies|octies|novies|decies|[a-z]{1,2})(?![^\W\d_])"
NUM = r"\d{1,4}(?:" + UP + r"|" + LOW + r")?(?:[:.]\d{1,4}(?:" + UP + r"|" + LOW + r")?)*(?!\d)"
leg = re.compile(r"\b(?:[Aa]rtikel(?:en)?|[Aa]rt\.)\s?" + NUM + SUB
                 + r"(?:(?:,|\sen|\stot\sen\smet)\s" + NUM + SUB + r")*" + OF)
case = re.compile(r"\bLJN\s?[A-Z]{2}\d{4}\b"
                  r"|\b(?:19|20)\d{8}/\d{1,2}(?:/[A-Z]\d{0,2})?\b"
                  r"|\b\d{2}/\d{1,6}\s(?:[A-Z]{2,6}\d{0,2})(?:-[A-Z]{2,6})?\b"
                  r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]+")
# a heading line: optional number "1." / "I." then the heading word alone on its line (V4 controls, 16 Dec)
L = r"^[ \t\u00a0]*(?:(?:\d{1,2}|[IVX]{1,4})\.?[ \t\u00a0]+)?"
T = r"[ \t\u00a0:.]*$"
# FX14: an oral decision's record (proces-verbaal) closes with "Waarvan proces-verbaal." before its signing lines
_SIGN = r"^[ \t\xa0]*(?:Aldus vastgesteld|Aldus gegeven door|Deze uitspraak is gedaan door|Waarvan proces-verbaal)\b"
rules = [
    Rule("procedure", L + r"(?:Procesverloop|PROCESVERLOOP|Het procesverloop"
                          r"|ONTSTAAN EN LOOP VAN (?:HET GEDING|DE GEDINGEN))" + T, "first"),
    Rule("reasoning", L + r"(?:Overwegingen|OVERWEGINGEN|Motivering|MOTIVERING|Beoordeling|BEOORDELING)" + T, "first"),
    Rule("reasoning", L + r"(?:GRONDEN|MOTIVERING) VAN DE BESLISSING" + T, "first"),
    Rule("operative", L + r"(?:Beslissing|BESLISSING)" + T, "last", after=0.3),
    # In short orders followed by long reasons the ruling can precede the 30% cut.
    Rule("operative", L + r"(?:Beslissing|BESLISSING)" + T +
         r"(?=\s+De\s+(?:(?:voorzieningenrechter\s+van\s+de\s+)?Centrale\s+Raad\s+van\s+Beroep|Raad):?\s+"
         r"(?:Het hoger beroep van appellante\s+)?(?:[-–•]\s+)?"
         r"(?:bevestigt|vernietigt|veroordeelt|verklaart\s+het\s+(?:verzet|(?:hoger\s+)?beroep|verzoek)\b"
         r"[^.;:]{0,160}?\s(?:(?:on)?gegrond|niet[-‑]ontvankelijk)|wijst\s+het\s+verzoek\b[^.;:]{0,160}?\saf|"
         r"neemt\s+het\s+herhaalde\s+verzoek\b[^.;:]{0,160}?\sniet\s+in\s+behandeling)\b)",
         "last", unless=("operative",)),
    Rule("reasoning", r"\bZij is gebaseerd op de volgende overwegingen[.:]", "last"),
    Rule("signature", _SIGN, "last", after=0.6),
    # FX14: short decisions without a closing formula end with the signers' "w.g." lines
    Rule("signature", r"^[ \t\xa0]*w\.g\.[ \t\xa0]+\S", "first", after=0.6, unless=("signature",)),
]

# Rechtspraak appends statutory extracts to the signed judgment. A register
# number sometimes shares their first line; separate this as furniture.
_APPENDIX = re.compile(r"[ \t\xa0]*(?:\d+(?:-\d+)*\.[ \t\xa0]+)?"
                       r"(?P<title>(?:BIJLAGE|Bijlage)(?: (?P<num>[IVX]+|\d{1,3})"
                       r"(?:[ \t\xa0]*[:–-] [^\n]+)?|: [^\n]+| [-|–] [^\n]+| bij [^\n]+:)?)[ \t\xa0]*$", re.M)
_ART = re.compile(r"^[ \t\xa0]*(?:Artikel|ARTIKEL)[ \t\xa0]+\d+[a-z]?(?:[.:]\d+[a-z]?)*[ \t\xa0]*$", re.M)


# FX11 (V38 class A): CRvB decisions print a French or German rendering of the decision after the Dutch signature:
# its heading ("III. DECISION", "III. DeCISION", "III. ENTSCHEID") opens an annex (the translation) whose own signing
# line ("Par conséquent, décidée par ...", "Also gegeven von ...") is a signature, never text of the Dutch signature.
_TRANSLATED = re.compile(r"^[ \t\xa0]*(?:[IVX]{1,4}\.[ \t\xa0]+)?(?i:d[ée]cision|entscheid(?:ung)?)[ \t\xa0:.]*$", re.M)
_TRANSLATED_SIGN = re.compile(r"^[ \t\xa0]*(?:Par conséquent,? (?:décidée?|rendue?)|Ainsi (?:décidé|rendu|prononcé)"
                              r"|Also gegeben?|Also gegeven|So (?:entschieden|beschlossen))\b", re.M)
# FX11 (V38 class B): an annex title longer than the forms of _APPENDIX ("BIJLAGE Wettelijk kader") or one the closer
# did not take as a heading ("BIJLAGE 1 - Wettelijk kader:") opens the annex; the caption after it (the quoted
# act's name) is annex text.
_APPENDIX_LOOSE = re.compile(r"^[ \t\xa0]*(?:\d+(?:-\d+)*\.[ \t\xa0]+)?(?P<title>(?:BIJLAGE|Bijlage)"
                             r"(?:[ \t\xa0]+(?P<num>[IVX]+|\d{1,3})(?!\w))?"
                             r"(?:[ \t\xa0]*[-:–|][^\n]{0,200}|[ \t\xa0]+[A-Z][^\n]{0,200})?)[ \t\xa0]*$", re.M)


def _translation(text, nodes):
    """Open the translated decision printed after the last signature (V38 class A)."""
    if not nodes or nodes[-1]["kind"] != "signature":
        return
    sig = nodes[-1]
    m = _TRANSLATED.search(text, sig["start"], sig["end"])
    if not m:
        return
    s = m.start() + len(m[0]) - len(m[0].lstrip(" \t\xa0"))
    title = m[0].strip()
    end = sig["end"]
    nodes[-1] = dict(sig, end=s)
    w = _TRANSLATED_SIGN.search(text, m.end(), end)
    if w:
        nodes.append(dict(kind="annex", start=s, end=w.start(), marker=title))
        nodes.append(dict(kind="signature", start=w.start(), end=end, marker=""))
    else:
        nodes.append(dict(kind="annex", start=s, end=end, marker=title))


def terminal_order(text, nodes):
    appendices(text, nodes)
    if not any(n["kind"] == "annex" for n in nodes):
        _translation(text, nodes)


def appendices(text, nodes):
    if not re.search(r'\b(?:BIJLAGE|Bijlage|Artikel|ARTIKEL)\b', text):
        return
    sign = list(re.finditer(_SIGN, text, re.M))
    if not sign:
        return
    a = sign[-1].start()
    tail = text[a:].encode()
    # The colon ending a long introductory title is normally excluded from
    # headings; here a full-line match after signature permits that form.
    cut, reason = close_span(tail, 0, len(tail), headings=(_APPENDIX, _ART), heading_max=300,
                             trailing=trailing_for('nl') + ('Bijlage bij', 'Bijlage:'), strip_md=True)
    if reason not in ('heading', 'trailing'):
        return
    first = a + len(tail[:cut].decode())
    first = first + len(text[first:]) - len(text[first:].lstrip())
    line = text[first:].split('\n', 1)[0]
    m = _APPENDIX.fullmatch(line)
    if not m:
        # FX11: a BIJLAGE title line between the signature and the cut opens the annex there
        back = [x for x in _APPENDIX_LOOSE.finditer(text, a, first) if x.start() > a]
        if back:
            first = back[0].start()
            first = first + len(text[first:]) - len(text[first:].lstrip())
            line = text[first:].split('\n', 1)[0]
            m = _APPENDIX_LOOSE.fullmatch(line)
    if not m and not _ART.fullmatch(line):
        return
    # The length checks for Beslissing and signature concern the judgment,
    # not the size of the legislation reproduced after it.
    prefix = segment(text[:first], rules)
    if not prefix or prefix[-1]['kind'] != 'signature' or prefix[-1]['start'] != a:
        return
    if m and m.start('title'):
        prefix.append(dict(kind='furniture', start=first, end=first + m.start('title'), marker=''))
        first += m.start('title')
    titles = [(first, m['title'] if m else '')]
    if m and m['num']:
        for x in _APPENDIX_LOOSE.finditer(text, first + len(line)):
            if x['num'] and x['num'].isdigit() == m['num'].isdigit() and len(x['title']) <= 300:
                titles.append((x.start('title'), x['title']))
    for i, (s, title) in enumerate(titles):
        e = titles[i + 1][0] if i + 1 < len(titles) else len(text)
        prefix.append(dict(kind='annex', start=s, end=e, marker=title))
    nodes[:] = prefix


FAM = {"name": "NL", "courts": ["nl-crvb", "nl-rvs"], "rules": rules, "leg": leg, "case": case,
       "terminal_order": terminal_order, "annex_articles": _ART}
