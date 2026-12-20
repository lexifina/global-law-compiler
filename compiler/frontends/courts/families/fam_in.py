"""India: Supreme Court (English judgments as reported in the Supreme Court Reports; the held text is the
reported text with its page running heads and margin letters, kept as printed)."""
import re
from .jx import Rule
L = r"^[ \t]*(?:[A-H][ \t]+)?"          # a margin letter (A-H) may open a reported line
JUR = r"(?:CIVIL|CRIMINAL|ORIGINAL|ADVISORY|SPECIAL|EXTRAORDINARY|APPELLATE)"
rules = [
    Rule("procedure", L + r"(?:" + JUR + r" ?){1,3}JURISDICTION[ \t]*:", "first"),
    Rule("reasoning", r"The (?:following )?(?:Judgments?|Orders?|Opinions?) of the C\S{2,5}t (?:was|were)\s+(?:delivered|pronounced)"
         # OCR and layout variants (FX6): "Tne", "Juctgment", "of the, Court", "court\nwas", "w~re", "de\\lvered", "of Subba Rao,
         # Wanchoo and Sikri, JJ. was I)\ndelivered by"; the delivery words then "by" or the line end
         r"|T[hn]e[\s.]+(?:following[\s.]+)?(?:J\s?\S{3,10}|[Oo]rders?|[Oo]pinions?)[\s.]+(?:(?:[Oo]f|for|o\S{1,3})[\s.]+[^\n]{0,60}?[\s.]+"
         r"|the[\s.]+C\S{2,6}[\s.]+)?w\S{1,4}[\s.]+(?:\S{1,3}\s+)?(?:d\S{3,10}|pronounced)(?=\s+by\b|[ \t]*:?[ \t]*(?:[A-H][ \t]*)?$)"
         # e-SCR: "Judgment / Order of the Supreme Court" then "Order" (or "Judgment") above the first paragraph
         r"|(?<=Judgment / Order of the Supreme Court\n)(?:Judgment|Order)[ \t]*$"
         r"|T[hn]e\s+judgment\s+of\s+the\s+[Cc]\S{2,5}t\s+was\s+delivered(?=\s+by\b)", "first"),
    Rule("reasoning", L + r"(?:JUDGMENT|J U D G M E N T|ORDER|O R D E R)[ \t]*:?[ \t]*$", "first", unless=("reasoning",)),
    # e-SCR: "Judgment / Order of the Supreme Court" then "Judgment" (or "Order") alone above the author's name (FX6)
    Rule("reasoning", L + r"(?:Judgment|Order)[ \t]*\n(?=[ \t]*[A-Z][A-Za-z.]*(?: [A-Z][A-Za-z.]*){0,4},? (?:C\. ?J\.(?: ?I\.)?|J\.)[ \t]*$)", "first", unless=("reasoning",)),
    Rule("reasoning", L + r"[A-Z][A-Za-z.]*(?: [A-Z][A-Za-z.]*){0,4},? (?:C\. ?J\.(?: ?I\.)?|J\.)[ \t]*$", "first", unless=("reasoning",)),
    # the judge's line run on into the text: "BHAGWATI, J.-These appeals", "DALVEER BHANDARI, J. 1. This appeal" (FX6)
    Rule("reasoning", L + r"[A-Z][A-Za-z.]*(?: [A-Z][A-Za-z.]*){0,4}, ?(?:C\. ?J\.|J\.)(?=[ \t]*[-—–:][ \t]*[A-Z]|[ \t]+(?:1|I)\.[ \t])",
         "first", unless=("reasoning",)),
    Rule("note", L + r"(?:[A-Z][\w.]*(?: [A-Z][\w.]*){0,4} )?(?:Appeals?|Petitions?|Writ [Pp]etitions?|Reference|Special [Ll]eave [Pp]etitions?)"
         r" (?:allowed|dismissed|disposed of|answered|partly allowed|allowed in part|rejected)\.?[ \t]*$", "last", after=0.7),
]
# a hyphenated suffix (43-A, 120-B, 1‑A, 32–R as printed, Devanagari २१-क) is part of the number;
# a capital-letter component (13(J), 12(A)) is part of the locator (FLAG-20213); a range (12-15) or a word (5-Appeal) is not
SUF = r"(?:[-\u2010\u2011\u2013](?:[A-Z]{1,3}(?![A-Za-z])|[\u0915-\u0939](?![\u0900-\u097F])))?"
NUM = r"\d+[A-Z]{0,3}" + SUF + r"(?:\s?\(\d+[A-Za-z]?\)|\s?\([a-z]{1,4}\)|\s?\([ivx]+\)|\s?\([A-Z]{1,2}\))*"
# whitespace inside an instrument name: horizontal spaces or one line break with its padding; a blank line
# (paragraph break, page furniture) ends the citation, so the locator keeps its own paragraph (FLAG-20219)
W = r"(?:[ \t]*\r?\n[ \t]*|[ \t]+)"
ACT = r"(?:" + W + r"of" + W + r"the" + W + r"(?:[A-Z][A-Za-z.'()\-]*" + W + r"){0,7}?(?:Act|Code|Constitution|Rules|Regulations?|Order)(?:" + W + r"of" + W + r"(?!19|20)[A-Z][A-Za-z]+(?:" + W + r"[A-Z][A-Za-z]+){0,3})?(?:,?" + W + r"(?:[IVXLC]+" + W + r"of" + W + r")?\d{4})?)?"
leg = re.compile(r"\b(?:[Ss]ections?|[Ss]s?\.|[Aa]rticles?|[Aa]rts?\.|[Rr]ules?|[Cc]lauses?|[Oo]rder)\s" + NUM
                 + r"(?:(?:,|\sand|\sor|\sto|\sread\swith)\s(?:(?:[Ss]ection|[Aa]rticle|[Rr]ule|[Ss]\.)\s)?" + NUM + r")*" + ACT)
case = re.compile(r"\b(?:19|20)\d{2}\sINSC\s\d+\b"
                  r"|\[(?:19|20)\d{2}\]\s(?:\d+\s)?S\.\s?C\.\s?R\.\s\d+"
                  r"|\((?:19|20)\d{2}\)\s\d+\sSCC\s\d+"
                  r"|\bA\.?\s?I\.?\s?R\.?\s(?:19|20)\d{2}\sS\.?\s?C\.?\s\d+"
                  r"|\b(?:Civil|Criminal)\sAppeals?\sNos?\.\s?\d+(?:\s?(?:-|to|and|&)\s?\d+)?\s?(?:of|/)\s?(?:19|20)\d{2}\b"
                  r"|\bECLI:[A-Z]{2}:[A-Za-z0-9.]{1,7}:\d{4}:[A-Za-z0-9._]+")
FAM = {"name": "IN", "courts": ["in-sc"], "rules": rules, "leg": leg, "case": case}
