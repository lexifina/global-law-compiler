"""Brazil: STJ, TST, STF, STM."""
import re
from .jx import Rule, sp
L = r"(?:^|(?<=<br>))[ \t]*"      # br-stj texts use <br> as the line break
E = r"[ \t]*(?=$|<br>)"
# FX5: "À vista do exposto", "Ante todo o exposto", capitalised and letter-spaced forms ("ANTE O EXPOSTO",
# "À vista d o exposto") open the ruling as the other formulas do; the looser "Forte nessas razões" and "Nessas
# condições" only when a ruling verb follows on the same line.
_VERB = r"(?=[^\n<]{0,80}\b(?:conheço|nego|dou|julgo|denego|concedo|indefiro|defiro|rejeito|acolho|declaro|homologo|CONHEÇO|NEGO|DOU|JULGO|DENEGO|CONCEDO|INDEFIRO|DEFIRO|REJEITO|ACOLHO|DECLARO|HOMOLOGO)\b)"
DISPOSITION = (r"(?:(?i:Ante(?: todo)? o exposto|Diante(?: de todo)? (?:do|o) exposto|Pelo exposto|Por todo o exposto|Do exposto|"
               r"À vista d ?o exposto|A vista do exposto|Em vista do exposto|Face ao exposto|Posto isso|Isso posto|"
               r"Em face do exposto|Com essas considerações)|(?:Forte nessas razões|Nessas condições)(?=,)" + _VERB + r")"
               r"(?:[,:]|(?=[ \t]+(?:não |nego |dou |julgo |conheço |defiro |indefiro |acolho ))|" + E + r")")
rules = [
    Rule("header", r"\A[ \t]*" + sp("DECISÃO") + E, "first"),
    Rule("headnote", L + r"(?:" + sp("EMENTA") + r")\b[ \t]*:?", "first"),
    Rule("operative", L + r"(?:" + sp("ACÓRDÃO") + r")" + E, "first"),
    Rule("procedure", L + r"(?:" + sp("RELATÓRIO") + r")[ \t]*:?" + E, "first"),
    Rule("reasoning", L + r"(?:" + sp("VOTO") + r")[ \t]*:?" + E, "first"),
    Rule("reasoning", L + r"(?:É o relatório\.?|É o breve relatório\.?)[ \t]*(?:Decido\.?|DECIDO\.?|Passo a decidir\.?)?" + E, "first", unless=("reasoning",)),
    Rule("reasoning", L + r"(?:Decido\.|DECIDO\.|Passo a decidir\.)" + E, "first", unless=("reasoning",)),
    Rule("operative", L + r"(?:ISTO POSTO|Isto posto|" + sp("DECISÃO") + r"|Decisão|" + sp("DISPOSITIVO") + r"|CERTIDÃO(?: DE JULGAMENTO)?|EXTRATO DE ATA)[ \t]*:?" + E, "last", after=0.5),
    # A printed disposition can run for several lines. Only the introductory
    # formula is a heading; earlier quoted rulings remain reasoning sections.
    Rule("operative", L + r"(?:\d{1,2}\.[ \t]*)?" + DISPOSITION, "all", after=0.5),
    Rule("operative", r"(?<=[.)] )" + DISPOSITION, "last", unless=("operative",), after=0.5),
    Rule("opinion", L + r"(?:DECLARAÇÃO DE VOTO(?: VENCIDO)?|VOTO[ -]VENCIDO|VOTO[ -]VISTA|VOTO VOGAL|" + sp("VOTO") + r"[ \t]*\(?(?:VENCIDO|VISTA|VOGAL)\)?)[^\n<]{0,60}" + E, "all"),
    Rule("signature", L + r"(?:Publique-se\.?(?: Intimem?-se\.?)?|Brasília(?: ?\(DF\))?, (?:em )?\d{1,2}º? de [a-zç]+ de \d{4}\.?)[^\n<]{0,60}" + E, "last", after=0.6),
]
TRIG = re.compile(r"\b(?:arts?\.|artigos?|Lei|Decreto|Súmula|CF|CLT|CPC|CPP|REsp|AgRg|HC|RE|ADI|RR|AIRR|Rel\.|DJe?)\b")
ACT = r"(?:,?\s+(?:d[aoe]s?\s+)?(?:Constituição(?: Federal| da República)?|CF(?:/\d{2,4})?|CLT|CPC(?:/\d{2,4})?|CPP|CPM|CPPM|CTN|CDC|CC(?:/\d{2,4})?|CP\b|Código [A-Za-zçãéí ]{3,40}?(?=[,;.)\n]| e | que )|Lei(?: Complementar)?\s+(?:n[º°o.]*\s?)?[\d.]+(?:/\d{2,4})?|Decreto(?:-Lei)?\s+(?:n[º°o.]*\s?)?[\d.]+(?:/\d{2,4})?|RISTF|RISTJ|RITST|Regimento Interno[^\n,;()<]{0,40}))?"
PAR = r"§+\s?\d+(?:\.?[º°]|o(?![A-Za-z]))?(?:-[A-Z](?![A-Za-zÀ-ÿ]))?(?![\dA-Za-z])"   # § 1º-A, §§ 1.º-A, § 4o: ordinal plus a bounded hyphen letter (FLAG-20222)
leg = re.compile(r"\b(?:arts?\.|artigos?)\s?\d+[\d.]*[º°]?(?:-[A-Z])?(?:,?\s?(?:" + PAR + r"|(?:§+|parágrafo único|par\. ún\.|inc(?:iso|\.)|caput|al(?:ínea|\.))\s?[\dºIVXLa-z\"]*))*(?:(?:,| e| c/c)\s+(?:arts?\.\s?)?\d+[\d.]*[º°]?(?:-[A-Z])?(?:,?\s?(?:" + PAR + r"|(?:§+|inc(?:iso|\.)|caput)\s?[\dºIVXL]*))*)*" + ACT
                 + r"|\bLei(?: Complementar)?\s+(?:n[º°o.]*\s?)?\d[\d.]*/\d{2,4}|\bDecreto(?:-Lei)?\s+(?:n[º°o.]*\s?)?\d[\d.]*/\d{2,4}|\bEmenda Constitucional\s+(?:n[º°o.]*\s?)?\d+(?:/\d{2,4})?|\b(?i:Medida\s+Provisória)\s+(?:[nN][º°oO.]*\s?)?\d+(?:\.\d+)*(?:-\d{1,3})?(?:/\d{2,4})?(?![\d/])")
