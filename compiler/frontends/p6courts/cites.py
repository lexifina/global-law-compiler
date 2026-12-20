"""Citation patterns per court (copied from prototypes/server/jud/ext/fam_fr.py, fam_pl.py, fam_de.py;
nl written here). find(court, text) -> [(start, end, role, kind, cited_as)] character offsets, no overlaps."""
import re

from compiler.frontends.common import latin_ordinals as _LATIN

# France
# list joiners also across no-break and narrow no-break spaces (FLAG-40150)
_SP = "[ \u00a0\u202f]"
# "L . 112-3" (print space before the dot) and "P.3.3.2" (P. only before a dotted digit chain), FLAG-40215
_FR_P = r"(?:(?:L(?:[ \u00a0\u202f]?\.)?|R\.?|D\.?|A\.?|LO\.?|(?-i:P)\.(?=\d+(?:\.\d+)+|\d+\s+du\s+présent\s+règlement))\s?\*?\s?)?"
# inserted-article suffixes, bis..vicies, longest form first (FLAG-40174); French only:
# in German and Dutch text "bis" is a range word. The printed spelling is kept (no canonical()).
_FR_LAT = _LATIN.SUFFIX
_FR_SUF = r"(?-i:[A-Z]{1,2}|[a-z])(?![^\W\d_])"   # letter suffix 29K, 8-a; ends at a word boundary
# 1er, 1erbis (an ordinal joined to an inserted-article suffix, FLAG-40185), 29K
_FR_N = (r"\d+(?:(?:(?<=(?<!\d)1)[ \u00a0\u202f]?\n?[ \t]*)?(?:er|ère)(?:(?![^\W\d_])|(?=" + _FR_LAT + r"))|" + _FR_SUF + r")?"
         r"(?:[\-\.\u2010\u2011](?:\d+(?:" + _FR_SUF + r")?|(?:(?-i:[IVX]+|[A-Z]|[a-z])|" + _FR_LAT + r")(?![^\W\d_]))|\u2013\d+(?:" + _FR_SUF + r")?)*"   # hyphen, U+2010/U+2011; an en dash only before a digit (FLAG-40196)
         r"(?:\s?" + _FR_LAT + r"(?![^\W\d_])(?:\s(?!(?-i:ET|OU)(?![^\W\d_]))(?-i:[A-Z]{1,2})(?![^\W\d_])(?:[\-.]\d+(?![^\W\d_]))*)?)?"   # 1649 septies F, 266 sexies I-6
         # never a shorter neighbour (FLAG-40185): no digit continuation or slash number may follow,
         # also where backtracking dropped a spaced suffix ("1er bis/2" is not "1er"); a glued word
         # ("175dudit") still ends the number
         r"(?!\d|[\-.\u2010\u2011\u2013]\d|(?:er|ère)?\s?(?:" + _FR_LAT + r")?/\d)")
# list joiners as printed (FLAG-40205): spaces around a comma in any number, "et"/"à" after any white space,
# "135et 137"; a comma glued to the next number ("821,890") only when that number is followed by a further
# joiner or by the end of the sentence, so "5,25 %", "5,2024 euros" and "15,1a déclaration" stay outside the list. "articles38" is glued.
# "ou" joins alternatives and a comma may precede "et"/"ou" ("ARTICLES 1134, ET 1156", FLAG-40217); an ordinal
# qualifier between members is part of the list ("articles 11, 3e alinéa, et 12bis", FLAG-40219); a glued comma
# also before a suffixed number ("105,105bis,109, et 127", FLAG-40221)
_FR_J = (r"(?:\s*,?\s+(?:et|ou|à)\s+"
         r"|\s*,\s*(?:\d+(?:e|er|ère|ème|ième|eme)|premier|première|deuxième|troisième|dernier|dernière)\s+(?:alinéas?|al\.|phrases?|tirets?)\s*,\s*(?:et|ou)\s+"
         r"|\s*,\s+|\s+,\s*|,(?=\d+(?:" + _FR_LAT + r"(?![^\W\d_])|" + _FR_SUF + r")?(?:\s*,|\s*(?:et|ou)\s|\s+à\s|\s*[;)]|\.(?!\d)|\s*$))|(?<=\d)et\s+)")
