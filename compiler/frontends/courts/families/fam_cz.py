"""Czechia: Nejvyssi soud, Ustavni soud, Nejvyssi spravni soud."""
import re
from .jx import Rule, sp
L = r"^[ \t]*"


def SPACED(word):
    """The word letter-spaced only ("t a k t o"), never as a plain word of prose."""
    return r"[ \u00a0]".join(word)


rules = [
    Rule("operative", L + sp("takto") + r"[ \t]*:[ \t]*$", "first", flags=re.M | re.I),
    Rule("operative", r"(?<=\s)" + sp("takto") + r" ?:", "first", unless=("operative",)),
    # FX13 (R-CZ class cz-cz-reasons-caption-stru-n): "Stručné odůvodnění (§ 243f odst. 3 o. s. ř.):" opens the
    # reasons like "Odůvodnění:"; the section reference ("(§ 243f ...)", "podle § 243c ...") may stand on the next line.
    Rule("reasoning", L + r"(?:(?:" + sp("Stručné") + "|" + sp("STRUČNÉ") + r")[ \t\u00a0]{1,3}(?:" + sp("odůvodnění")
         + "|" + sp("Odůvodnění") + "|" + sp("ODŮVODNĚNÍ") + r")|" + sp("Odůvodnění") + "|" + sp("ODŮVODNĚNÍ")
         + r")(?:[ \t]*\n?[ \t]*(?:\(§[ \t]*\d[^()\r\n]{0,80}\)|podle[ \t]+§[ \t]*\d[^:\r\n]{0,80}))?[ \t]*[:.]?[ \t]*$",
         "first"),
    Rule("reasoning", r"(?<=\s)(?:" + sp("Odůvodnění") + r") ?:", "first", unless=("reasoning",)),
    # FX13: old cz-us texts print the letter-spaced cues without a colon: "O d ů v o d n ě n í ." at a line end after
    # the operative text ("Návrh se o d m í t á O d ů v o d n ě n í"), and "t a k t o" alone on its line or before the
    # operative text on the same line.
    Rule("reasoning", r"(?<=\s)" + SPACED("Odůvodnění") + r"[ \t]*[.:]?[ \t]*$", "first", unless=("reasoning",)),
    Rule("operative", L + SPACED("takto") + r"(?=[ \t]*$|[ \t]{2,}\S)", "first", unless=("operative",)),
    # FX13: "takto" after a comma without a space ("čj. 19 Co 2692/2007 - 613,takto:"), with spaces before the colon
    # ("t a k t o  :"), or after a comma ending its line without a colon ("..., takto\n", ", takto,\n")
    Rule("operative", r"(?:(?<=[\s,])" + sp("takto") + r"[ \t]*:|(?:(?<=, )|(?<=,))" + sp("takto") + r"[ \t]*,?[ \t]*$)",
         "first", unless=("operative",)),
    # FX13: newer cz-us texts caption the operative part "Výrok", often glued to its first word ("VýrokÚstavní ...")
    Rule("operative", L + r"Výrok(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]|[ \t]*:?[ \t]*$)", "first", unless=("operative",)),
    Rule("note", L + r"(?:" + sp("Poučení") + r")[ \t]*:[^\n]{0,200}$", "last", after=0.5),
    Rule("signature", L + r"V (?:Brně|Praze|Olomouci|Ostravě)(?: dne)? \d{1,2}\. ?(?:\d{1,2}\. ?|[a-zěščřžýáíéúů]+ )\d{4}[ \t]*$", "last", after=0.6),
    Rule("opinion", L + r"(?:Odlišné stanovisko|ODLIŠNÉ STANOVISKO)[^\n]{0,120}$", "all"),
]
TRIG = re.compile(r"(?:§|\bčl\.|\bzákon[aěu]?\b|\bSb\.|\bsp\. ?zn\.|\bč\. ?j\.|\bnález|\busnesení|\brozsud(?:ek|ku))", re.I)
leg = re.compile(r"§\s?\d+(?:[a-z]{1,2}(?![^\W\d_]))?(?:\s?(?:(?:odst\.|písm\.|bod)\s?[\da-z]+(?:\)|(?![^\W\d_]))|věta\s?(?:\d+|prvn[íé]|prv[áé]|druh[áéý]|třet[íí]|čtvrt[áéý]|pát[áéý]|šest[áéý]|sedm[áéý]|osm[áéý]|poslední|předposlední)(?![^\W\d_])))*(?:(?:,| a| až| ve spojení s)\s+§?\s?\d+(?:[a-z]{1,2}(?![^\W\d_]))?(?:\s?(?:odst\.|písm\.)\s?[\da-z]+(?:\)|(?![^\W\d_])))*)*(?:\s+(?:o\. ?s\. ?ř\.|s\. ?ř\. ?s\.|tr\. ?ř(?:ádu|\.)|tr\. ?zák(?:oníku|\.)|obč\. ?zák\.|o\. ?z\.|zákon[au]? (?:č\. ?\d+/\d{4} Sb\.(?:\s?m\.\s?s\.)?|o [^\n,;()]{3,80}(?<!\s)(?![^\W\d_]))|[a-zěščřžýáíéúů]+ho (?:zákoníku|řádu|zákona)|zákon[au]? o [^\n,;()]{3,80}(?<!\s)(?![^\W\d_])))?"
                 r"|čl\.\s?\d+[a-z]?(?:\s?odst\.\s?\d+)?(?:\s?písm\.\s?[a-z]\))?(?:\s+(?:Ústavy|Listiny(?: základních práv a svobod)?|Úmluvy(?:[^\n,;()]{0,60}(?<!\s)(?![^\W\d_]))?))?"
                 r"|(?:zákon[au]?|vyhlášk[ay]|nařízení(?: vlády)?)\s+č\.\s?\d+/\d{4}\s?Sb\.(?:\s?m\.\s?s\.)?|\bč\.\s?\d+/\d{4}\s?Sb\.(?:\s?m\.\s?s\.)?", re.I)
case = re.compile(r"\bsp\.\s?zn\.\s?(?:(?:Pl|I|II|III|IV)\.\s?)?ÚS(?:-st\.)?\s?\d+/\d{2,4}\b|\bsp\.\s?zn\.\s?\d+\s[A-Z][A-Za-z]{1,4}\s\d+/\d{2,4}\b|\bč\.\s?j\.\s?\d+\s[A-Z][A-Za-z]{1,4}\s\d+/\d{4}\s?-\s?\d+\b|\b\d{1,2}\s(?:Cdo|Tdo|Odo|Ads|Afs|As|Azs|Aps|Ao|Tz|Td|Nd|ICdo|NSČR)\s\d+/\d{4}(?:\s?-\s?\d+)?\b|\b(?:Pl\.|I\.|II\.|III\.|IV\.)\s?ÚS\s\d+/\d{2,4}\b|\bECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Za-z0-9._]+|\bč\.\s?\d+/\d{4}\sSb\.\s?(?:NSS|rozh\.)")
FAM = {"name": "CZ", "courts": ["cz-ns", "cz-us", "cz-nss"], "rules": rules, "leg": leg, "case": case}
