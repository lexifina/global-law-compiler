"""France: Cour de cassation, Conseil d Etat, Conseil constitutionnel, Tribunal des conflits."""
import re
from .jx import Rule, sp
from ...common.heading_sets import headings_for
COURTS = ["fr-cass", "fr-ce", "fr-conseilconst", "fr-tc"]
L = r"^[ \t]*"
S = r"(?:^|(?<=[;.:»]\s)|(?<=[;.:]))[ \t]*"          # start of a line or of a clause (older texts are one block, all capitals)
rules = [
    Rule("operative", S + r"PAR CES MOTIFS\b[^\n;:]{0,80}[:;,]?", "last"),
    Rule("operative", L + r"Par ces motifs\b[^\n]{0,80}$", "last", unless=("operative",)),
    Rule("operative", L + r"(?:D ?[EÉ] ?C ?I ?D ?E|Décide|LE CONSEIL CONSTITUTIONNEL DÉCIDE|O ?R ?D ?O ?N ?N ?E)[ \t]*:?[ \t]*$", "last", unless=("operative",)),
    Rule("operative", r"D ?[EÉ] ?C ?I ?D ?E ?:(?:[ \t]*[-/])?(?=\s*(?:ARTICLE|Article|Art\.|ART\.))", "last", unless=("operative",)),
    # FX5: the cue without its colon, the first article on the same line ("DECIDE ARTICLE 1ER - ...")
    Rule("operative", r"D ?[EÉ] ?C ?I ?D ?E(?=[ \t]+[^\sA-Za-z]{0,2}(?:ARTICLE|Article|ART\.)[ \t]+(?:1|PREMIER|premier|l))", "last", unless=("operative",)),
    Rule("operative", S + r"(?:REJETTE|CASSE ET ANNULE|CASSE|ANNULE|D[EÉ]CLARE|CONSTATE|DIT N.Y AVOIR LIEU|DONNE ACTE)\b(?= (?:LE|LA|L.|ET|QUE|IRRECEVABLE|NON|le|la|l.|et|que|irrecevable|non)\b)", "first", unless=("operative",), after=0.5),
    Rule("procedure", L + r"(?:Vu la procédure suivante|Faits et procédure|Exposé du litige)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", S + r"(?:Considérant ce qui suit|Examen d(?:u|es) moyens?|SUR LE MOYEN UNIQUE|Sur le moyen unique|SUR LE PREMIER MOYEN|Sur le premier moyen|LE CONSEIL CONSTITUTIONNEL S.EST FONDÉ SUR CE QUI SUIT)[^\n;:]{0,60}", "first"),
    # FX11b (TRIAGE3 fr-vu-comma-visa-in-header): "VU, SOUS LE NUMERO ..." / "Vu, 1° sous le n° ..." open the visas too
    Rule("procedure", S + r"(?:Vu|VU)(?: |,[ \t\xa0])", "first", unless=("procedure",)),
    # FX11b (TRIAGE3 fr-inline-reasoning-cue-not-opened): a recital after a caption's colon and a dash (": - CONSIDERANT")
    Rule("reasoning", r"(?:" + S + r"|(?<=:[ \t]-[ \t])|(?<=:-[ \t])|(?<=:[ \t]-)|(?<=\n\d[ \t]-[ \t]))[ \t]*"
         r"(?:Attendu|ATTENDU|Considérant|CONSIDERANT|CONSIDÉRANT)(?: |,[ \t\xa0])", "first", unless=("reasoning",)),
    # Distinct pleas have successive headings, including titles longer than
    # a normal phrase. A colon must end the title or introduce reasons.
    Rule("reasoning", L + r"Sur (?:le moyen|les moyens)\b[^\n;]{0,440}?:(?=[ \t]*(?:$|(?:-[ \t]*)?(?:(?:[Cc]onsid[eé]rant|CONSID[EÉ]RANT)\b|Cons\.[ \t]+qu[\w’\x27])))", "all"),
    Rule("signature", S + r"(?:Ainsi (?:fait et )?jugé|AINSI (?:FAIT ET )?JUG[EÉ]|Ainsi décidé|Délibéré (?:par|à l.issue|dans la séance)|Jugé par le Conseil constitutionnel|Rendu public le|En foi de quoi)[^\n]{0,200}", "last", after=0.4),
    Rule("note", L + r"(?:MOYENS? ANNEXES?)[^\n]{0,80}$", "first"),
]
TRIG = re.compile(r"\b(?:articles?|art\.|loi|décret|ordonnance n°|code|pourvoi n°|arrêt n°|décision n°|Bull\.|ECLI)\b", re.I)
# prefixes as printed: "L." also with a blank before the period ("L . 112-3"); "P." only before a dotted
# digit chain ("P.3.3.2", FLAG-40214)
_P = r"(?:(?:L(?:[ \t]?\.)?|R\.?|D\.?|A\.?|LO\.?|P\.(?=\d+(?:\.\d+)+))\s?\*?\s?)?"
# Latin insertion suffixes, bounded repertoire, longest first (bis .. tricies)
_LATW = sorted("bis ter quater quinquies sexies septies octies nonies novies decies undecies duodecies terdecies quaterdecies quindecies sexdecies sexiesdecies septdecies septiesdecies octodecies octiesdecies novodecies noniesdecies vicies unvicies duovicies tervicies quatervicies quinvicies sexvicies septvicies octovicies novovicies tricies".split(), key=lambda w: (-len(w), w))
_LAT = r"(?:" + "|".join(_LATW) + r")"
_SUF = r"(?-i:[A-Z]{1,2}|[a-z])(?![^\W\d_])"   # letter suffix 29K, 8-a; whole token only
# number components joined by "-", "." or a Unicode hyphen (U+2010, U+2011: L. 224‑3‑2); an en dash can print a range
# ("articles 3–5") and is not read as a joiner
_N = (r"\d+(?:(?:er|ère)(?:(?=\s?" + _LAT + r"(?![^\W\d_]))|(?![^\W\d_]))|" + _SUF + r")?"   # 1er, 1erbis, 29K
      r"(?:-[ \t](?-i:[IVX]+)(?![^\W\d_])|[\-\.\u2010\u2011](?:\d+(?:" + _SUF + r")?|(?:(?-i:[IVX]+|[A-Z]|[a-z])|" + _LAT + r")(?![^\W\d_])))*"
      r"(?:\s?" + _LAT + r"(?![^\W\d_])(?:\s(?-i:[A-Z]{1,2})(?![^\W\d_]))?)?"   # 1649 septies F
      r"(?:/\d+(?![^\W\d_/]))?")   # inserted number 1er/2, 1er bis/2 read whole
