"""Citation patterns. br-tst and hr-vsrh: copied unchanged from glc-f-courts
(compiler/frontends/courts/families/fam_br.py, fam_hr.py and jx.py at commit 942af73)."""
import re

# A printed ECLI that runs on past the grammar (an attached "-st.2", "_x", or an ordinal longer than
# 25 characters) is not matched at all: a prefix of it may name another decision (FLAG-40155).
# Abstain, never cut. A sentence stop after the token stays outside.
ECLI_END = r"(?!\.?[-_A-Za-z0-9])"
ECLI = re.compile(r"\bECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{0,24}[A-Za-z0-9]" + ECLI_END)
BR_CLS = r"(?:(?:AgRg|AgInt|EDcl|ED|AgR|QO|MC|TP|EREsp|ERR|E-ED|E)\s?(?:n[oa]s?|-|em)?\s?)*(?:REsp|AREsp|RMS|RHC|HC|MS|CC|Ag|RE|ARE|AI|ADI|ADC|ADPF|Rcl|Pet|AP|Inq|RR|AIRR|RO|ROT|ED|Ap|APn|SS|SL|MI|IF|Ext)"
BR_ACT = r"(?:,?\s+(?:d[aoe]s?\s+)?(?:Constituição(?: Federal| da República)?|CF(?:/\d{2,4})?|CLT|CPC(?:/\d{2,4})?|CPP|CPM|CPPM|CTN|CDC|CC(?:/\d{2,4})?|CP\b|Código [A-Za-zçãéí ]{3,40}?(?=[,;.)\n]| e | que )|Lei(?: Complementar)?\s+(?:n[º°o.]*\s?)?[\d.]+(?:/\d{2,4})?|Decreto(?:-Lei)?\s+(?:n[º°o.]*\s?)?[\d.]+(?:/\d{2,4})?|RISTF|RISTJ|RITST|Regimento Interno[^\n,;()]{0,40}))?"
BR_LEG = re.compile(r"\b(?:arts?\.|artigos?)\s?\d+[\d.]*[º°]?(?:-[A-Z])?(?:,?\s?(?:§+\s?\d+(?:\.?[º°])?(?:-[A-Z](?!\w))?|(?:§+|parágrafo único|par\. ún\.|inc(?:iso|\.)|caput|al(?:ínea|\.))\s?[\dºIVXLa-z\"]*))*(?:(?:,| e| c/c)\s+(?:arts?\.\s?)?\d+[\d.]*[º°]?(?:-[A-Z])?(?:,?\s?(?:§+\s?\d+(?:\.?[º°])?(?:-[A-Z](?!\w))?|(?:§+|inc(?:iso|\.)|caput)\s?[\dºIVXL]*))*)*" + BR_ACT
                 + r"|\bLei(?: Complementar)?\s+(?:n[º°o.]*\s?)?\d[\d.]*/\d{2,4}|\bDecreto(?:-Lei)?\s+(?:n[º°o.]*\s?)?\d[\d.]*/\d{2,4}|\bEmenda Constitucional\s+(?:n[º°o.]*\s?)?\d+(?:/\d{2,4})?|\b(?i:Medida Provisória\s+(?:n[º°o.]*\s?)?\d+(?:\.\d+)*(?:-\d+)?(?:/\d{2,4})?)(?![\w/-]|\.\d)")
