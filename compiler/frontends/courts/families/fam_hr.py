"""Croatia: Vrhovni sud, Visoki prekrsajni, Visoki upravni, Visoki trgovacki, Ustavni sud."""
import re
from .jx import Rule, sp
L = r"^[ \t]*"
OPW = "|".join(sp(w) for w in ("presudio je", "riješio je", "presudila je", "riješila je", "odlučio je", "presudu", "rješenje", "odluku"))
rules = [
    Rule("operative", L + r"(?:" + OPW + r")[ \t]*:?[ \t]*$", "first", flags=re.M | re.I),
    Rule("operative", r"(?:" + "|".join(sp(w) for w in ("presudio je", "riješio je", "presudila je", "riješila je")) + r")", "first", unless=("operative",)),
    Rule("reasoning", L + r"(?:" + sp("Obrazloženje") + r")[ \t]*:?[ \t]*$", "first", flags=re.M | re.I),
    Rule("signature", L + r"(?:U Zagrebu,? (?:dana )?\d{1,2}\. ?[a-zćčšžđ]+ \d{4}\.?|Zagreb, \d{1,2}\. ?[a-zćčšžđ]+ \d{4}\.?|Predsjedni(?:k|ca) vijeća:?|Suda?c:?|Sutkinja:?|PREDSJEDNI(?:K|CA)\b)[^\n]{0,60}$", "first", after=0.7),
    Rule("opinion", L + r"(?:IZDVOJENO MIŠLJENJE|Izdvojeno mišljenje)[^\n]{0,80}$", "all"),
    Rule("note", L + r"(?:Uputa o pravnom lijeku|UPUTA O PRAVNOM LIJEKU|Dostaviti|DNA:|DOSTAVITI)[ \t]*:?[^\n]{0,40}$", "first", after=0.6),
]
TRIG = re.compile(r"\b(?:čl\.|član(?:ak|ka|ku|kom|cima|aka)|st\.|Zakon[au]?|Narodne novine|NN|broj:?|Rev|Revr|Kž|Gž|Usž|Pž|U-I+)\b")
ACT = r"(?:\s+(?:[A-ZČĆŠŽĐ]{2,8}(?:-a|-u|/\d{2})?|(?:Ustava|Zakona|Ustavnog zakona|Zakonika|Pravilnika|Uredbe|Konvencije)\b[^\n,;()]{0,80}))?"
leg = re.compile(r"(?:čl\.|član(?:ak|ka|ku|kom|cima|aka))\s?\d+[a-z]?\.?(?:\s?(?:st\.|stav(?:ak|ka|ku|kom))\s?\d+\.?)?(?:\s?(?:t\.|toč\.|točk[aeiu])\s?\d+\.?)?(?:(?:,| i| te| u vezi s?a?)\s+(?:čl\.|člank[aou]m?\s)?\s?\d+[a-z]?\.?(?:\s?st\.\s?\d+\.?)?)*" + ACT
                 + r"|(?:Narodne novine|NN),?\s?(?:br(?:oj|\.)?:?\s?)?\d+/\d{2,4}\.?(?:,\s?\d+/\d{2,4}\.?)*", re.I)
case = re.compile(r"\b(?:Rev(?:r|t|d)?(?:-x)?|Kž(?:m|zz)?|Kr|Gž(?:n|r|x)?|Gzz|Us(?:ž|I|II)?|Usoz|Pž|Jž|Ppž|Fpž|Su|U-I{1,3}[A-Za-z]{0,3}|Zk|P|K|Kv|Kzz|Ur)[ \-]\s?(?:x\s)?\d+/\d{2,4}(?:-\d+)?\b|\bECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Za-z0-9._]+|\bzahtjev(?:a|u)? br(?:oj|\.)\s?\d+/\d{2}\b")
FAM = {"name": "HR", "courts": ["hr-vsrh", "hr-vps", "hr-vus", "hr-vts", "hr-usrh"], "rules": rules, "leg": leg, "case": case}