# series members: ", " (a space may precede the comma), " et ", " à " (a typeset blank line may precede "et"/"à"),
# and a comma glued to the next number ("105,109 et 110") only when the series goes on after that number, so that
# "article 5,2e alinéa", "5,25 %" and "15,1a déclaration" stay one member; "articles11" (word glued to the number) is read in lower case only, a glued "Article3" can be a heading
_P2 = _P.replace("LO\\.?|", "")
_SEP = r"(?:[ \t]?,\s+|\s{1,3}(?:et|à)\s+)"
# an en dash after a singular "article" cannot open a range: "article 132–2" (LU) is one compound number; after
# "articles" or "art." it still reads as a range and is not joined
_ENC = r"(?:\u2013\d+(?:" + _SUF + r")?)+(?![\d\u2013\-\u2010\u2011]|\.\d)"   # a final period ends the number
# after "articles" or "art." an en dash or minus sign between two numbers ("art. 45–48", "Art. 16−21") is kept as one
# printed span with both endpoints and the separator; it is not resolved to a range, a parent or one identifier
_RNG = r"(?:[\u2013\u2212]\d+(?:" + _SUF + r")?(?![\d\u2013\u2212\-\u2010\u2011]|\.\d))?"
_TAIL = r"(?:" + _SEP + _P2 + _N + r"|,(?=\d)" + _N + r"(?=[ \t]?,\s|\s{1,3}(?:et|à)\s))*"
ART1 = r"(?:article\s+" + _P + _N + _ENC + _TAIL + r")"
ART = ART1 + "|" + (r"(?:(?:articles?|art\.)\s+|(?-i:articles?|art\.)(?=\d))" + _P + _N + _RNG + _TAIL)
SRC = r"(?:\s+(?:du|de la|de l.|des)\s+(?:code (?:(?!\s(?:articles?|art\.)\s)[a-zéèêàçôûî ,\x27’\-]){3,70}?(?=[,;.)\n]| et | ou | ni | qui | que | dans | en | ne | est | sont | a | ainsi| devenu\b| devenus\b)|(?:loi|décret|ordonnance)(?:\s+organique)?\s+(?:n°\s?[\d\-]+\s+)?du\s+\d{1,2}(?:er)?\s+\w+\s+\d{4}|Constitution|convention [a-zéèê ]{3,60}?(?=[,;.)\n])|règlement \(?(?:CE|UE)\)?\s+n°\s?[\d/]+|directive \d+/\d+/\w+))?"
leg = re.compile(r"(?:" + ART + r")" + SRC + r"|(?:loi|décret|ordonnance)(?:\s+organique)?\s+n°\s?\d{2,4}-\d+(?:\s+du\s+\d{1,2}(?:er)?\s+\w+\s+\d{4})?", re.I)
case = re.compile(
    r"\b(?:pourvoi\s+)?n°\s?\d{2}-\d{2}\.\d{3}\b"                       # Cassation docket 19-12.345
    r"|\bdécision\s+n°\s?\d{2,4}-\d+\s?(?:DC|QPC|L|AN|LP|I|D|PDR|FNR|SEN|ORGA|ELEC)\b"   # Conseil constitutionnel
    r"|\b(?:CE|Conseil d.État|Conseil d.Etat)[^.;\n]{0,60}?n°\s?\d{5,6}\b"
    r"|\bBull(?:etin|\.)?(?: (?:civ|crim)\.?)? ?\d{4},? [IVX]+,? [Nn]° ?\d+(?:,? [Pp]\.? ?\d+)?"
    r"|\bn° ?\d{2,3} \d{3}\b"
    r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]+"
    r"|\bC-\d+/\d{2}\b|\bn°\s?\d{5}/\d{2}\b", re.I)
