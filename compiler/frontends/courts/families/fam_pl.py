"""Poland: Naczelny Sad Administracyjny, Trybunal Konstytucyjny."""
import re
from .jx import Rule, sp
L = r"^[ \t]*"
rules = [
    Rule("operative", L + r"(?:#+ )?(?:SENTENCJA|Sentencja)[ \t]*$", "first"),
    Rule("operative", r"(?:p ?o ?s ?t ?a ?n ?a ?w ?i ?a|o ?r ?z ?e ?k ?a) ?:", "first", unless=("operative",)),   # in-line: pl-tk texts have no line breaks
    Rule("reasoning", L + r"(?:#+ )?(?:UZASADNIENIE|Uzasadnienie)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", r"U ?Z ?A ?S ?A ?D ?N ?I ?E ?N ?I ?E", "first", unless=("reasoning",)),
    Rule("opinion", r"(?:Zdanie odrębne|ZDANIE ODRĘBNE)\s*(?=sędzi)", "all"),
    Rule("signature", r"(?<=[.\n])(?:Z (?:tych|powyższych|przedstawionych) względów|Mając powyższe na uwadze)[^.]{0,200}(?:postanowił|orzekł)[^.]{0,60}\.", "last", after=0.6),
]
TRIG = re.compile(r"\b(?:art\.|§|ustaw[ayęi]|Dz\. ?U\.|sygn\.|wyrok|uchwał[aęy]|postanowieni[ea])\b", re.I)
leg = re.compile(r"art\.\s?\d+[a-z]?(?:\s?(?:§|ust\.|pkt|lit\.|zd\.)\s?\d*[a-z]?)*(?:(?:,| i| oraz| w zw(?:iązku|\.) z)\s+(?:art\.\s?)?\d+[a-z]?(?:\s?(?:§|ust\.|pkt|lit\.)\s?\d*[a-z]?)*)*(?:\s+(?:ustawy|Konstytucji|k\.p\.a\.|p\.p\.s\.a\.|k\.c\.|k\.p\.c\.|k\.k\.|k\.p\.k\.|Kodeksu|Ordynacji|rozporządzenia)[^\n,;()]{0,90})?|Dz\.\s?U\.(?:\s+z\s+\d{4}\s?r\.)?(?:\s+Nr\s+\d+)?,?\s+poz\.\s+\d+", re.I)
case = re.compile(r"\b(?:sygn\.(?:\s+akt)?\s+)?(?:[IVX]+\s+)?(?:[A-Z]{1,4}(?:/[A-Za-z]{2,3})?|[A-Z][a-z]{1,2})\s+\d+/\d{2,4}\b|\b[KPSU][a-z]?\s?\d+/\d{2}\b|\bOTK(?: ZU)?[^,;\n]{0,40}poz\.\s?\d+|\bECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Za-z0-9._]+")
FAM = {"name": "PL", "courts": ["pl-nsa", "pl-tk"], "rules": rules, "leg": leg, "case": case}
