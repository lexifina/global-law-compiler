"""Portugal: STA, STJ, Tribunal Constitucional, Tribunal de Contas (Markdown texts)."""
from bisect import bisect_right
import re
from .jx import Rule, sp
L = r"^[ \t*#]*"
N = r"(?:[IVX]{1,4}|\d{1,2})[ \t]*(?:\.[ \t\xa0]*[-–—]|[.\-–—:)]{1,2})[ \t]*"


_RETURN = re.compile(r'»[ \t.:]*\n\s*Cumpre (?:apreciar e )?decidir[ \t.:]*\n\s*\Z')
_CURRENT = re.compile(r'^[ \t*#]*II[ \t]*(?:[.]?[ \t]*[-–—]|[.:)])[ \t]*(?:Fundamentação|Fundamentos|FUNDAMENTAÇÃO|FUNDAMENTOS)[ \t:.*]*$', re.M)



def _mixed(text):
    # Only the final closed clause counts. Reject crossed or repeated
    # mismatches, and allow only a second-level « closed by ”.
    stack = []
    changed = invalid = False
    for mark in re.finditer('[«»“”]', text):
        ch = mark[0]
        if ch in '«“':
            if not stack:
                changed = invalid = False
            stack.append(ch)
        elif not stack:
            invalid = True
        elif ch == '”' and stack == ['«', '«'] and not changed:
            changed = True
            stack.pop()
        elif stack.pop() != ('«' if ch == '»' else '“'):
            invalid = True
    return not stack and changed and not invalid


def outside_quotes(text):
    """Select current titles before choosing first/last. Pair only closed quotations;
    a stray opening mark must not suppress the remainder of the decision."""
    stack, spans = [], []
    for m in re.finditer('[«»]', text):
        if m[0] == '«':
            stack.append(m.start())
        elif stack:
            spans.append((stack.pop(), m.end()))
    cuts = []
    for a, b in sorted(spans):
        if not cuts or a >= cuts[-1]:
            cuts.extend((a, b))

    def outside(pos):
        return bisect_right(cuts, pos) % 2 == 0

    # Only relax one title, never the whole quoted region, and never
    # displace a title already found outside paired guillemets.
    if '”' in text and '«' in text and 'Cumpre ' in text and not any(
            outside(m.start()) for m in _REASONS.rx.finditer(text)):
        for m in _CURRENT.finditer(text):
            i = m.start()
            if not outside(i) and _RETURN.search(text[max(0, i-160):i]) and _mixed(text[:i]):
                return lambda pos: pos == i or outside(pos)
    return outside


_REASONS = Rule("reasoning", L + r"(?:" + N + r")?(?:" + sp("FUNDAMENTAÇÃO") + r"|Fundamentação|FUNDAMENTOS|Fundamentos)[ \t:.*]*$", "first")