# Numbered items of the decision's own operative part ("Article 1er : Annulation.") label the order, they do not
# cite legislation. A leg match is such a self-label when it stands alone at a line start, is followed by a colon
# or a dash ruler, lies outside any « » quotation, and belongs to an ordered run of at least two labels starting
# at "1er"/"1" (bis/ter insertions allowed) that begins after a decision cue (DÉCIDE, ORDONNE, PAR CES MOTIFS)
# or, where the text prints no cue (older Conseil d'Etat texts), after the last reasoning line ("Considérant",
# "Attendu"). Citations elsewhere on the same line are kept.
CUE = re.compile(r"^[ \t]*(?:D ?[EÉ] ?C ?I ?D ?E|Décide|LE CONSEIL CONSTITUTIONNEL DÉCIDE|O ?R ?D ?O ?N ?N ?E|PAR CES MOTIFS|Par ces motifs)\b[^\n]{0,80}$", re.M)
REAS = re.compile(r"^[ \t]*(?:Considérant|CONSIDERANT|CONSIDÉRANT|Attendu|ATTENDU)\b", re.M)
# A label line: "Article premier :", "Article 1er bis :", "Art. 1er. -", "Article 2." (printed stop: colon, a dot not
# followed by a digit, optionally with a dash ruler, or a dash ruler alone). The word "premier" counts as 1.
_COMMON = '|'.join(headings_for('fr_dispositif', default=False))
# The old single-line editions print uppercase labels after the cue or sentence
# stop, sometimes with a stray â before a dash. Match only the address itself.
_ADDR = (r"(?:Article|ARTICLE|Art\.|ART\.)\s+(premier|PREMIER|ler|LER|\d{1,5})(?:er|ER|ère)?(?:\s?" + _LAT + r")?")
_STOP = r"(?=(?:â(?=\s*[-–—]))?[ \t]*(?::|\.(?!\d)|[-–—](?=[ \t\n]|$)))"
HEAD = re.compile(r"(?:^|(?<=[.:;]))[ \t]*" + _ADDR + _STOP, re.M)
_LABEL = re.compile(r"(?:(?=" + _COMMON + r")Article\s+(\d{1,5})(?:er)?(?=\s*:)|" + _ADDR + _STOP + r")")
_START = re.compile(r"(?:^|(?<=[.:;])|(?<=: -)|(?<=: /)|(?<=:-)|(?<=:/))[ \t]*(?=Art(?:icle|\.)|ART(?:ICLE|\.))", re.M)
_INLINE = re.compile(r"D ?[EÉ] ?C ?I ?D ?E ?:(?:[ \t]*[-/])?(?=\s*(?:ARTICLE|Article|Art\.|ART\.))")
NUM = re.compile(r"(?:Article|ARTICLE|Art\.|ART\.)\s+\d+(?:er|ER|ère)?(?:\s?[a-z]+)?$")