# a list member is never a quantity: "ou 25 %", "ou 3 ans", "et 3 000 euros"
_FR_QTY = r"(?!\s*(?:%|‰|€)|\s(?:euros?|francs?|ans?|années?|mois|jours?|semaines?|heures?|fois)(?![^\W\d_])|(?<=\d)\s\d{3}(?!\d))"
FR_ART = (r"(?:articles?|art\.)(?:\s+|(?<=s)(?=\d))" + _FR_P + _FR_N +
          r"(?:" + _FR_J + r"(?!\d+(?:e|er|ère|ème|ième|eme)\s*(?:alin|al\.|paragraphe|§|phrase|tiret))" + _FR_P.replace("LO\\.?|", "") + _FR_N + r"(?!\d|[^\W\d_](?![^\W\d_]))" + _FR_QTY +
          r"(?:\s+(?:alinéas?|al\.)\s?\d+(?!\w))?)*")   # ", 2e alinéa" is not a member; "486 alinéa 2" is one
FR_SRC = r"(?:\s+(?:du|de la|de l.|des)\s+(?:code[ \u00a0\u202f][a-zéèêàçôûî ,\u00a0\u202f\x27’\-]{3,70}?(?=[,;.)\n]| et | ou | qui | que | devenu | ni | dans | en | ne | est | sont | a | ainsi| se | s'| s’|$)|(?:loi|décret|ordonnance)(?:\s+organique)?\s+(?:n°\s?[\d\-]+\s+)?du\s+\d{1,2}(?:er)?\s+\w+\s+\d{4}|Constitution|convention [a-zéèê ]{3,60}?(?=[,;.)\n])|règlement \(?(?:CE|UE)\)?\s+n°\s?[\d/]+|directive \d+/\d+/\w+))?"
FR_LEG = re.compile(FR_ART + FR_SRC + r"|(?:loi|décret|ordonnance)(?:\s+organique)?\s+n°\s?\d{2,4}-\d+(?:\s+du\s+\d{1,2}(?:er)?\s+\w+\s+\d{4})?", re.I)
FR_CASE = re.compile(
    r"\b(?:pourvoi\s+)?n°\s?\d{2}-\d{2}\.\d{3}\b"                       # Cassation docket 19-12.345
    r"|\bdécision\s+n°\s?\d{2,4}-\d+\s?(?:DC|QPC|L|AN|LP|I|D|PDR|FNR|SEN|ORGA|ELEC)\b"   # Conseil constitutionnel
    r"|\b(?:CE|Conseil d.État|Conseil d.Etat)[^.;\n]{0,60}?n°\s?\d{5,6}\b"
    r"|\bBull(?:etin|\.)?(?: (?:civ|crim)\.?)? ?\d{4},? [IVX]+,? [Nn]° ?\d+(?:,? [Pp]\.? ?\d+)?"
    r"|\bn° ?\d{2,3} \d{3}\b"
    r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+"
    r"|\bC-\d+/\d{2}\b|\bn°\s?\d{5}/\d{2}\b", re.I)

# Poland
_PL_N = r"\d+(?:[a-z]{1,6}\d{0,3})?(?!\w)"
_PL_SUB = (r"(?:\s?(?:(?:§|ust\.|pkt|lit\.)\s?(?:" + _PL_N + r"|[a-z](?!\w))"
           r"|(?:zd\.|zdanie)\s?(?:\d+|pierwsze|drugie|trzecie|czwarte|piąte|ostatnie)(?!\w)))*")
# code abbreviations, longest first so that k.k.s. is never cut to k.k. (FLAG-20187)
_PL_CODES = "|".join(re.escape(c) for c in sorted(
    ("k.p.a.", "p.p.s.a.", "k.c.", "k.p.c.", "k.k.", "k.p.k.", "o.p.", "u.p.d.o.f.", "u.p.d.o.p.", "u.p.t.u.",
     "k.k.s.", "k.k.w.", "k.p.w.", "k.r.o.", "k.s.h.", "k.p.", "k.w."), key=lambda c: (-len(c), c)))
