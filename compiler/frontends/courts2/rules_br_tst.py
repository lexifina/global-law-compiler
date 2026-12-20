"""Tribunal Superior do Trabalho (br-tst), inteiro teor.

LF layout varies even within one file. Use physical lines for evidence,
not as headings: combine wrapped topics, preserve ordinary line wraps, and
always respect witnessed report/vote/panel and signature boundaries.
"""
import re
from .common import sections_from_starts, first, last, units

MODE = 'tst'
TITLE = re.compile(r'A\s*C\s*[ÓO]\s*R\s*D\s*[ÃA]\s*O')
VOTE = re.compile(r'V\s*O\s*T\s*O')
POST = re.compile(r'(?:ISTO|ISSO)\s*POSTO[,:.]?')
PANEL = re.compile(r'^ACORDAM\b')
# The verification notice may share the preceding printed line. For an
# inline split require the terminal verification code, not just a link.
VERIFY = r'Este documento pode ser acessado no endereço eletrônico https?://\S{1,512}'
CODE = r' sob código [A-Za-z0-9]{1,80}\.?'
CHECK = re.compile(VERIFY + '(?:' + CODE + ')?')
INLINE = re.compile(r'(?<=\s)' + VERIFY + CODE + r'$')


JOIN_HANG = re.compile(r"(?:\b(?:a|o|as|os|de|da|do|das|dos|e|em|na|no|nas|nos|ou|por|pela|pelo|pelas|pelos|para|com|ao|à|"
                       r"aos|às|que|sobre|segundo|conforme|entre|sem|sob|seu|sua|um|uma|nº|n\.º)|[\u2013\u2014])$")
JOIN_OPEN = "\"'\u201c\u201d\u201e\u2019"   # BR: a quotation continues the sentence before it
JOIN_CUTS = True   # FX10: common.join_cuts joins the sentences the held text breaks


def page_furniture(t):
    """The verification footer printed at each page break (FX10, V13): a sentence it cuts joins around it."""
    return CHECK.fullmatch(t.strip()) is not None


SIGN = re.compile(r'^(?:Brasília,\s*\d|Firmado por assinatura digital|Assinado digitalmente)')
ROLE = re.compile(r'(?:Ministr[oa]|Desembargadora?(?:\s+Convocad[oa])?)\s*[-–]?\s*Relatora?\.?$')
REPORT = re.compile(r'^(?:Vistos,\s*relatados|É o relatório\.?$)')
RESUME = re.compile(r'^(?:Ante o exposto\b|Diante do exposto\b|Pelo exposto\b|Publique-se\b)')
NUMBER = r'(?:(?:[IVXL]{1,6}|\d+(?:\.\d+)*)(?:\s*[.\-–—):]+\s*|\s+))'
FORM = re.compile(r'(?:' + NUMBER + r')?(?:ADMISSIBILIDADE|CONHECIMENTO|MÉRITO|CONCLUSÃO|'
                  r'DISPOSITIVO|RELATÓRIO|FUNDAMENTAÇÃO|TRANSCENDÊNCIA|PRELIMINAR(?:ES)?)[.:]?')
SUBTITLE = re.compile(r'[a-z]\) (?:Conhecimento|Mérito|Admissibilidade)[.:]?')
ROMAN_REASON = re.compile(r'^[IVXL]{1,6}\. (?:[AO] )?[A-Za-zÀ-ú][a-zà-ú]+\b')
ORDER = re.compile(r'(?:' + NUMBER + r')?DISPOSITIVO[.:]?')
ABSTRACT = re.compile(r'I\. CASO EM EXAME|II\. QUEST(?:ÃO|ÕES) EM DISCUSSÃO|'
                      r'III\. RAZÕES DE DECIDIR|IV\. DISPOSITIVO(?: E TESE)?')
DECIDE = re.compile(r'(?:NEGO|DOU|JULGO|ACOLHO|CONHEÇO|NÃO CONHEÇO|REJEITO|DEFIRO|INDEFIRO)\b')
TOPIC = re.compile(r'^(?:' + NUMBER + r'|(?:JUÍZO DE|AGRAVO|RECURSO|EMBARGOS|RESPONSABILIDADE|'
                   r'ESTABILIDADE ACIDENTÁRIA|ADMINISTRAÇÃO PÚBLICA|HORAS EXTRAS|DANOS? MORAIS?|INTERVALO|PRESCRIÇÃO|NULIDADE|HONORÁRIOS|'
                   r'PRELIMINAR DE|NEGATIVA DE|ADICIONAL DE|INDENIZAÇÃO|DIFERENÇAS)\b)')