# Straight double quotes carry no direction and are also printed singly (inches, ditto, unbalanced copies), so a
# straight-quoted block counts only with an explicit introduction: a quote ending a line after a colon, closed by a
# quote opening a later line.
DQ = re.compile(r':[ \t]*"[ \t]*\n.*?\n[ \t]*"', re.S)

def _quoted(text, a, dq=None):
    """Inside a quotation at a: an open « », an open “ ”, or an introduced straight-quoted block."""
    if text.count("«", 0, a) > text.count("»", 0, a) or text.count("“", 0, a) > text.count("”", 0, a):
        return True
    dq = [(m.start(), m.end()) for m in DQ.finditer(text)] if dq is None else dq
    return any(s < a < e for s, e in dq)

# Printed order labels need not be consecutive (FLAG-20245: "Article 1er", "Article 3", the second article not
# printed): inside the ruling a label may skip up to GAP numbers; never backwards, never a jump to a far number.
GAP = 2


def order_run(text, start, end, dq=None, gap=0):
    """One ordered run, outside quotations and confined to the ruling. gap: numbers a label may skip (0: each
    label repeats or follows the previous one)."""
    dq = [(m.start(), m.end()) for m in DQ.finditer(text)] if dq is None else dq
    run, prev = {}, 0
    # Section starts may already be trimmed beyond the introducing stop.
    positions = [start] + [x.end() for x in _START.finditer(text, start, end) if x.end() > start]
    for pos in positions:
        m = _LABEL.match(text, pos, end)
        if not m or _quoted(text, m.start(), dq):
            continue
        g = m[1] or m[2]
        # Recognise letter-for-digit only as the first term of the run.
        if run and g.lower() == 'ler':
            continue
        n = 1 if g.lower() in ('premier', 'ler') else int(g)
        if (n == 1 if not run else prev <= n <= prev + 1 + gap):
            run[m.start()] = m
            prev = n
    return run if len(run) >= 2 else {}


def leg_filter(text, cits, nodes=()):
    dq = [(m.start(), m.end()) for m in DQ.finditer(text)] if '"' in text else []
    cues = [m.end() for rx in (CUE, _INLINE) for m in rx.finditer(text) if not _quoted(text, m.start(), dq)]
    inferred = [n['start'] for n in nodes if n['kind'] == 'operative' and not n['marker']]
    gap = GAP   # a found ruling (operative node or decision cue); the older cue-less texts keep consecutive labels
    if inferred:
        start = inferred[-1]
    elif cues:
        start = min(cues)
    else:
        gap = 0
        rs = [m.start() for m in REAS.finditer(text)]
        start = text.find("\n", rs[-1]) if rs else -1
        if start < 0:
            return cits
    lab = {a: m.end() for a, m in order_run(text, start, len(text), dq, gap).items()}
    # drop a leg match only when it is the label itself (no act named after the number)
    return [c for c in cits if not (c["type"] == "leg" and c["start"] in lab and c["end"] <= lab[c["start"]]
                                    and NUM.match(c["raw"]))]

