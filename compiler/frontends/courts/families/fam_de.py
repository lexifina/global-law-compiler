"""Germany, federal courts: BGH, BVerwG, BFH, BVerfG, BAG, BSG."""
import re
from .jx import Rule, sp
L = r"^[ \t\f]*(?:#{1,4} )?"
rules = [
    Rule("headnote", L + r"(?:Amtlicher )?(?:Leitsatz|Leitsätze|Orientierungssatz|Orientierungssätze)[ \t]*:?[ \t]*$", "first"),
    Rule("operative", L + r"(?:" + sp("Tenor") + r")[ \t]*:?[ \t]*$", "first"),
    Rule("operative", r"(?:(?:für Recht erkannt|beschlossen|entschieden) ?:|für Recht erkannt[ \t]*[;.!},][ \t]*$"
         # OCR of the formula in the held 20th-century transcriptions (FX6): "erkannts", "erkannt =", "erkannt; | u u"
         r"|für Recht erkannt(?:[sez]|[ \t]*[=?;:.,|])?(?:[^\w\n]|\b\w{1,2}\b)*$"
         # "Tir Recht erkannt:", "für! Recht erkannt! --", "beschlossen;" (FX6)
         r"|(?<![\w])[FfT][üuiÜ]r!?[ \t]+[RrKk]?echt[ \t]+erkannt(?:[sezr]|[ \t]*[=?;:.,|!])(?:[^\w\n]|\b\w{1,2}\b)*$"
         r"|^[ \t]*(?:Recht[ \t]+)?erkannt[ \t]*[;:!][^\w\n]*$|beschlossen[ \t]*;[ \t]*$"
         # the formula hyphenated over a line: "einstimmig be-\nschlossen:" (FX6)
         r"|(?:(?<=be-\n)|(?<=be- \n)|(?<=be-\n\n))[ \t]*schlossen[ \t]*:|beschlossen[ \t]*![ \t]*$"
         # any short OCR line ending in "erkannt" plus noise ("für decht erkannt:", "Xecht erkannt;", "für Recht erkanntı")
         r"|^(?=[^\n]{0,32}$)[^\n]{0,14}?\berkannt(?![.,][ \t]*$)(?:[sıi]{1,3}\b)?(?:[^\w\n]|\b\w{1,2}\b)*$"
         # the OCR of "erkannt" itself garbled on the formula line: "für Recht erkanats" (FX12, TRIAGE2 class C)
         r"|^(?=[^\n]{0,32}$)[ \t\f]*[FfT][üuiÜ][rn]!?[ \t]+[^\W\d_]{0,2}e[^\W\d_]{1,3}t[ \t]+erk[ae]n[^\W\d_]{1,4}(?:[^\w\n]|\b\w{1,2}\b)*$)",
         "first", unless=("operative",)),
    Rule("procedure", L + r"(?:" + sp("Tatbestand") + r"|Sachverhalt)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", L + r"(?:" + sp("Entscheidungsgründe") + "|" + sp("Gründe") + r"|Aus den Gründen)[ \t]*[:.]?[ \t]*$"
         r"|" + L + r"Gr[üu]nde[zs5:;.,]{1,3}[ \t]*$"   # OCR "Gründezs", "Gründe;" (FX6)
         # FX12 (TRIAGE2 class C): "G_r_ü_n_ d_e" (letter-spaced with underscores), "gründe >" (OCR case and trailing
         # junk), "1      Gründe" (a margin number printed beside the heading)
         r"|" + L + r"(?:\d{1,3}[ \t]{2,})?[Gg][ _ ]{0,2}r[ _ ]{0,2}[üu][ _ ]{0,2}n[ _ ]{0,2}d[ _ ]{0,2}e"
         r"[ \t]*[^\w\n]{0,3}[ \t]*$", "first"),
    Rule("opinion", L + r"(?:Abweichende Meinung|Sondervotum)[^\n]{0,120}$", "all"),
    Rule("note", L + r"(?:Rechtsmittelbelehrung|Rechtsbehelfsbelehrung|Vorinstanz(?:en)?|Fundstellen?|Verfahrensgang)[ \t]*:?[^\n]{0,60}$", "first", after=0.5),
]
TRIG = re.compile(r"(?:§|\bArt\.|\bGesetz\b|\bBGBl\b|\bUrteil(?:e|s)? vom\b|\bBeschluss(?:es)? vom\b|\bBGHZ\b|\bBVerfGE\b|\bjuris\b|\bAz\.)")
# bounded white space: spaces or tabs with at most one line break (a wrapped line and its indent), never a blank line
WS = r"(?:[ \t]{0,12}\n[ \t]{0,16}|[ \t]{0,12})"   # hanging indent up to 16 after a line break (FLAG-40171)
WS1 = r"(?:[ \t]{0,12}\n[ \t]{0,16}|[ \t]{1,12})"   # at least one space, at most one line break; hanging indent up to 16 (FLAG-40171)
SUB = r"(?:" + WS + r"(?:Absatz|Abs\.?|Satz|S\.|Nummer|Nr\.?|Halbsatz|Halbs\.?|Hs\.?|Buchstabe|Buchst\.?|lit\.|Alt\.?|Var\.?|UAbs\.?)" + WS + r"[\da-z]+(?![\w]))*"
ABK = r"(?:" + WS1 + r"(?:der|des|dieses)\s+[A-ZÄÖÜ][A-Za-zÄÖÜäöüß\-]{2,40}(?:gesetz(?:es|buchs?)?|ordnung|verordnung|richtlinie)(?![^\W\d_])|" + WS1 + r"(?!Art(?:ikel|\.|\s)|(?:Satz|Absatz|Abs|Nummer|Nr|Halbsatz|Halbs|Hs|Buchstabe|Buchst|UAbs|Alt|Var|S)\b)[A-ZÄÖÜ][A-Za-zÄÖÜäöü]{1,14}(?![^\W\d_])(?:\s[IVX]{1,4}\b)?(?:\s(?:a\.\s?F\.|n\.\s?F\.))?)?"
leg = re.compile(r"§§?" + WS + r"\d+[a-z]?" + SUB + r"(?:(?:,| und| bis| oder| ff\.| f\.| i\.\s?V\.\s?m\.| in Verbindung mit)\s+(?:§§?\s?)?\d+[a-z]?" + SUB + r")*" + ABK
                 + r"|\bArt(?:ikel|\.)" + WS + r"\d+[a-z]?" + SUB + r"(?:(?:,| und| i\.\s?V\.\s?m\.)\s+(?:Art\.\s?)?\d+[a-z]?" + SUB + r")*" + ABK
                 + r"|\bBGBl\.?\s?(?:I{1,3}|\d{4})\s?(?:,|S\.|Nr\.)\s?\d+")