CITE = re.compile(r'^(?:DEJT|DJ|STF|STJ|TST|TRT|RR|AIRR|ADC|ADI|SÚMULA|ART\.|PROCESSO|\d+/)\b')
HANG = re.compile(r'(?:\b(?:A|DE|DA|DO|DAS|DOS|E|NA|NO|NOS|NAS|OU|EM|POR|PARA|COM|AO|À)|[§,–—/-]|\s\d+\.\s*)$')
STOP = re.compile(r'[.?!][”’"\')\]]*$')
TURMA = re.compile(r'\(?\d+ª\s+Turma\)?')


# FX10b (TRIAGE1 476fe95d br-vistos-relatados-e-discutidos-sentence, CLS1 BR-vistos-sentence-cut 1,544 of 1,892):
# the "Vistos, relatados e discutidos estes autos de <class> nº <number>, em que é <role> <PARTY> e <role> <PARTY>."
# sentence is printed one piece per line between blank lines; it is one paragraph up to its closing stop. Before the
# case number any line continues it (the class name); after it only a role line, a party in capitals, a joiner
# (e, ",", "."), a figure or a lower-case line does, and after a stop only a joiner or a role line.
VISTOS = re.compile(r'^Vistos,\s*relatados')
VROLE = re.compile(r'^[,.]?\s*(?:(?:e|em que|sendo)\s+)?(?:(?:é|são|figuram?\s+como)\s+)?(?:Agravante|Agravad[oa]|Recorrente|'
                   r'Recorrid[oa]|Embargante|Embargad[oa]|Reclamante|Reclamad[oa]|Requerente|Requerid[oa]|Suscitante|'
                   r'Suscitad[oa]|Impetrante|Impetrad[oa]|Autor|Autora|Réu|Ré|Interessad[oa]|Exequente|Executad[oa]|'
                   r'Terceir[oa]|Assistente|Litisconsorte|Opoente|Arguente|Arguid[oa])s?\b', re.I)
VNUMBER = re.compile(r'\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}|\d+/\d{4}')
VJOIN = re.compile(r'\b(?:e|de|da|do|das|dos|em|y|del|di)\b')
SPACED = re.compile(r'(?:\S )+\S')


def vistos_cont(w, stopped=False):
    w = w.strip()
    if not w:
        return False
    if re.fullmatch(r'[.,;]+', w) or w[0] in ',;' or w == 'e' or w.startswith('e ') or VROLE.match(w):
        return True
    if stopped:
        return False
    if SPACED.fullmatch(w) or REPORT.match(w) or structural(w) or CHECK.fullmatch(w):
        return False
    return (w[0].islower() or w[0].isdigit() or capitals(w) or capitals(VJOIN.sub('', w).replace("'s", ''))
            or w.startswith(('nº', 'n°', 'Nº', 'N°', 'TST')))


def vistos_end(words, i):
    """-> index after the last line of the Vistos sentence opening at i, or None (no case number within 30 lines)."""
    seen = VNUMBER.search(words[i]) is not None
    last, j = i, i + 1
    while j < len(words) and j < i + 30:
        w = words[j]
        if CHECK.fullmatch(w):
            j += 1
            continue
        if not (seen and vistos_cont(w, STOP.search(words[last]) is not None)
                or not seen and not (SPACED.fullmatch(w) or REPORT.match(w) or structural(w))):
            break
        seen = seen or VNUMBER.search(w) is not None
        last, j = j, j + 1
    return last + 1 if seen else None


def JOIN_CONT(a, b):
    """The Vistos sentence goes on after a verification footer printed inside it (FX10b)."""
    return VISTOS.match(a) is not None and not STOP.search(a) and vistos_cont(b)


def mode(data):
    return MODE


def structural(s):
    return (TITLE.fullmatch(s) or VOTE.fullmatch(s) or FORM.fullmatch(s) or POST.fullmatch(s)
            or TURMA.fullmatch(s) or ABSTRACT.fullmatch(s) or SUBTITLE.fullmatch(s))


def capitals(s):
    # The two ordinal indicators also occur in «Nº» and «1ª». Both are
    # lowercase for Unicode casing, but not evidence of a switch to prose.
    return s.isupper() or (('º' in s or 'ª' in s) and s.replace('º', '').replace('ª', '').isupper())


# When the last continuation is printed on the SAME line as a sentence,
# retain the passage as text. Do not assert that an earlier fragment alone
# is a complete rubric. Distinguish a new numbered reason (1. No caso...).
MIXED = re.compile(r'^(?:[,.;:/\-a-zá-ú]|\d+\.?[ºª]|§|[A-ZÀ-Ú]+\.|'
                   r'[(“"\[]?(?:\d+[.) -]+)?(?:[AEIO] )?[A-ZÀ-Ú]{2,}\b)')