# Older copies introduce the notification with the same dash as the
# relief. A damaged or variant notice is not evidence enough by itself.
def _drop_one(word):
    # A single missing character within a fixed notification formula. No
    # fuzzy matching on headings, addresses or free text.
    return '(?:' + '|'.join(dict.fromkeys([word] + [word[:i] + word[i + 1:] for i in range(len(word))])) + ')'


_NOTICE = re.compile(r'\s*(?::(?:\s*:)?|\.(?:\s*[-–—])?|[-–—])\s*'
                     r'(?:(?:Expédition|Copie) de )?'
                     r'(?:(?:[Ll]a|Le|L|a) (?:' + _drop_one('présente') + r'|présentée|présdente) ?'
                     r'(?:' + _drop_one('décision') + r'|ordonnance)|Le présent (?:jugement|arrêt))'
                     r' ?(?:' + _drop_one('sera') + r'|est) ?'
                     r'(?:' + _drop_one('notifiée') + r'|notitiée|notifie|communiquée|transmise|adressée)(?:\b|à\b)')
_RELIEF = re.compile(r"\b(?:(?:est|sont) (?:rejeté|annulé|déchargé|condamné|(?:pas )?admis|renvoyé|"
                     r"réformé|accordé|prononcé|suspendu|ramené|modifié|complété|porté|attribué|rétabli|"
                     r"réduit|déclaré|remplacé|transmis|remis|fixé|substitué)e?s?|(?:est|sera) sursis à|"
                     r"(?:est|sont|sera|seront) rayée?s? du registre|"
                     r"[Ii]l est (?:donné acte|enjoint)|[Ii]l sera procédé à|"
                     r"[Ii]l n['’]y a (?:(?:pas|plus) )?lieu (?:de|à) statuer)\b")


# FX11b (TRIAGE3 fr-first-caption-held-in-facts, fr-recital-label-left-in-facts): the caption printed before the first
# recital ("Sur la recevabilité de la requête :", "SANS QU'IL SOIT BESOIN DE STATUER ... :", on its own line or before
# the recital on the same line) and a bare recital number ("1.") on the line before it open the reasoning; they are
# never facts text.
_LEAD_CAP = re.compile(r"(?:(?:[IVX]{1,5}|\d{1,2}|[A-H])[ \t\xa0]*[.)°/-]+[ \t\xa0]*(?:[-–][ \t\xa0]*)?)?"
                       r"(?:Sur|SUR|En ce qui concerne|EN CE QUI CONCERNE|Quant (?:à|aux?)|QUANT (?:A|À|AUX?)"
                       r"|Sans qu['’]il (?:soit|y ait) (?:besoin|lieu)|SANS QU['’]IL (?:SOIT|Y AIT) (?:BESOIN|LIEU))"
                       r"[ \t\xa0][^\n;]{1,440}?:(?:[ \t\xa0]*-)?[ \t\xa0]*")
_LEAD_NUM = re.compile(r"[ \t\xa0]*(?:\d{1,2}|l)[ \t\xa0]*[.\-–][ \t\xa0]*")
_REASON_CUE = re.compile(r"(?:Attendu|ATTENDU|Considérant|CONSIDERANT|CONSIDÉRANT)\b")


def _lead_caption(text, nodes):
    i = next((j for j, n in enumerate(nodes) if n["kind"] == "reasoning"), None)
    if not i or nodes[i - 1]["kind"] not in ("procedure", "header"):
        return
    mk = nodes[i]["marker"]
    if not (_REASON_CUE.match(mk) or _LEAD_CAP.fullmatch(mk)):
        return
    num = False
    for _ in range(4):                        # stacked captions ("Sur les conclusions ... :" / "Sur le moyen ... :")
        got = _lead_one(text, nodes[i - 1], nodes[i], num)
        if not got:
            return
        num = num or got == "num"