PL_LEG = re.compile(r"art\.\s?" + _PL_N + _PL_SUB + r"(?:(?:,|" + _SP + r"i|" + _SP + r"oraz|" + _SP + r"w\s?zw(?:iązku|\.)\s?z)\s+(?:art\.\s?)?" + _PL_N + _PL_SUB + r")*"
                    r"(?:\s+(?:" + _PL_CODES + r")(?!\w)|\s+(?:ustawy|Konstytucji|Kodeksu|Ordynacji|rozporządzenia)[^\n,;()]{0,90}?(?=[\n,;()]|\s(?:oraz|w zw|i|w związku)\s|$))?|Dz\.\s?U\.(?:\s+z\s+\d{4}\s?r\.)?(?:\s+Nr\s+\d+)?,?\s+poz\.\s+\d+", re.I)
PL_CASE = re.compile(r"\b(?:sygn\.(?:\s+akt)?\s+)?(?:[IVX]+\s+)?(?:[A-Z]{1,4}(?:/[A-Za-z]{2,3})?|[A-Z][a-z]{1,2})\s+\d+/\d{2,4}\b|\b[KPSU][a-z]?\s?\d+/\d{2}\b|\bOTK(?: ZU)?[^,;\n]{0,40}poz\.\s?\d+|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+")

# Germany
DE_SUB = r"(?:\s*(?:Abs\.|Absatz|Satz|S\.|Nr\.|Nummer|Halbs(?:atz|\.)|Hs\.|Buchst(?:abe|\.)|lit\.|Alt\.|Var\.|UAbs\.)\s?[\da-z]+(?!\w))*"
DE_ABK = r"(?:(?!\s+(?:Art(?:ikel|\.)\s?\d|§))(?:\s+(?:der|des|dieses)\s+[A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]{2,40}(?:gesetz(?:es|buchs?)?|ordnung|verordnung|richtlinie)|\s+(?:[A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]{1,60}?(?:gesetz(?:es|buch(?:e?s)?)?|ordnung|verordnung)|[A-ZÄÖÜ][A-Za-zÄÖÜäöü]{1,14})(?!\w)(?:\s[IVX]{1,4}\b)?(?:\s(?:a\.\s?F\.|n\.\s?F\.))?)?)?"
DE_GAP = r"(?:\s?|\n[ \t]{0,12})"
DE_LEG = re.compile(r"§§?" + DE_GAP + r"\d+[a-z]?" + DE_SUB + r"(?:(?:,|" + _SP + r"(?:und|bis|oder|ff\.|f\.|i\.\s?V\.\s?m\.|in\sVerbindung\smit))\s+(?:§§?\s?)?\d+[a-z]?" + DE_SUB + r")*" + r"(?:\s?ff?\.)?" + DE_ABK
                 + r"|\bArt(?:ikel|\.)" + DE_GAP + r"\d+[a-z]?" + DE_SUB + r"(?:(?:,|" + _SP + r"(?:und|i\.\s?V\.\s?m\.))\s+(?:Art\.\s?)?\d+[a-z]?" + DE_SUB + r")*" + DE_ABK
                 + r"|\bBGBl\.?\s?(?:I{1,3}|\d{4})\s?(?:,|S\.|Nr\.)\s?\d+")