# A reference can break before a bare figure, even right after N°.
# Keep the numeric continuation only if it is itself a title line. For
# a continuation running into prose the previous line cannot stand alone.
REF_START = re.compile(r'^(?:N\.?[º°ª]|\d+[/,]|\d+\.\d{3}\b|\d{4,}\b)')
REF_END = re.compile(r'\b(?:N\.?[º°ª]|LEIS?|SÚMULAS?|TEMA|ARTIGOS?|INCISO|EMENDA CONSTITUCIONAL)\.?$')

NEW_ITEM = re.compile(r'^\d+(?:\.\d+)*(?:[.)–—-]\s+|\)\w)')


# Inside a vote the topic vocabulary is open. Use its layout instead:
# structural rubric, upper-case run (possibly with statutory joiners), prose.
DESIGNATION = re.compile('^(?:' + NUMBER + r'|[A-Z]\)\s+)')
JOINER = re.compile(r'\b(?:e|ou|da|de|do|das|dos)\b')


def rubric_caps(s):
    return capitals(s) or ('§' in s and capitals(JOINER.sub('', s)))


def balanced(s):
    # A closing parenthesis in the number is not part of the title.
    body = DESIGNATION.sub('', s, count=1)
    # Lists inside a single composite rubric may themselves use 3), 4).
    if '(' not in body and ')' in body:
        body = re.sub(r'(?<!\S)\d{1,2}\)(?=\s+[A-ZÀ-Ú])', '', body)
    return body.count('(') == body.count(')')


def topic(s, anchored=False):
    return ((rubric_caps(s) if anchored else capitals(s) and TOPIC.match(s))
            and not CITE.match(s) and not HANG.search(s)
            and not REF_END.search(s) and balanced(s)
            and not re.search(r'["“”]|\bDEJT\b', s) and len(s.split()) >= 2)


def layout(data):
    lines = []
    for a, b, t in units(data, 'line'):
        m = INLINE.search(t) if 'Este documento' in t else None
        if m and t[:m.start()].rstrip(' \t\f\v'):
            before = t[:m.start()].rstrip(' \t\f\v')
            lines.append((a, a + len(before.encode()), before))
            lines.append((b - len(m[0].encode()), b, m[0]))
        else:
            lines.append((a, b, t))
    n = len(lines)
    words = [s for _, _, s in lines]
    structural_lines = [bool(structural(s)) for s in words]
    upper = [capitals(s) for s in words]
    cuts = {0, n}
    topic_end = -1
    i = 0
    while i < n:
        s = words[i]
        prev = words[i-1] if i else ''
        nxt = words[i+1] if i+1 < n else ''
        blank = i and data[lines[i-1][1]:lines[i][0]].count(b'\n') > 1
        anchored = i > 0 and (structural_lines[i-1] or i == topic_end and DESIGNATION.match(s))
        if blank:
            cuts.add(i)
        if VISTOS.match(s):
            e = vistos_end(words, i)
            if e is not None:
                cuts.update((i, e))
                for k in range(i + 1, e):
                    if CHECK.fullmatch(words[k]):
                        cuts.update((k, k + 1))
                i = e
                continue
        if s in ('ISTO', 'ISSO') and POST.fullmatch(s + ' ' + nxt):
            cuts.update((i, i+2))
            i += 2
            continue
        if structural_lines[i] or CHECK.fullmatch(s) or ROLE.search(s) or SIGN.match(s):
            cuts.update((i, i+1))
        elif REPORT.match(s) or PANEL.match(s) or RESUME.match(s):
            cuts.add(i)
        elif nxt and ROLE.search(nxt) and len(s) <= 100:
            cuts.add(i)
        elif ((anchored and rubric_caps(s) or upper[i] and TOPIC.match(s)) and not CITE.match(s) and (
                anchored or
                i == 0 or structural_lines[i-1] or STOP.search(prev) or blank and not upper[i-1]
                or NEW_ITEM.match(s) and REF_END.search(prev))):
            # All-caps topic continuations wrap both across single and double LF.
            # Never isolate the last line of such a run as a heading.
            j = i + 1
            while j < n:
                w = words[j]
                if anchored and w in ('.', '-', '–', '—'):
                    j += 1
                    continue
                if w == ')' and any('(' in line for line in words[i:j]):
                    j += 1
                    break
                if w in ('CONHECIMENTO', 'CONHECIMENTO.') and words[j-1].endswith(' NÃO'):
                    j += 1
                    break
                if (w[:1].isdigit() and REF_END.search(words[j-1]) and not structural_lines[j]
                        and not NEW_ITEM.match(w) and (upper[j] or not any(c.isalpha() for c in w))):
                    j += 1
                    continue
                if (not (upper[j] or anchored and rubric_caps(w)) or structural_lines[j] or PANEL.match(w) or w in ('ISTO', 'ISSO')
                        or CITE.match(w) and not anchored or DESIGNATION.match(w)):
                    break
                j += 1
            if j < n and words[j] == '.' and i and FORM.fullmatch(prev):
                j += 1
            if anchored:
                topic_end = j
            cuts.update((i, j))
            i = j
            continue
        elif STOP.search(prev) and s[0].isupper() and not prev.endswith(('art.', 'n.', 'fls.', 'Dr.')):
            cuts.add(i)
        i += 1
    starts = sorted(cuts)
    out = []
    for i, j in zip(starts, starts[1:]):
        a, b = lines[i][0], lines[j-1][1]
        out.append((a, b, data[a:b].decode() if j > i+1 else words[i]))
    return out