case = re.compile(r"\b(?:[IVX]{1,4}|\d{1,2})[a-z]?\s(?:ZR|ZB|ZA|ARZ?|StR|ARs|Bv[A-Z]|AZR|AZB|ABR|AZN|AZA|R|B|S|K|C|CN|BN|A|VR|P|PB|WB|WD|D|KR|AS|GS)(?:\s?\([A-Za-z]{1,8}\))?\s\d+[/.]\d{2,4}\b"
                  r"|\bB\s\d{1,2}[a-z]?\s[A-Z]{1,3}\s\d+/\d{2}\s[A-Z]{1,2}\b|\b(?:GrS|GmS-OGB|KZR|KVR|EnVR|RiZ|AnwZ|NotZ|StB|AK)\s?(?:\([A-Za-z]+\)\s)?\d+/\d{2,4}\b"
                  r"|\b(?:BGHZ|BGHSt|BVerfGE|BVerfGK|BVerwGE|BFHE|BAGE|BSGE|BStBl\.?\s?I{1,3}|NJW(?:-RR)?|NVwZ(?:-RR)?|NZA(?:-RR)?|NStZ(?:-RR)?|DStR|BFH/NV|GRUR|WM|ZIP|MDR|FamRZ|DVBl|DÖV|SozR\s[\d\-]+|Slg\.)\s\d{1,4},\s?\d+"
                  r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+|\b[CT][\-‑]\d+/\d{2}\b")

# A new court masthead followed by a correction after the lower-instance
# record is a separate attachment, not part of either the record or the
# original operative part. Keep the printed order heading in the attachment.
_APPENDED = re.compile(L + r"BUNDESGERICHTSHOF[ \t]*\n[ \t]*BESCHLUSS[ \t]*$", re.M)
_ORDER = re.compile(L + r"beschlossen[ \t]*:[ \t]*$", re.M)
_PAGE = re.compile(r"(?m)^\f[ \t]*(\d{1,4})[ \t]*\n[ \t\n]*\Z")
# FX12 (TRIAGE2 class C): "Von Rechts wegen" closes the tenor of a judgment; where no reasons heading is printed or read
# (OCR: "2 TLE", nothing), the reasons begin on the next line that holds a word.
_VRW = re.compile(r"(?m)^[ \t\f]*[-–—]?[ \t]*(?:[A-Za-z]{0,6}[ \t:]*)?Von[ \t]+Rechts[ \t]+wegen[ \t.!\-–—]*$")
_WORDLINE = re.compile(r"(?m)^[^\n]*[^\W\d_]{4}")


def terminal_order(text, nodes):
    for i in range(len(nodes) - 1, -1, -1):
        cur = nodes[i]
        if cur["kind"] != "operative" or any(n["kind"] in ("reasoning", "procedure") for n in nodes[i + 1:]):
            continue
        m = _VRW.search(text, cur["start"], cur["end"])
        w = m and _WORDLINE.search(text, m.end() + 1, cur["end"])
        if w and cur["end"] - w.start() >= 300 and re.search(r"[^\W\d_]{4}[^\n]*[.;:][ \t]*(?:\n|$)", text[w.start():cur["end"]]):
            nodes.insert(i + 1, dict(kind="reasoning", start=w.start(), end=cur["end"], marker=""))
            cur["end"] = w.start()
    for i in range(len(nodes) - 1, 0, -1):
        cur, prev = nodes[i], nodes[i-1]
        if cur["kind"] not in ("reasoning", "procedure"):
            continue
        page = _PAGE.search(text, prev["start"], cur["start"])
        if page:
            prev["end"] = page.start(1)
            nodes.insert(i, dict(kind="furniture", start=page.start(1), end=cur["start"], marker=""))
    tail = nodes[-1]
    if tail["kind"] == "note":
        mast = _APPENDED.search(text, tail["start"])
        order = mast and _ORDER.search(text, mast.end())
        if order:
            tail["end"] = mast.start()
            nodes.append(dict(kind="header", start=mast.start(), end=order.start(), marker=""))
            nodes.append(dict(kind="annex", start=order.start(), end=len(text), marker=order.group().strip()))


FAM = {"terminal_order": terminal_order, "name": "DE", "courts": ["de-bgh", "de-bverwg", "de-bfh", "de-bverfg", "de-bag", "de-bsg"], "rules": rules, "leg": leg, "case": case}