DE_CASE = re.compile(r"\b(?:[IVX]{1,4}|\d{1,2})[a-z]?\s(?:ZR|ZB|ZA|ARZ?|StR|ARs|Bv[A-Z]|AZR|AZB|ABR|AZN|AZA|R|B|S|K|C|CN|BN|A|VR|P|PB|WB|WD|D|KR|AS|GS)(?:\s?\([A-Za-z]{1,8}\))?\s\d+[/.]\d{2,4}\b"
                  r"|\bB\s\d{1,2}[a-z]?\s[A-Z]{1,3}\s\d+/\d{2}\s[A-Z]{1,2}\b|\b(?:GrS|GmS-OGB|KZR|KVR|EnVR|RiZ|AnwZ|NotZ|StB|AK)\s?(?:\([A-Za-z]+\)\s)?\d+/\d{2,4}\b"
                  r"|\b(?:BGHZ|BGHSt|BVerfGE|BVerfGK|BVerwGE|BFHE|BAGE|BSGE|BStBl\.?\s?I{1,3}|NJW(?:-RR)?|NVwZ(?:-RR)?|NZA(?:-RR)?|NStZ(?:-RR)?|DStR|BFH/NV|GRUR|WM|ZIP|MDR|FamRZ|DVBl|DÖV|SozR\s[\d\-]+|Slg\.)\s\d{1,4},\s?\d+"
                  r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+|\b[CT][\-‑]\d+/\d{2}\b")

# Netherlands (written for P6; not measured in the prototype)
NL_ORD = (r"(?:eerste|tweede|derde|vierde|vijfde|zesde|zevende|achtste|negende|tiende|elfde|twaalfde|dertiende|"
          r"veertiende|vijftiende|zestiende|zeventiende|achttiende|negentiende|twintigste)")
NL_SUB = (r"(?:,?\s(?:" + NL_ORD + r"\s(?:lid|volzin|zin)|(?:lid|leden)\s\d+[a-z]?(?:\s(?:en|tot\sen\smet)\s\d+[a-z]?)?"
          r"|aanhef\sen\s(?:onder|sub)\s[a-z0-9]+°?|onder\s[a-z0-9]{1,3}°?|sub\s[a-z0-9]{1,3})(?!\w))*")
NL_STOP = r"(?:is|zijn|was|werd|worden|wordt|ziet|zien|kan|kunnen|moet|moeten|heeft|hebben|geen|niet|dan|ook|die|dat|te|een|er|om|bij|in|aan|voor|naar|uit|als|of|zo|wel)"
NL_KNOWN = (r"BW|Rv|Sv|Sr|Awb|AWR|RO|Wet IB 2001|Wet VPB 1969|Wet OB 1968|Grondwet|EVRM|VWEU|Vw 2000|"
            r"Burgerlijk Wetboek|Wetboek van (?:Burgerlijke Rechtsvordering|Strafvordering|Strafrecht|Koophandel)|"
            r"Algemene wet (?:bestuursrecht|inzake rijksbelastingen)|Wet waardering onroerende zaken|Wet milieugevaarlijke stoffen|"
            r"Wet (?:op|inzake) (?:de|het) (?!" + NL_STOP + r"\b)[A-Za-z\-]+(?:\s(?!" + NL_STOP + r"\b)(?-i:[a-z\-])+){0,3}(?:\s\d{4})?(?=[,;.)\n»]|\s+" + NL_STOP + r"\b|$)|"
            r"Wet(?:\s(?:(?-i:[A-Z])[A-Za-z\-]*|\d{4})){1,3}")
NL_FREE = r"Wet [A-Za-z ]{3,40}?(?=[,;.)\n»])"
NL_LEG = re.compile(r"\bart(?:ikel|\.)\s?\d+[a-z]?(?::\d+[a-z]?)?" + NL_SUB
                    + r"(?:(?:,|" + _SP + r"(?:en|jo\.?|juncto))\s+(?:art(?:ikel|\.)\s?)?\d+[a-z]?(?::\d+[a-z]?)?" + NL_SUB + r")*"
                    + r"(?:,?\s+van\s(?:de|het)\s(?:" + NL_KNOWN + r")(?!\w)|,?\s+(?:" + NL_KNOWN + r"|" + NL_FREE + r")(?!\w))?", re.I)
NL_CASE = re.compile(r"\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+"
                     r"|\b(?:NJ|BNB|AB|JB|RvdW|NTFR|V-N|FED)\s\d{4}/\d+"
                     r"|\b(?:zaak|zaaknummer|nr\.)\s?\d{2}/\d{4,6}\b")

LEG = {"fr-cass": FR_LEG, "pl-nsa": PL_LEG, "de-bverwg": DE_LEG, "nl-hr": NL_LEG}
CASE = {"fr-cass": FR_CASE, "pl-nsa": PL_CASE, "de-bverwg": DE_CASE, "nl-hr": NL_CASE}
# Reporter prefixes are matched case-exact as printed (FLAG-30126): under re.I "FED" (Fiscaal Economische Documentatie)
# also matched "Fed."; old Cassation texts print the Bulletin in capitals ("BULL 1954, III"), kept as printed.
_REPORTER = re.compile(r"^(?:Bull|BULL|OTK|BVerwGE|BGHZ|BGHSt|BVerfGE|BVerfGK|BFHE|BAGE|BSGE|BStBl|NJW|NVwZ|NZA|NStZ|DStR|BFH/NV|GRUR|WM|ZIP|MDR|FamRZ|DVBl|DÖV|SozR|Slg|NJ|BNB|AB|JB|RvdW|NTFR|V-N|FED)")


# Common-law citation forms (FLAG-30131), the grammar of compiler/tests/literature/test_reporter_cites.py as ported
# in compiler/frontends/courts/adapter.py (glc-f-courts 3480071), with the dotted and spaced AIR spellings (FLAG-30130).
# A form followed by "/" or ".digit" is a civil-law docket ("SA 1234/00" of the Polish NSA), not a report.
_CL_END = r"(?![/.]\d)"
NEUTRAL = re.compile(
    r"^\[(?:19|20)\d\d\]\s+(?!(?:AC|QB|KB|Ch|WLR|CLR|SCR|SLR|SCC|SA)\b)[A-Z]{2,8}(?:\s+(?:Civ|Crim|Admin|Fam|Ch|QB|KB|Comm|Pat|TCC|IPEC))?\s+\d+\b" + _CL_END +
    r"|^(?:19|20)\d\d\s+(?:SCC|INSC|ONCA|BCCA|ABCA|QCCA|FCA|FC|SKCA|NSCA|CSC)\s+\d+\b" + _CL_END +
    r"|^(?:19|20)\d\d:[A-Z]{2,8}(?:-[A-Z]+)?:\d+\b" + _CL_END)
_CL_ABBR = (r"(?:U\.\s?S\.|S\.\s?Ct\.|L\.\s?Ed\.(?:\s?2d)?|F\.(?:\s?[234]d)?|CLR|S\.\s?C\.\s?R\.|SCR|SCC|SA|"
            r"WLR|AC|QB|KB|Ch|All\s+ER|SLR(?:\(R\))?|NWLR\s+\(Pt\.\s*\d+\))")
COMMON_REPORTER = re.compile(
    r"^(?:[\[(](?:18|19|20)\d\d[\])]\s+)?(?:\d+\s+)?" + _CL_ABBR + r"\s+\d+\b" + _CL_END +
    r"|^A\.?\s?I\.?\s?R\.?\s+(?:19|20)\d\d\s+[A-Z][A-Za-z]*\.?(?:\s?[A-Z][a-z]*\.)?\s+\d+\b" + _CL_END +
    r"|^(?:19|20)\d\d\s+\(\d+\)\s+SA\s+\d+" + _CL_END +
    r"|^(?:19|20)\d\d\s+SCC\s+OnLine\s+[A-Z][A-Za-z]+\s+\d+\b" + _CL_END)


def cited_as(span):
    t = (span or "").strip()
    if t.upper().startswith("ECLI:"):
        return "ecli"
    if _REPORTER.match(t):
        return "reporter"
    if NEUTRAL.match(t):
        return "neutral"
    if COMMON_REPORTER.match(t):
        return "reporter"
    return "docket"


_ABBR = re.compile(r"(?:^|[\s.(])[a-ząćęłńóśźżäöüéè]{1,5}\.$", re.I)


def trim(s):
    """Drop trailing separators; keep a final full stop that closes an abbreviation (p.p.s.a., Bull., ff.).
    An ECLI never ends in a full stop: internal stops are kept, terminal stops are dropped."""
    s = s.rstrip(" ,;")
    if s.upper().startswith("ECLI:"):
        return s.rstrip(".")
    while s.endswith(".") and not _ABBR.search(s):
        s = s[:-1].rstrip(" ,;")
    return s


# Numbered items of a decision order ("DÉCIDE :" then "Article 1er : ...", "Article 2 : ...") are the
# decision's own labels, not citations (FLAG-40187, FLAG-40190). A label is taken only: at a line start after
# the last order cue (DÉCIDE / D E C I D E, closed by ":" or ";" or nothing), the first one separated from the
# cue by blank or dash-ruler lines only, with the number followed by a separator (":", or ".", "-", a dash
# not followed by a digit, so "Article 2.1" and "Article 2-1" stay numbers), outside an open quotation, in a
# consecutive sequence starting at 1er / premier / 1: each next label is the next number, or the same
# number with a later Latin suffix (1er, 1er bis, 2). A label-shaped line out of sequence ("Article 89 :"
# quoted inside item 1er) stays a citation. A cited article later in the same line, or "Article 2 du code
# civil" without a separator, stays a citation.
_FR_CUE = re.compile(r"^[ \t]*d[ \t]*[eé][ \t]*c[ \t]*i[ \t]*d[ \t]*e[ \t]*[:;]?[ \t]*$"
                     r"|(?<![^\W\d_])(?-i:D[ \t]?[EÉ][ \t]?C[ \t]?I[ \t]?D[ \t]?E)[ \t]*:[ \t]*(?=(?-i:ARTICLE|Article)[ \t]+1)", re.I | re.M)
_FR_LABEL = re.compile(r"(?:^|(?<=[.;:!][ \t])|(?<=[.;:!][ \t]{2}))[ \t]*((?:Articles?|Art\.)[ \t]+(1[ \t\u00a0]?er|premier|\d+)(?:[ \t]?(" + _FR_LAT + r"))?)"
                       r"[ \t]*(?::|[.\-\u2013\u2014](?!\d))", re.I | re.M)


def _open_quote(text, i):
    return text.count("\u00ab", 0, i) > text.count("\u00bb", 0, i)


def order_labels(text):
    """{start: end} of the order's own item labels (see above); empty when the order is not numbered."""
    cues = [m for m in _FR_CUE.finditer(text) if not _open_quote(text, m.start())]
    if not cues:
        return {}
    h = cues[-1].end()
    out, last = {}, None
    for m in _FR_LABEL.finditer(text, h):
        if _open_quote(text, m.start()):
            break
        n = 1 if re.sub(r"\s", "", m.group(2)).lower() in ("1er", "premier") else int(m.group(2))
        v = (n, (_LATIN.value(m.group(3)) or 0) if m.group(3) else 0)
        if last is None:
            if v != (1, 0) or not re.fullmatch(r"[\s\-\u2013\u2014_=*]*", text[h:m.start()]):
                return {}
        elif not (v == (last[0] + 1, 0) or (v[0] == last[0] and v[1] > last[1])):
            continue                    # out of sequence: not the order's own numbering
        out[m.start(1)] = m.end(1)
        last = v
    return out


def find(court, text):
    """Decision citations win over legislation citations where they overlap.
    Role is always "citation": the kind of the cited target (legislation) is no evidence that the
    provision is the legal basis of the decision. A basis role needs contextual proof in a separate
    pass, which gen1 does not make."""
    out = []
    for m in CASE[court].finditer(text):
        s = trim(text[m.start():m.end()])
        if s:
            out.append((m.start(), m.start() + len(s), "citation", "decision", cited_as(s)))
    taken = [(a, b) for a, b, *_ in out]
    labels = order_labels(text) if court == "fr-cass" else {}
    for m in LEG[court].finditer(text):
        if labels.get(m.start()) == m.start() + len(trim(text[m.start():m.end()])):
            continue                    # the order's own item label (FLAG-40187)
        s = trim(text[m.start():m.end()])
        a, b = m.start(), m.start() + len(s)
        for x, y in taken:              # a legislation match running into a decision citation stops before it
            if a < x < b:
                b = a + len(trim(text[a:x]))
                b = a + len(re.sub(r"\s+(?:oraz|i|w zw\.?|w związku z|und|et|en|z|vom)\s*$", "", text[a:b]))
        if b > a and not any(a < y and x < b for x, y in taken):
            out.append((a, b, "citation", "legislation", None))
    out.sort()
    return out