def _lead_one(text, prev, node, num_done=False):
    r = node["start"]
    own_line = text[prev["start"]:r].rstrip(" \t\xa0").endswith("\n")
    if own_line:                              # the recital opens a line: the caption or number is the line before
        e = len(text[:r].rstrip())
        ls = max(text.rfind("\n", prev["start"], e) + 1, prev["start"])
    else:                                     # caption and recital on one line
        e = r
        ls = max(text.rfind("\n", prev["start"], r) + 1, prev["start"])
    ne = len(text[:r].rstrip())
    nls = max(text.rfind("\n", prev["start"], ne) + 1, prev["start"])
    if not num_done and node["marker"] and _REASON_CUE.match(node["marker"]) and _LEAD_NUM.fullmatch(text, nls, ne):
        cut, marker = nls, ""                 # "1." alone on its line before the first recital
    else:
        # the caption opens a line, or a clause of a one-block text ("... ; VU LE CODE ; SUR LES CONCLUSIONS ... :")
        starts = [ls] + [ls + m.end() for m in re.finditer(r";[ \t\xa0]+", text[ls:e])]
        cut = next((p for p in starts if _LEAD_CAP.fullmatch(text, p, e)), None)
        if cut is None:
            return False
        marker = text[cut:e].strip().rstrip("-").strip()
    if cut <= prev["start"]:
        return False
    prev["end"] = cut
    node["start"] = cut
    node["marker"] = marker
    return "cap" if marker else "num"


def terminal_order(text, nodes):
    """Without a decision cue, require consecutive items ending in notification."""
    _lead_caption(text, nodes)
    if any(n['kind'] == 'operative' for n in nodes):
        return
    for i, node in reversed(list(enumerate(nodes))):
        if node['kind'] not in ('procedure', 'reasoning'):
            continue
        a, b = node['start'], node['end']
        heads = list(HEAD.finditer(text, a, b))
        if len(heads) < 2:
            return
        notice = _NOTICE.match(text, heads[-1].end(), b)
        if not notice and node['kind'] != 'reasoning':
            return
        first = next((j for j in reversed(range(len(heads)))
                      if heads[j][1].lower() in ('1', 'premier', 'ler')), None)
        if first is None or first == len(heads) - 1:
            return
        run = heads[first:]
        dq = [(m.start(), m.end()) for m in DQ.finditer(text)]
        if any((k > 1 and m[1] != str(k)) or _quoted(text, m.start(), dq) for k, m in enumerate(run, 1)):
            return
        cut = run[0].start()
        if cut <= a or REAS.search(text, cut, b):
            return
        # Without a reasoning cue or with a noisy label or notice, require
        # explicit relief in the first operative item as well.
        standard = notice and re.fullmatch(r'\s*:\s*La présente décision ?sera notifiée', notice[0])
        inline = cut > 0 and text[cut - 1] != '\n'
        if not notice:
            # FX5: older Conseil d'Etat texts may end the ruling without a notification article: an ordered run
            # at a line start after the last reasoning line, its first and its last article granting relief.
            if inline or not _RELIEF.search(text, cut, run[1].start()) or not _RELIEF.search(text, run[-1].start(), b):
                return
        elif inline or node['kind'] == 'procedure' or not standard or run[0][1].lower() == 'ler':
            if not _RELIEF.search(text, cut, run[1].start()):
                return
        node['end'] = cut
        nodes.insert(i + 1, dict(kind='operative', start=cut, end=b, marker=''))
        return

FAM = {"name": "FR", "courts": COURTS, "rules": rules, "leg": leg, "case": case,
       "leg_filter": leg_filter, "order_run": order_run, "terminal_order": terminal_order}