CLS = r"(?:(?:AgRg|AgInt|EDcl|ED|AgR|QO|MC|TP|EREsp|ERR|E-ED|E)\s?(?:n[oa]s?|-|em)?\s?)*(?:REsp|AREsp|RMS|RHC|HC|MS|CC|Ag|RE|ARE|AI|ADI|ADC|ADPF|Rcl|Pet|AP|Inq|RR|AIRR|RO|ROT|ED|Ap|APn|SS|SL|MI|IF|Ext)"
case = re.compile(r"\b" + CLS + r"[ \-]?(?:n[º°o.]*\s?)?\d[\d.]{2,}(?:[-/][A-Z]{2})?(?:-\d+\.\d{4}\.\d\.\d{2}\.\d{4})?\b|\b\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}\b|\bSúmula(?: Vinculante)?\s+(?:n[º°o.]*\s?)?\d+(?:[/ ]+(?:d[oa]\s+)?(?:STF|STJ|TST))?|\bOJ\s+(?:n[º°o.]*\s?)?\d+(?: da SB?DI-[12I]+)?|\bTema\s+(?:n[º°o.]*\s?)?\d+(?: d[ao] (?:STF|STJ|repercussão geral))?")
# Medida Provisória: any case, dotted or plain digits, a reissue number (2.164-41) before an optional year (FLAG-20238)


def terminal_order(text, nodes):
    # Quoted publication instructions may precede the ruling or be followed
    # by further reasons. Keep short adjacent service lines in a real signoff.
    for i, node in enumerate(nodes):
        if node['kind'] != 'signature' or not node['marker'].startswith('Publique-se'):
            continue
        tail = text[node['start']:node['end']].lstrip()[len(node['marker']):]
        lines = re.split(r'<br>|\n', tail)
        if (any(n['kind'] == 'operative' for n in nodes[i+1:])
                or any(len(line.split()) > 8 for line in lines)):
            node['kind'] = 'reasoning'
            # The immediately preceding disposition is also part of the
            # quotation. Do not reclassify an earlier ACÓRDÃO masthead.
            if (i and nodes[i-1]['kind'] == 'operative'
                    and re.match(r"(?:\d{1,2}\.[ \t]*)?" + DISPOSITION, nodes[i-1]['marker'])):
                nodes[i-1]['kind'] = 'reasoning'


_QUOTED = re.compile(r"(?:" + sp("EMENTA") + r"\b|(?:\d{1,2}\.[ \t]*)?" + DISPOSITION + r")")
_LINE_END = re.compile(r"(?i)(?:<br\s*/?>|[ \t\n\xa0])+\Z")


def marker_filter(text):
    """A headnote or disposition formula right after a line that ends with a colon is quoted (the ementa or ruling
    of another court introduced by "assim ementado:", "nos seguintes termos:"), not a section of this decision."""
    def allowed(pos):
        m = re.match(r"[ \t]*", text[pos:pos + 40])
        if not _QUOTED.match(text, pos + m.end()):
            return True
        before = text[max(0, pos - 400):pos]
        before = before[:len(before) - len(_LINE_END.search(before)[0])] if _LINE_END.search(before) else before
        return not before.endswith(":")
    return allowed


FAM = {"terminal_order": terminal_order, "marker_filter": marker_filter, "name": "BR", "courts": ["br-stj", "br-tst", "br-stf", "br-stm"], "rules": rules, "leg": leg, "case": case}