rules = [
    Rule("headnote", r"^#{1,3} (?:Sumário|SUMÁRIO)[^\n]*$", "first"),
    Rule("header", r"^#{1,3} (?:Decisão Texto Integral|Texto [Ii]ntegral|Texto Integral)[^\n]*$", "first"),
    Rule("procedure", L + r"(?:" + N + r")?(?:" + sp("RELATÓRIO") + r"|Relatório)[ \t:.*]*$", "first"),
    # A transition or a subtopic cannot displace the printed reasons title.
    _REASONS,
    Rule("reasoning", L + r"(?:" + N + r")?(?:OS FACTOS|Os Factos|DE FACTO|MATÉRIA DE FACTO|Matéria de facto|FACTOS PROVADOS|O DIREITO|APRECIAÇÃO|Cumpre apreciar e decidir|Cumpre decidir)[ \t:.*]*$", "first", unless=("reasoning",)),
    Rule("operative", L + r"(?:" + N + r")?(?:" + sp("DECISÃO") + r"|Decisão|DISPOSITIVO)[ \t:.*]*$", "last", after=0.4),
    Rule("operative", L + r"(?:Termos em que|Nestes termos|Pelo exposto|Face ao exposto|Em face do exposto|Nos termos expostos|Por tudo o exposto),?[^\n]{0,200}(?:acorda|decide|nega|concede|julga)[^\n]{0,200}$", "last", unless=("operative",), after=0.5),
    Rule("operative", L + r"(?:Termos em que|Nestes termos|Pelo exposto|Face ao exposto|Em face do exposto|Nos termos expostos|Por tudo o exposto|Em conformidade)[^\n]{0,300}$", "last", unless=("operative",), after=0.5),
    Rule("procedure", L + r"Acordam[^\n]{0,160}$", "first", unless=("procedure",)),
    Rule("opinion", L + r"(?:DECLARAÇÃO DE VOTO|Declaração de voto|Voto de vencido|VOTO DE VENCIDO)[^\n]{0,60}$", "all"),
    Rule("signature", L + r"(?:Lisboa|Porto|Coimbra|Évora|Guimarães),? (?:em )?\d{1,2} de [A-Za-zç]+ de \d{4}[^\n]{0,120}$", "last", after=0.6),
]
TRIG = re.compile(r"\b(?:arts?\.[ºo°]?|artigos?|Lei|Decreto-Lei|DL|CPC|CPTA|CRP|Acórdão|Ac\.|Proc\.|processo n\.?º)\b")
ACT = r"(?:,?\s+(?:d[aoe]s?\s+)?(?:Constituição(?: da República(?: Portuguesa)?)?|(?:CRP|CPTA|CPPT|CPA|CPP|CPC|CP|CC|LGT|ETAF|LTC|CIRS|CIRC|CIVA|EBF|RGIT)(?:[A-Za-z]+|\d+)?(?![^\W_])|Código [A-Za-zçãéíú ]{3,60}?(?=[,;.)\n]| e | que )|Lei(?: Orgânica)?\s+n\.?[º°o]\s?[\d\-A-Z]+/\d{2,4}|(?:Decreto-Lei|DL|Decreto Regulamentar|Portaria)\s+n\.?[º°o]\s?[\d\-A-Z]+/\d{2,4}))?"
leg = re.compile(r"\b(?:arts?\.?|artigos?)[ºo°]?\s?\d+[\d.]*\.?[º°]?(?:-[A-Z])?(?:,?\s?(?:n\.?[º°o]s?|al(?:ínea|\.)|§)\s?[\da-z]+\)?)*(?:(?:,| e| a)\s+\d+[\d.]*\.?[º°](?:-[A-Z])?(?:,?\s?n\.?[º°o]\s?\d+)?)*" + ACT
                 + r"|\bLei(?: Orgânica)?\s+n\.?[º°o]\s?[\d\-A-Z]+/\d{2,4}|\b(?:Decreto-Lei|DL|Decreto Regulamentar|Portaria)\s+n\.?[º°o]\s?[\d\-A-Z]+/\d{2,4}")
case = re.compile(r"\b(?:Acórdãos?|Ac\.|Acs\.|acórdãos?|ac\.)\s+(?:do\s+|deste\s+|desta\s+)?(?:Tribunal Constitucional|TC|STA|STJ|Supremo[^,;\n]{0,40}|Pleno[^,;\n]{0,40}|TCA[NS]?|Relação[^,;\n]{0,20}|Tribunal[^,;\n]{0,40})?[^.;\n]{0,50}?n\.?[º°o]\s?\d+[\w./\-]*|\b(?:proc(?:esso|\.)|rec(?:urso|\.)|P\.)\s*(?:n\.?[º°o]\s?)?\d{2,6}[\w.]*/\d{2,4}(?:\.[\w.]+)?|\bECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Za-z0-9._]+")
FAM = {"name": "PT", "courts": ["pt-sta", "pt-stj", "pt-tc", "pt-tdc"], "rules": rules, "marker_filter": outside_quotes, "leg": leg, "case": case}
