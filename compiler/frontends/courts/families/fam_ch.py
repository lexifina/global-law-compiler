"""Switzerland: Bundesgericht, Bundesverwaltungsgericht (de, fr, it; new files are one line, so every rule is in-line)."""
import re
from .jx import Rule, sp
B = r"(?:^|(?<=[\s.:;)]))"
rules = [
    Rule("operative", B + r"(?:Demnach (?:erkennt|beschliesst|verfügt|entscheidet|wird (?:erkannt|verfügt|beschlossen))[^:]{0,120}:|Demnach wird erkannt ?:?|Das Bundes(?:verwaltungs)?gericht erkennt ?:|(?:erkennt|beschliesst|verfügt) das Bundes(?:verwaltungs)?gericht ?:|[Pp]ar ces motifs(?:,\s+le Tribunal fédéral,(?=\s+1\.(?:-|\s))|,?[^:]{0,120}:)|[Pp]er questi motivi,?[^:]{0,120}:|le Tribunal (?:administratif )?fédéral (?:prononce|ordonne|décide) ?:|il Tribunale (?:amministrativo )?federale (?:pronuncia|decide|ordina) ?:)", "last", flags=0),
    Rule("procedure", B + r"(?:Sachverhalt ?:|Faits ?:|Fatti ?:|En fait ?:|In fatto ?:|(?:stellt|hat) (?:das Bundes(?:verwaltungs)?gericht )?(?:fest|festgestellt)[ ,:]|nach Einsicht\b|vu ?:|visto ?:|Ritenuto in fatto ?:)", "first", flags=0),
    # FX5: older decisions (ocl-bger) print no "Sachverhalt:": the facts open at "hat sich ergeben:" or at the first
    # facts letter "A.-" before the considerations; without them the header held the facts.
    Rule("procedure", B + r"(?:hat sich ergeben ?:|(?:il )?résulte des faits suivants ?:|(?=A\.\s?-\s+[A-ZÄÖÜÉÈÀ0-9]))"
         r"(?=[\s\S]*?(?:in Erwägung|Erwägungen ?:|[Cc]onsidérant|[Cc]onsiderando|[Ee]n droit|Diritto))", "first", flags=0,
         unless=("procedure",)),
    Rule("reasoning", B + r"(?:(?:zieht|und) in Erwägung[ ,:]|in Erwägung,|Erwägungen ?:|Aus den Erwägungen ?:|[Cc]onsidérant en (?:fait et en )?droit ?:|[Cc]onsidérant ?:|[Ee]n droit ?:|Droit ?:|Extrait des considérants ?:|[Cc]onsiderando in diritto ?:|[Cc]onsiderando ?:|Diritto ?:|[Ii]n diritto ?:)", "first", flags=0),
    Rule("signature", B + r"(?:(?:Lausanne|Luzern|Lucerne|Lucerna|Losanna|Bern|Berne|St\. Gallen|Saint-Gall|San Gallo)(?:, (?:den|le|il|li))? \d{1,2}(?:\.|er)? ?[A-Za-zéûä]+ \d{4}|Im Namen de[sr] [^\n]{0,120}?Bundesgerichts?|Au nom de la [^\n]{0,120}?Tribunal fédéral|In nome della [^\n]{0,120}?Tribunale federale)", "last", flags=0, after=0.7),
    Rule("note", B + r"(?:Rechtsmittelbelehrung ?:|Indication des voies de droit ?:|Rimedi giuridici ?:|Versand ?:|Expédition ?:|Data di spedizione ?:)", "first", flags=0, after=0.7),
]
TRIG = re.compile(r"\b(?:Art\.|art\.|§|SR|RS|BGE|ATF|DTF|BVGE|ATAF|Urteil(?:e|s)?|arrêts?|sentenz[ae]|E\.|consid\.)(?=\s)")
SUB = r"(?:\s?(?:Abs\.|Ziff\.|lit\.|Bst\.|Satz|al\.|let\.|ch\.|cpv\.|lett\.|n\.|cifra|phr\.)\s?[\da-z]+(?:bis|ter|quater)?)*"
# act abbreviation after the article number. After an article word (des, du, della ...) it must carry at least two
# capitals (des StGB, de la LTF, della Cost.), so a common noun ("des Gesetzes", "des Zürcher ...") is not taken
# as the act; without an article word the token is taken as before (Cst, CP, StGB).
_ART = r"(?:des |der |du |de la |de l.|della |del |dell.)"
_AB2 = r"(?:[A-Z](?=[A-Za-zÄÖÜäöüé]{0,9}[A-ZÄÖÜ])[A-Za-zÄÖÜäöüé]{1,10}(?:/[A-Z]{2})?|Cst\.|Cost\.)"
_AB1 = r"(?:[A-Z][A-Za-zÄÖÜäöüé]{1,10}(?:/[A-Z]{2})?|Cst\.|Cost\.)"
ABK = r"(?:\s+(?:" + _ART + _AB2 + r"|" + _AB1 + r")(?=[\s,;.)\]]))?"
# article number with a letter or a Latin suffix; the complete Latin word is tried first (305bis, not 305b)
LAT = r"(?:bis|ter|quater|quinquies|sexies|septies|octies|novies|decies)"
# a single printed capital letter is part of the number when it is delimited (art. 7B al. 4 LaLCR, FLAG-20233);
# a capital that starts a glued word is not (Art. 172Cpp stays art. 172)
ANUM = r"\d+(?:ff\.|" + LAT + r"|[a-z]" + LAT + r"?|[A-Z](?![A-Za-zÄÖÜäöüéèàç]))?"
leg = re.compile(r"\b[Aa]rt\.\s?" + ANUM + SUB + r"(?:(?:,| und| et| e| ss?\.?| ff?\.| i\.\s?V\.\s?m\.| en relation avec| in relazione con| in Verbindung mit)\s+(?:[Aa]rt\.\s?)?" + ANUM + SUB + r")*" + ABK
                 + r"|§\s?" + ANUM + SUB + ABK + r"|\b(?:SR|RS)\s\d{3}(?:\.\d+)+")
# a reporter citation keeps its page (S./p.) and a series of further volumes after ";" in one span, also when the
# consideration number is typeset on the next line or after a blank line (FLAG-20253/20254: "132 II 342 E.\n2.1 S. 346")
_PG = r"(?:\s(?:S\.|p\.)\s?\d+)?"
case = re.compile(r"\b(?:BGE|ATF|DTF)\s\d{2,3}\s[IVab]{1,3}\s\d+(?:\s(?:E\.|consid\.)\s*[\d.]+[a-z]?)?" + _PG
                  + r"(?:;\s\d{2,3}\s[IVab]{1,3}\s\d+(?:\s(?:E\.|consid\.)\s*[\d.]+[a-z]?)?" + _PG + r")*"
                  + r"|\b(?:BVGE|ATAF|DTAF)\s\d{4}/\d+|\b\d[A-Z]_\d+/\d{4}\b|\b\d[A-Z]\.\d+/\d{4}\b|\b[A-F]-\d{1,5}/\d{4}\b|\b[A-Z]{1,2}\s\d+/\d{2}\b|\bECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Za-z0-9._]+|\b(?:Pra|ZBl|SJ|RDAF|JdT|SVR|RtiD)\s\d{2,4}\s(?:[IVX]+\s)?(?:Nr\.\s?\d+|S\.\s?\d+|p\.\s?\d+|\d+)")
FAM = {"name": "CH", "courts": ["ch-bger", "ch-bvger"], "rules": rules, "leg": leg, "case": case}