BR_CASE = re.compile(r"\b" + BR_CLS + r"[ \-]?(?:n[º°o.]*\s?)?\d[\d.]{2,}(?:[-/][A-Z]{2})?(?:-\d+\.\d{4}\.\d\.\d{2}\.\d{4})?\b|\b\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}\b|\bSúmula(?: Vinculante)?\s+(?:n[º°o.]*\s?)?\d+(?:[/ ]+(?:d[oa]\s+)?(?:STF|STJ|TST))?|\bOJ\s+(?:n[º°o.]*\s?)?\d+(?: da SB?DI-[12I]+)?|\bTema\s+(?:n[º°o.]*\s?)?\d+(?: d[ao] (?:STF|STJ|repercussão geral))?")
HR_ACT = r"(?:\s+(?:[A-ZČĆŠŽĐ]{2,8}(?:-a|-u|/\d{2})?|(?:Ustava|Zakona|Ustavnog zakona|Zakonika|Pravilnika|Uredbe|Konvencije)\b[^\n,;()]{0,80}))?"
HR_LEG = re.compile(r"(?:čl\.|član(?:ak|ka|ku|kom|cima|aka))\s?\d+[a-z]?\.?(?:\s?(?:st\.|stav(?:ak|ka|ku|kom))\s?\d+\.?)?(?:\s?(?:t\.|toč\.|točk[aeiu])\s?\d+\.?)?(?:(?:,| i| te| u vezi s?a?)\s+(?:čl\.|člank[aou]m?\s)?\s?\d+[a-z]?\.?(?:\s?st\.\s?\d+\.?)?)*" + HR_ACT
                 + r"|(?:Narodne novine|NN),?\s?(?:br(?:oj|\.)?:?\s?)?\d+/\d{2,4}\.?(?:,\s?\d+/\d{2,4}\.?)*", re.I)
HR_CASE = re.compile(r"\b(?:Rev(?:r|t|d)?(?:-x)?|Kž(?:m|zz)?|Kr|Gž(?:n|r|x)?|Gzz|Us(?:ž|I|II)?|Usoz|Pž|Jž|Ppž|Fpž|Su|U-I{1,3}[A-Za-z]{0,3}|Zk|P|K|Kv|Kzz|Ur)[ \-]\s?(?:x\s)?\d+/\d{2,4}(?:-\d+)?\b|\bECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:\d{4}:[A-Za-z0-9.]{0,24}[A-Za-z0-9](?!\.?[-_A-Za-z0-9])|\bzahtjev(?:a|u)? br(?:oj|\.)\s?\d+/\d{2}\b")

# tr-danistay: acts by number ("2577 sayılı İdari Yargılama Usulü Kanunu'nun 49. maddesi"), the
# Constitution by article, and decisions by docket pair ("2019/123 E. , 2020/45 K.", "E:2019/1, K:2020/2").
TR_LEG = re.compile(r"\b\d{3,4} sayılı [^,.;\n]{0,80}?Kanun[a-zıüğşçö']*(?: \d+(?:/\d+)?\. madde[a-zıüğşçö]*)?"
                    r"|\bAnayasa[a-zıüğşçö']* \d+\. madde[a-zıüğşçö]*")
TR_CASE = re.compile(r"\b\d{4}/\d+ E\. ?, ?\d{4}/\d+ K\.|\bE:\s?\d{4}/\d+, ?K:\s?\d{4}/\d+")
ECLI_WHOLE = re.compile(rb"(?<![A-Za-z0-9])ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.]{1,25}(?![A-Za-z0-9])")

PATTERNS = {
    "br-tst": (("leg", BR_LEG), ("case", BR_CASE), ("case", ECLI)),
    "hr-vsrh": (("leg", HR_LEG), ("case", HR_CASE), ("case", ECLI)),
    "tr-danistay": (("leg", TR_LEG), ("case", TR_CASE)),
}


def find(court, text):
    """[(type, start, end)] in character offsets of text: every match of the court's patterns,
    longest first where two overlap (an overlapping shorter match is dropped)."""
    hits = []
    for typ, rx in PATTERNS.get(court, ()):
        for m in rx.finditer(text):
            s, e = m.start(), m.end()
            while e > s and text[e - 1] in " ,;": e -= 1
            if e > s and text[s:e].strip():
                hits.append((s, -(e - s), typ, e))
    out, last = [], -1
    for s, neg, typ, e in sorted(hits):
        if s >= last:
            out.append((typ, s, e)); last = e
    return out