def flows_into_panel(parts):
    """Only promote an immediately adjacent disposition, never a distant one.

    A heading and a completed ruling followed by further paragraphs often
    quote the order under review. No closing punctuation is required. A
    short ruling can also wrap around a separately printed verb.
    """
    body = [t for t in parts if not CHECK.fullmatch(t)]
    if len(body) <= 1:
        return True
    if RESUME.match(body[0]) and body[0].endswith((',', ':')):
        body = body[1:]
    return len(body) == 1 or (len(body) == 2 and DECIDE.match(body[0]) is not None
                               and not STOP.search(body[0]) and body[1][0].islower())


def classify(us, data, rec):
    n = len(us)
    words = [' '.join(t.split()) for _, _, t in us]
    fa = first(us, r'^Vistos,\s*relatados')
    rs = first(us, r'^V\s*O\s*T\s*O$', fa + 1 if fa is not None else 0)
    if rs is None and fa is not None:
        r0 = first(us, r'É o relatório\.?$', fa)
        rs = r0 + 1 if r0 is not None and r0 + 1 < n else None
    floor = (rs or fa or 0) + 1
    op = last(us, PANEL, floor)
    panel = op is not None
    post = None
    if op is not None and op > floor:
        j = op - 1
        if CHECK.fullmatch(words[j]):
            j -= 1
        if j >= floor and POST.fullmatch(words[j]):
            post = op = j
    if op is None:
        op = last(us, r'^Ante o exposto', max(floor, n // 2))
    # A numbered order can precede the collegiate panel. Do not carry the
    # operative section through a later resumption of argument on the merits.
    for i in range((op if op is not None else n) - 1, floor - 1, -1):
        if FORM.fullmatch(words[i]):
            if ORDER.fullmatch(words[i]) and i + 1 < n and (
                    op is None or not panel and op == i + 1
                    or panel and op - i <= 5 and flows_into_panel(words[i+1:op])):
                op = i
            break
    if fa is None and rs is None and op is None:
        return dict(labels=[('body', 'note' if CHECK.fullmatch(t) else 'paragraph') for t in words],
                    official_ids=[], parties=[])
    starts = [(fa, 'facts'), (rs, 'reasoning'), (op, 'operative_part')]
    if all(i != 0 for i, _ in starts):
        starts.insert(0, (0, 'header'))
    secs = sections_from_starts(n, starts)
    labels = []
    for i, t in enumerate(words):
        sec = secs[i]
        nxt = words[i+1] if i+1 < n else ''
        prev = words[i-1] if i else ''
        if sec == 'header':
            k = 'heading' if TITLE.fullmatch(t) or TURMA.fullmatch(t) or ABSTRACT.fullmatch(t) else 'note'
        elif CHECK.fullmatch(t):
            k = 'note'
        elif sec == 'operative_part' and (SIGN.match(t) or ROLE.search(t) or (
                ROLE.search(nxt) and len(t) <= 100 and not PANEL.match(t))):
            k = 'signature'
        elif VOTE.fullmatch(t) or i == post:
            k = 'heading'
        elif sec != 'facts' and (FORM.fullmatch(t) or SUBTITLE.fullmatch(t)):
            k = 'heading'
        elif (sec == 'reasoning' and labels and labels[-1] == ('reasoning', 'heading')
              and (structural(prev) or DESIGNATION.match(t)) and topic(t, anchored=True)
              and nxt and (structural(nxt) or ROMAN_REASON.match(nxt)
                           or DESIGNATION.match(nxt) and rubric_caps(nxt)
                           or re.match(r'^[AO] [A-Z]{2,}/[A-Z]{2} ', nxt)
                           or not (capitals(nxt) or MIXED.match(nxt) or REF_START.match(nxt)))):
            k = 'heading'
        elif (sec == 'reasoning' and topic(t) and (structural(prev) or STOP.search(prev))
              and not (capitals(prev) and not structural(prev))
              and nxt and not (capitals(nxt) and not structural(nxt))
              and (structural(nxt) or ROMAN_REASON.match(nxt) or not (MIXED.match(nxt) or REF_START.match(nxt)))):
            k = 'heading'
        else:
            k = 'paragraph'
        labels.append((sec, k))
    return dict(labels=labels, official_ids=[], parties=[])
