# detector-id: refs engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, refs.py. It needs the rest of the engine to run.
"""Reference faults from resolved citations (ports refscan/ref_detectors dangling_ref, placeholder_ref, dead_fine; and
... / ... danglingRef, refToInactive, wrongReference).

danglingRef     the cited unit or subdivision is not in the cited act (only from not_found_in_act, never not_held), and a
                second check finds the label printed nowhere in the cited act, which is fully held with clean text
refToInactive   the cited unit is a repeal placeholder, or the cited act is repealed or expired, cited from operative text
                of an act in force
wrongReference  'as defined in X' where X does not define the term; 'subparagraph (b)' where subparagraphs are (i), (ii)

Precision (L15): a citation yields a fault only from operative text: not in a title, a quoted or amending text, an
amending or repealing instruction, a publisher note, a treaty, a transitional, commencement or dated one-off provision, a
preamble, or next to another act's name. SWITCH turns a kind off per drafting family where it cannot reach the gate.
"""
from __future__ import annotations

import json
import re
from datetime import date, timedelta

from lawlint.detectors.citations import AMEND
from lawlint.detectors.common import fault, label_style, unit_family

L15_VERSION = "L15.1"

# kind x drafting family: "on" | "strict" (refToInactive: only cites written after the target's repeal) | "off".
# Families from /data/lint/work/rows.json (fam). Missing family -> DEFAULT.
FAMILIES = ("ar", "cee", "cis", "cjk", "de", "en", "es", "fr", "it", "nl", "nordic", "other", "pt", "sea", "tfh")
# A kind is off for a drafting family where a read sample showed too many false alarms.
SWITCH = {
    "danglingRef": {f: "off" for f in FAMILIES},
    "refToInactive": {f: ("off" if f in ("ar", "cis", "cjk", "it", "pt", "sea", "tfh", "other") else "on")
                      for f in FAMILIES},
    "wrongReference": {f: "off" for f in FAMILIES},
}
DEFAULT = "off"
MIN_REPEAL_AGE = 180          # days between the target's repeal and the as-of date

QUOTED_TERM = re.compile(r'["“‘]([^"”’\n]{2,60})["”’]')
PENAL = re.compile(r"(?i)\b(?:offence|guilty|fine|penalty|imprisonment|přestup|pokut|contravenți|amend[ăa]|infraction|"
                   r"amende|sanction|Ordnungswidrig|Geldbuße|multa|infracción|infração)\w*")

# an act that is a treaty, or approves one (its articles are the treaty's)
TREATY = re.compile(r"(?i)convention|convenio|convenção|convenzione|conventie|konvention|übereinkommen|abkommen|"
                    r"vereinbarung|agreement|\baccord\b|acuerdo|acordo|accordo|overeenkomst|treaty|tratado|trattato|traité|"
                    r"verdrag|staatsvertrag|protocol|protokoll|memorandum of understanding|соглашени|конвенци|протокол|"
                    r"umow[aey] międzynarod|konwencj|úmluv|dohod[ay]\b|sporazum|споразум|egyezmény|megállapodás|"
                    r"sözleşme|anlaşma|antlaşma|협정|협약|조약|条約|協定|公約|اتفاقي|بروتوكول|معاهد|الموافقة على|"
                    r"perjanjian|konvensi|ratifi|traktat|sopimus|overenskomst|avtal|συμφων|σύμβαση|πρωτόκολλο|einigungsvertrag|"
                    r"smlouv|sdělení|výměn\w* dopis|exchange of letters|échange de lettres|canje de notas|notenwechsel|"
                    r"briefwisseling|memorand|association council|rada přidružení|assoziationsrat|conseil d'association|"
                    r"joint committee|gemischte[nr]? ausschuss|comité mixte|comisión mixta")
# transitional, temporary, saving, final, commencement provisions (heading or opening words)
TRANS = re.compile(r"(?i)transitional|transitory|temporary provision|savings?\b|commencement|entry into force|"
                   r"transitori|transitoire|transitória|transitorio|übergang|inkrafttreten|außerkrafttreten|entrée en vigueur|"
                   r"entrada en vigor|entrata in vigore|entrada em vigor|inwerkingtreding|overgang|переходн|"
                   r"вступлени\w* в силу|경과조치|경과규정|시행일|적용례|経過措置|施行期日|geçici|yürürlük|przejściow|"
                   r"wejści\w* w życie|přechodn|účinnost|prechodn|prijelazn|stupanj\w* na snagu|prehodn|átmeneti|"
                   r"hatálybalép|tranzitori|intrarea în vigoare|μεταβατικ|έναρξη ισχύος|ikraftträd|övergång|voimaantulo|"
                   r"siirtymä|ikrafttræd|overgangs|ikrafttredelse|üleminek|jõustumine|pereinam|įsigalio|pārejas|"
                   r"stāšan\w* spēkā|kalimtar|hyrj\w* në fuqi|انتقالي|مؤقت|peralihan|mulai berlaku|บทเฉพาะกาล|"
                   r"ใช้บังคับ|chuyển tiếp|hiệu lực thi hành|disposiciones? finales?|dispositions? finales?|"
                   r"schlussbestimmung|final provisions?")
# commencement or application wording in the sentence of the cite
INFORCE = re.compile(r"(?i)into force|into operation|en vigor|en vigueur|in kraft|in vigore|em vigor|in werking|"
                     r"вступа\w* в силу|утрачива\w* силу|시행한다|施行する|yürürlüğe|w życie|nabývá účinnosti|na snagu|"
                     r"hatályba|în vigoare|σε ισχύ|i kraft|voimaan|ikraft|jõustu|įsigalioja|stājas spēkā|يعمل به|"
                     r"berlaku|ใช้บังคับ|có hiệu lực|apply only|s'appliquent? jusqu|se aplicar[áa] hasta|gilt bis|"
                     r"até que|hasta que|jusqu'à ce que|until such time|pending the|fino a quando|bis zur (?:bildung|"
                     r"errichtung|bestellung|wahl)|totdat|do czasu|dokud|sve dok|până când|μέχρις ότου|tills|indtil|"
                     r"par (?:voie d[’']\s?)?ordonnances?|habilit[ée]|ermächtig\w* .{0,40}binnen|"
                     r"autorizad[oa] a (?:expedir|dictar)|delegad[oa]s? (?:al|en el) (?:gobierno|poder ejecutivo)")
# a dated or spent one-off: a period word with a year within 60 characters, or a preposition right before a date
_UNTIL = (r"until|till|up to|not later than|no later than|au plus tard|spätestens|a más tardar|entro e non oltre|"
          r"o mais tardar|uiterlijk|jusqu[’']?(?:au|à|en)|hasta(?: el)?|bis zum|bis (?:Ende|31)|fino al|até|tot en met|"
          r"до \d|do dnia|până la|έως|μέχρι|fram till|asti|indtil|inntil|frem til|kuni|sampai dengan|đến hết|ภายใน|"
          r"까지|までに|حتى")
_PERIOD = (r"year|año|jahr|année|anno|\bano\b|jaar|\bår\b|\brok\b|vuosi|évben|έτος|\bгод|años|jahre|années|anni|anos|jaren|period|campaign|programming|marketing year|financial year|"
          r"période|campagne|programmation|exercice|período|periodo|campaña|programación|ejercicio|zeitraum|"
          r"wirtschaftsjahr|programmplanungs|im jahr|für das jahr|im falle des jahres|anno|ano de|periode|период|"
          r"в \d{4} году|okres|roku \d|období|v roce|razdoblj|programozási|időszak|perioad|περίοδο|perioden|kausi|"
          r"perioodi|tahun anggaran|기간|期間|خلال|récolte|harvest|ernte|cosecha|vendemmia|colheita|skörd|befrist|"
          r"temporar|vorübergehend|tijdelijk|tillfällig|tymczasow|dočasn|übergangsweise|restructur|umstrukturierung|"
          r"reestructuraci|omstrukturer|kalenderår|calendar year|año natural|année civile|kalenderjahr|kalenderjaar|"
          r"anno solare|ano civil|rok kalendarzow|kalendářní rok|kalenterivuo")
_PREP = (r"before|prior to|after|between|during|from|avant le|après le|à compter du|antes del|a partir del|desde el|"
         r"vor dem|nach dem|ab dem|seit dem|prima del|dopo il|a decorrere dal|antes de|após|a partir de|vóór|vanaf|"
         r"после|przed dniem|od dnia|před|prije|nakon|înainte de|före den|efter den|ennen|jälkeen|sebelum|sesudah|"
         r"ก่อน|trước ngày|قبل|بعد")
PERIOD = re.compile(r"(?i)(?:" + _PERIOD + r")[^;\n]{0,60}?(?<!\d)(1[89]\d\d|20\d\d)(?!\d)")
UNTIL = re.compile(r"(?i)(?:(?:" + _UNTIL + r")[^;\n]{0,60}?|(?<!\w)(?:" + _PREP + r")\s+(?:\d{1,2}(?:st|nd|rd|th|er|º|°)?\.?\s*"
                   r"(?:de\s+)?(?:\w+\.?\s+(?:de\s+)?|\d{1,2}\.\s*))?)(?<!\d)(1[89]\d\d|20\d\d)(?!\d)")
DATED_ON = re.compile(r"(?i)(?<!\w)(?:on|le|am|el|il|em|op)\s+\d{1,2}(?:st|nd|rd|th|er|º|°)?\.?\s+(?:de\s+)?"
                      r"[^\W\d_]{3,}\.?\s+(?:de\s+)?(1[89]\d\d|20\d\d)(?!\d)")
YEAR_SPAN = re.compile(r"(?<![\d/])(1[89]\d\d|20\d\d)\s*[-–/]\s*(\d{2}|\d{4})(?![\d/])")
PREAMBLE = re.compile(r"(?i)^\W{0,4}(?:vu\b|visto|vista\b|considérant|considerando|having regard|whereas|gestützt auf|"
                      r"auf grund|aufgrund|in erwägung|gelet op|overwegende|на основании|руководствуясь|na podstawie|"
                      r"na základě|temeljem|na temelju|având în vedere|în temeiul|έχοντας υπόψη|με βάση|med stöd av|"
                      r"med hjemmel|under henvisning|بناء على|بعد الاطلاع|وبعد الاطلاع|menimbang|mengingat|"
                      r"tenendo conto|atteso|preso atto|vistos?\b)")
# a publisher's or editor's note, a veto message, an earlier version
NOTE = re.compile(r"(?i)\b(?:notas?\s*[:.]|notes?\s*[:.]|n\. ?d\. ?[lré]|anm\.|editor|redac|vet[oa]\w*|mensagem|"
                  r"contenido del anterior|texto anterior|redacción anterior|redação anterior|former(?:ly)?|previously|"
                  r"ehemalig|bisherig|précédent|ancienne? r|vorige|прежн|предыдущ|предишн|dotychczas|dosavadní|"
                  r"dosadašnj|korábbi|anteriormente|history\s*:|historique|\d{4},\s*c\.\s*\d+|SOR/\d+|DORS/\d+|"
                  r"المذكرة الإيضاحية|الإيضاحية|نصت المادة|قضت المادة|أما المادة|explanatory)\b")
BRACKET_NOTE = re.compile(r"(?i)derog|abrog|revog|repeal|aufgeh|weggefallen|mülga|ملغ|الغي|утрати|исключ|отмен|"
                          r"amend|modif|änder|wijzig|inserted|added|substitut|replaced|vigente|in force|en vigor|"
                          r"\d{1,2}\s*[./]\s*\d{1,2}\s*[./]\s*\d{2,4}|\bL\s?\d|\bO[JJ]\b|\bDOF\b|\bBOE\b|\bGG\b|BGBl|Sb\.|"
                          r"\bc\.\s?\d|\bs\.\s?\d|\bS\.I\.|\bno\.?\s?\d+ of \d{4}|ت\s?\d")
# wording of a repealing, amending or one-off enabling provision anywhere in it
CLAUSE = re.compile(r"(?i)revogando-se|revogam-se|revoga-se|ficam revogad|fica revogad|acrescent[ae]m?-se|"
                    r"passa(?:m)? a vigorar|nova redação|deróga(?:n)?se|quedan? derogad|derogándose|sont abrogé|est abrogé|"
                    r"abrogeant|wird aufgehoben|werden aufgehoben|tritt außer kraft|treten außer kraft|"
                    r"(?:is|are) hereby repealed|(?:is|are) repealed|shall cease to have effect|wordt ingetrokken|"
                    r"worden ingetrokken|vervalt|par (?:voie d[’']\s?)?ordonnances?|autoris[ée] à prendre|"
                    r"habilit[ée] à|ermächtigt, durch rechtsverordnung .{0,60}(?:umzusetzen|anzupassen)|"
                    r"(?:byl|byla|bylo|byly) oznámen|notified in accordance|notifiziert worden|a été notifié|"
                    r"ha sido notificad|è stat[ao] notificat|notificat în conformitate|został\w* notyfikowan|"
                    r"notifikáci|notificeret|anmälts|ilmoitettu|προηγουμένως κοινοποι|in overeenstemming met .{0,40}gemeld")
# the cited EU or national act named as the last amendment of another act: '..., zuletzt geändert durch'
AMENDED_BY = re.compile(r"(?i)(?:zuletzt|last|en dernier lieu|por última vez|da ultimo|laatstelijk|senast|viimeksi|"
                        r"ostatnio|naposledy|nazadnje|legutóbb|τελευταία|последн\w*)\W+(?:\w+\W+){0,6}?$|"
                        r"(?:geändert|amended|modifié\w*|modificad\w*|modificat\w*|gewijzigd|ändrad|muutettu|zmienion\w*|"
                        r"změněn\w*|spremenjen\w*|módosított|izmijenjen\w*|τροποποιήθηκε)\s+(?:durch|by|par|por|da|bij|"
                        r"genom|przez|nařízením|z|által)\W+(?:\w+\W+){0,3}?$")
EU_KIND = {"R": re.compile(r"(?i)regulation|reglamento|regolamento|verordnung|verordening|règlement|rozporządz|nařízení|"
                           r"nariaden|uredb|rendelet|regulament|κανονισμ|регламент|förordning|forordning|asetus|määrus"),
           "L": re.compile(r"(?i)directive|directiva|direttiva|richtlijn|richtlinie|direktiv|dyrektyw|směrnic|smernic|"
                           r"irányelv|direktīv|direktyv|direktiiv|οδηγία|директив"),
           "D": re.compile(r"(?i)decision|décision|decisión|decisione|beschluss|besluit|rozhodnut|határozat|απόφαση|"
                           r"решени|beslut|afgørelse|päätös|otsus|decyzj|odluk|odločb")}
# a unit of another series, a container that starts its own numbering, or a block of another act's text
OFF_PATH = re.compile(r"^(?:buchik|suppl|gecici|ek-madde|add-|disp|dt$|df$|da$|dd$|trans|ann|anex|anh|anl|sch|app|prilo|"
                      r"conven|ugovor|treaty|atto-all|testo|legiarti|unknown|unnumbered|item_unknown|kopf|nota|note|"
                      r"pre|sig|visa|title|formula|intro|tabl|form|model|modelo|muster)", re.I)
# an earlier act named in the same sentence: '..., amending Directive 93/75/EEC', 'Ley 30/1992 y artículo 5'
NUM_YEAR = re.compile(r"(?<![\w/])(\d{1,5})\s*/\s*(\d{2,4})(?:\s*/\s*[A-Za-zÀ-ÿΑ-ωА-я]{1,5})?(?![\w/])")
EU_WORD = re.compile(r"(?i)\b(?:directive|directiva|direttiva|richtlijn|richtlinie|direktiv|dyrektyw|směrnic|smernic|"
                     r"irányelv|direktīv|direktyv|direktiiv|οδηγία|директив|regulation|reglamento|regolamento|"
                     r"verordnung|verordening|règlement|rozporządzeni|nařízení|nariadeni|uredb|rendelet|regulament|"
                     r"κανονισμ|регламент|förordning|forordning|asetus|määrus|reglament|decision|décision|decisión|"
                     r"decisione|beschluss|besluit|rozhodnut|határozat|απόφαση|решени|beslut|afgørelse|päätös|otsus)\w*")

_URX, _KRX, _FAM, _PF, _ACT, _TB = {}, {}, {}, {}, {}, {}
OPENQ = {"“": "”", "„": "“”", "«": "»", "»": "«»", "‘": "’", "‚": "‘’"}


def _family(cc):
    if not _FAM:
        try:
            with open("/data/lint/work/rows.json", encoding="utf-8") as fh:
                _FAM.update({r["code"].lower(): r.get("fam") for r in json.load(fh)})
        except OSError:
            _FAM["_"] = None
    if cc not in _FAM and cc and "-" in cc:           # sub/local unit: the parent country family
        cc = cc.split("-")[0]
    return _FAM.get(cc)


def switch(kind, cc) -> str:
    if cc == "xx":                                       # run_text: one synthetic text, no family
        return "off" if kind == "wrongReference" else "on"
    return SWITCH.get(kind, {}).get(_family(cc), DEFAULT)


def _in_quote(text, pos):
    """an opening quotation mark before pos in its paragraph that is not closed before pos."""
    a = text.rfind("\n\n", 0, pos) + 1
    q = None
    seg = text[a:pos]
    straight = seg.count('"') % 2 == 1
    for ch in seg:
        if q is not None:
            if ch in q:
                q = None
            continue
        if ch in OPENQ:
            q = OPENQ[ch]
    return q is not None or straight


def _kind_rx(pack):
    if pack.lang not in _KRX:
        import regex
        _KRX[pack.lang] = regex.compile(r"(?<!\w)" + pack.expand("{{ACT_KIND}}") + r"(?!\w)", regex.V0 | regex.I)
    return _KRX[pack.lang]


def _units_rx(pack):
    if pack.lang not in _URX:
        import regex
        of = pack.expand(pack.mac["OF"]) if "OF" in pack.mac else r"\W{0,4}(?:\w{1,6}\W+){0,2}?"
        _URX[pack.lang] = regex.compile(r"(?:" + of + r")\s*" + pack.expand("{{UNITS}}") + r"(?!\w)", regex.I | regex.V0)
    return _URX[pack.lang]


def _unit_word_rx(pack):
    key = ("u", pack.lang)
    if key not in _URX:
        import regex
        _URX[key] = regex.compile(pack.expand("{{UNITS}}") + r"\W{0,3}$", regex.I | regex.V0)
    return _URX[key]


def _unit_start_rx(pack):
    key = ("s", pack.lang)
    if key not in _URX:
        import regex
        _URX[key] = regex.compile(r"\W{0,3}" + pack.expand("{{UNITS}}"), regex.I | regex.V0)
    return _URX[key]


def _line(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    return text[a: len(text) if b < 0 else b], a


def _sent_start(text, pos):
    return max(text.rfind(". ", 0, pos), text.rfind("\n", 0, pos), text.rfind("; ", 0, pos)) + 1


_ABBR = re.compile(r"(?:\b\w{1,4}|\d)$")


def _bound_back(text, pos):
    """start of the sentence holding pos: a line break, '; ' or '. ' that is not after an abbreviation or a number
    ('Nr. 1266/2007', 'Art. 5', 'S. 3') and is followed by an upper-case letter."""
    i = pos
    while True:
        j = max(text.rfind("\n", 0, i), text.rfind("; ", 0, i))
        k = text.rfind(". ", 0, i)
        if k <= j:
            return j + 1
        nxt = text[k + 2:k + 3]
        if not _ABBR.search(text[max(0, k - 6):k]) and (nxt[:1].isupper() or not nxt[:1].isalpha()):
            return k + 1
        i = k


def _bound_fwd(text, pos):
    i = pos
    while True:
        cands = [x for x in (text.find("\n", i), text.find("; ", i)) if x >= 0]
        j = min(cands) if cands else len(text)
        k = text.find(". ", i)
        if k < 0 or k >= j:
            return j
        nxt = text[k + 2:k + 3]
        if not _ABBR.search(text[max(0, k - 6):k]) and (nxt[:1].isupper() or not nxt[:1].isalpha()):
            return k + 1
        i = k + 2


def _sent2(text, pos):
    a, b = _bound_back(text, pos), _bound_fwd(text, pos)
    return text[a:b + 1].strip(), a


def _sentence(text, pos):
    a = _sent_start(text, pos)
    b = min([x for x in (text.find(". ", pos), text.find("\n", pos), text.find("; ", pos)) if x >= 0] or [len(text)])
    return text[a:b + 1].strip()


def _quote(text, c, width=240):
    line, a = _line(text, c.start)
    if len(line) <= width:
        return line
    s = max(a, c.start - width // 2)
    return text[s: s + width]


def _id_only(inner, raw):
    """the bracket holds only the cite, an act's number: 'Act No. 32 of 1944', 'Act 658', 'No. 4 of 2009'."""
    rest = inner.replace(raw, " ", 1) if raw else inner
    return bool(raw) and not re.search(r"[^\W\d_]{3,}", re.sub(r"(?i)\b(?:act|no|nr|of|cap|chapter)\b", " ", rest)) \
        and bool(re.search(r"(?i)\b(?:act|no\.?|cap\.?)\s*\d", inner))


def _paren_note(text, start, end):
    """the cite sits inside a bracketed note: '[Repealed ...]', '(Derogado por ...)', '(art. 5 of Law 212 of 26/5/2000)'."""
    line, a = _line(text, start)
    i, j = start - a, end - a
    if line.rfind("[", 0, i) > line.rfind("]", 0, i):
        return True
    o = line.rfind("(", 0, i)
    if o >= 0 and o > line.rfind(")", 0, i):
        cl = line.find(")", j)
        inner = line[o:(cl if cl >= 0 else len(line))]
        if cl >= 0 and _id_only(inner[1:], line[i:j]):
            return False                                 # '(Act No. 32 of 1944)': the cited act's number after its title
        if line[max(0, o - 1):o + 2] == "((" or BRACKET_NOTE.search(inner):
            return True
    return False


def _years_out(sent, raw):
    s = sent.replace(raw, " ") if raw else sent
    return s


def _list_lead(text, s0, depth=3):
    """the lead-in lines of the list item holding s0 ('... avant le 1er octobre 1998 ... des directives suivantes :'),
    up to three levels; empty when the item is not under a lead-in ending with a colon."""
    out, i = [], s0
    for _ in range(depth):
        j = text.rfind("\n", 0, max(0, i - 1))
        prev = ""
        while j >= 0:
            k = text.rfind("\n", 0, j)
            prev = text[k + 1:j].strip()
            if prev:
                break
            j = k
        if not prev.endswith(":"):
            break
        out.append(prev)
        i = k + 1 if j >= 0 else 0
        if j < 0:
            break
    return " ".join(out)


def _time_bound(sent, raw, as_of_year):
    s = _years_out(sent, raw)
    for m in PERIOD.finditer(s):
        if int(m.group(1)) < as_of_year:
            return True
    for m in YEAR_SPAN.finditer(s):
        y1, y2 = int(m.group(1)), m.group(2)
        y2 = int(y2) if len(y2) == 4 else (y1 // 100) * 100 + int(y2)
        if y1 < y2 <= y1 + 15 and y2 < as_of_year:
            return True
    return False


# refToInactive (L15 round 4): a citing act bound to a past period, year or one-off scheme (its title says so), and saving
# or transitional wording about things done under the repealed act
TEMP_TITLE = re.compile(r"(?i)temporar|temporaire|temporal\b|befrist|vorübergehend|tijdelijk|tillfällig|tymczasow|dočasn|"
                        r"ideiglenes|provizori|προσωριν|väliaikai|midlertidig|crisis|krise|kriis|kryzys|special measures|"
                        r"sondermaßnahm|mesures exceptionnelles|medidas excepcionales|exceptional|one-off|einmalig|"
                        r"ponctuel|puntual|eenmalig|engångs|restructur|umstrukturier|reestructura|herstructur|omstrukturer|"
                        r"rural development programme|programmes? de développement rural|programas? de desarrollo rural|"
                        r"\bPDRH?\b|\bFEADER\b|\bLEADER\b|stödperiod|programperiod|programmperiode|programmeringsperiod|"
                        r"entwicklungsprogramm|plattelandsontwikkelingsprogramma|landsbygdsprogram|"
                        r"program rozwoju obszarów wiejskich|operační program|operational programme|programme opérationnel|"
                        r"programa operativo|operationelles programm|operationeel programma|sonderprogramm|program\\w* operacyjn|operativa program|krisinterv|planie rozwoju|plan rozwoju|"
                        r"aide exceptionnelle|ausnahmebeihilfe|stödperioden|fondsperiode")
SAVING = re.compile(r"(?i)immediately before|unmittelbar vor|immédiatement avant|inmediatamente antes|onmiddellijk vo|"
                    r"omedelbart före|umiddelbart før|relevant date|establishment day|appointed day|transfer day|"
                    r"continues? to (?:have effect|apply|be in force)|shall continue|remains? (?:valid|in force)|"
                    r"blijv\w* geldig|blijft geldig|bleib\w* gültig|gelten fort|weiterhin gültig|weiter anzuwenden|"
                    r"restent valables|demeurent valables|reste valable|continuent de s'appliquer|seguirán siendo válid|"
                    r"continuará\w* (?:vigente|aplicándose)|fortsätter att gälla|fortfarande gäll|forbliver gyldig|"
                    r"fortsat gælde|säilyvät voimassa|edelleen voimassa|zachowują ważność|zůstávají v platnosti|"
                    r"ostaju na snazi|(?:issued|granted|made|approved|given) (?:under|pursuant to|in accordance with)|"
                    r"ausgestellt|erteilt\w* (?:nach|auf grund|aufgrund)|délivré\w* (?:en application|conformément|sur le fondement)|"
                    r"expedid\w* (?:con arreglo|de acuerdo|conforme)|afgegeven|utfärdad\w* (?:enligt|med stöd)|"
                    r"udstedt\w* (?:efter|i henhold)|wydan\w* na podstawie|vydan\w* (?:podle|na základě)|"
                    r"izdan\w* (?:na temelju|prema)|kiadott|emis\w* în temeiul|before (?:the )?(?:transposition|"
                    r"commencement|entry into force)|already (?:begun|commenced|pending)|bereits begonnen|déjà engagé|"
                    r"ya iniciad|al begonnen|redan påbörjad|pending (?:on|at) the|anhängig|en cours (?:à|au)|en trámite|"
                    r"coming into operation of this|vor dem Inkrafttreten|Umsetzungsfrist|vóór dat tijdstip|"
                    r"meddelats med stöd av|enne \d{4}\. aasta|in afwijking van .{0,120}van toepassing")


SAVING_STRONG = re.compile(r"(?i)immediately before|before (?:its|their) repeal|prior to (?:its|their) repeal|"
                           r"relevant date|establishment day|appointed day|transfer day|vor (?:ihrer|seiner|deren) aufhebung|"
                           r"avant (?:son|leur) abrogation|antes de su derogación|vóór (?:de|het) intrekking|"
                           r"före upphävandet|inden ophævelsen|ennen kumoamista|przed uchyleniem|před zrušením")


IMPL = re.compile(r"(?i)werden (?:folgende|nachstehende)[^.:;]{0,80}umgesetzt|(?:dient|dienen)\w* (?:zudem |auch |ferner )?der umsetzung|"
                  r"umsetzung (?:folgender|nachstehender)|\(Anm\.:\s*aus BGBl|umsetzungshinweis|umsetzung von gemeinschaftsrecht|"
                  r"in (?:das )?österreichische\w* recht umgesetzt|(?:mit|durch) (?:diese[sm]?|dieser) (?:bundes)?(?:gesetz|verordnung)\w* "
                  r"(?:wird|werden)\b[^.]{0,400}?umgesetzt")
SAVING_LEAD = re.compile(r"(?i)issued before the coming into operation|vor dem Inkrafttreten|vóór dat tijdstip|"
                         r"Umsetzungsfrist|à remplacer par")
INSTR = re.compile(r"(?im)(?:affattes således|ændres til|indsættes|erhält folgende Fassung|lautet(?: wie folgt)?|wird ersetzt|"
                   r"får följande lydelse|ska ha följande lydelse|luidt als volgt|komt te luiden|is replaced by|"
                   r"(?:shall be|is) substituted|ainsi rédigé|est remplacé par|otrzymuje brzmienie|zní|se nahrazuje)\W{0,4}$")
REL_DATE = re.compile(r"(?i)\bpour cette date\b|\bà cette date\b|avant la date d.application")
CLOSE = {"»": "«", "«": "»", "„": "“", "“": "”"}


def _quoted_block(text, start):
    """the cite follows an amending instruction line ('§ 11 affattes således:') whose quoted new text is not yet closed."""
    seg0 = text[max(0, start - 3000):start]
    ms = list(INSTR.finditer(seg0))
    if not ms:
        return False
    seg = seg0[ms[-1].end():].lstrip()
    q = seg[:1]
    if q in CLOSE:
        return CLOSE[q] not in seg[1:]
    return q == '"' and seg.count('"') % 2 == 1


def _title_or_lead(cc, act):
    title = str((act or {}).get("title") or "")
    if title or not (act or {}).get("act_id") or not cc:
        return title
    try:
        t = _act_texts(cc, act["act_id"]) or []
    except Exception:
        return ""
    return " ".join((x or "")[:300] for _, x in t[:2])


BASED_ON = re.compile(r"(?i)(?:gestützt auf|based on|sur la base de|auf grundlage|op grond van|på grundval av)\W+(?:\w+\W+){0,3}?$")


def inactive_context(row, act, pack, ctx, start, end, raw, eu=False) -> str | None:
    """why a cite of a repealed act or unit is not a live reliance (None: it may be)."""
    text = row.get("text") or ""
    if SAVING_STRONG.search(text):
        return "saving provision"
    title = str((act or {}).get("title") or "")
    yr = int(str(ctx.get("as_of") or date.today().isoformat())[:4])
    if TEMP_TITLE.search(title):
        return "temporary, one-off or programme act"
    if _time_bound(title, None, yr) or any(int(m.group(1)) < yr for m in DATED_ON.finditer(title)):
        return "act bound to a past period or year"
    sent, s0 = _sent2(text, start)
    if SAVING.search(sent):
        return "saving or transitional wording"
    if SAVING_LEAD.search(text[max(0, start - 400):start]):
        return "saving or transitional wording"
    if _quoted_block(text, start):
        return "inside quoted amending text"
    if eu and (IMPL.search(text[:300]) or IMPL.search(text[max(0, start - 400):start])
               or IMPL.search(_list_lead(text, _sent2(text, start)[1])) or IMPL.search(text[start:start + 400])):
        return "implementation statement"
    if BASED_ON.search(text[max(0, start - 40):start]):
        return "legal basis named in a description"
    w = text[max(0, start - 250, s0 - 400 if s0 < start - 250 else 0):start]
    if re.search(r"(?i)as amended by\W*(?:\W*\(?[a-z0-9]{1,4}\)\s*[^;]{0,300}[;,]?\s*(?:and|or)?)*\W*$", text[max(0, start - 900):start]):
        return "named among the amendments of another act"
    if AMENDED_BY.search(w) or re.search(r"(?i)as amended by|in der fassung|tel que modifié|"
                                                                     r"en su versión modificada|zoals gewijzigd|"
                                                                     r"i lydelsen enligt|i den affattelse",
                                                                     w):
        return "named among the amendments of another act"
    if eu and _kind_rx(pack).search(text[end:end + 40]) and re.search(r"\b(?:1[89]|20)\d\d\b", text[end:end + 60]):
        return "inside a national act's title"
    return None


def operative(row, act, pack, ctx, start, end, raw, named, eu=False) -> str | None:
    """why the cite at text[start:end] is not operative text of an act in force (None: it is)."""
    text = row.get("text") or ""
    act = act or {}
    if act.get("status") != "in-force":
        return "citing act status not known in force"
    title = str(act.get("title") or "")
    if act.get("kind") == "treaty" or TREATY.search(title) or (ctx.get("cc") == "ch" and str(act.get("act_id") or row.get("act_id") or "").startswith("0.")):
        return "treaty"
    if AMEND.search(title) or re.search(r"(?i)zmieniając|nowelizując|novelizující|ktorým sa mení", title):
        return "amending act"
    for el in list(row.get("path") or []):
        if OFF_PATH.match(str(el).partition(":")[0]):
            return "other series or block"
    head = (row.get("heading") or "") + "\n" + text[:160].split("\n")[0]
    if re.search(r"(?i)pre[áa]mbulo|preamble|präambel|préambule|exposición de motivos", (row.get("heading") or "")[:60]):
        return "preamble"
    if TRANS.search(head):
        return "transitional or final provision"
    line, a = _line(text, start)
    sent, s0 = _sent2(text, start)
    if pack.amend_rx and (pack.amend_rx.search(line) or pack.amend_rx.search(sent)):
        return "amending instruction"
    if pack.amend_rx and pack.amend_rx.search(text) and re.search(r"(?m)[«»„“”\"]|^\s*>", text):
        return "amending instruction with quoted text"
    if pack.repeal_rx and (pack.repeal_rx.search(line) or pack.repeal_rx.search(sent)):
        return "repealing instruction"
    if CLAUSE.search(text):
        return "repealing, amending or enabling clause"
    if line.lstrip()[:1] in "'‘\"“«„":
        return "quoted text"
    bare = re.sub(r"\b(?:c|s|ss|art|arts|sec|para|no|nr|n)\b\.?|[\d\W_]+", " ", line.replace(raw or "", " "), flags=re.I)
    if len([w for w in bare.split() if len(w) >= 3]) < 3:
        return "bare reference line"
    if re.search(r"(?m)^\s*>", text):
        return "quoted text"
    if _in_quote(text, start):
        return "quoted text"
    if (pack.note_rx and pack.note_rx.search(line)) or NOTE.search(line):
        return "publisher note"
    st = line.lstrip()
    if st[:2] == "[^" or st[:1] in "[*^" or (st[:1] == "(" and st.rstrip()[-1:] == ")"):
        return "publisher note"
    if _paren_note(text, start, end):
        return "publisher note"
    if PREAMBLE.match(line):
        return "preamble"
    if pack.hist_rx and (pack.hist_rx.search(sent) or pack.hist_rx.search(line)):
        return "historical"
    if INFORCE.search(sent):
        return "commencement or application clause"
    key = (row.get("prov_id"), len(text))
    tb = _TB.get(key)
    if tb is None:
        if len(_TB) > 20000:
            _TB.clear()
        tb = _TB[key] = _time_bound(text, None, int(str(ctx.get("as_of") or date.today().isoformat())[:4]))
    yr = int(str(ctx.get("as_of") or date.today().isoformat())[:4])
    if REL_DATE.search(sent):
        return "dated one-off"
    if tb or any(int(m.group(1)) < yr for rx in (DATED_ON, UNTIL) for m in rx.finditer(sent + " " + _list_lead(text, s0))):
        return "dated one-off"
    if TREATY.search(sent):
        return "treaty wording"
    # another act named earlier in the same sentence (a title, a list of acts, an 'as amended by')
    before = text[s0:start]
    if AMENDED_BY.search(text[max(s0, start - 80):start]):
        return "named as the last amendment of another act"
    own = {m.group(1) + "/" + m.group(2) for m in NUM_YEAR.finditer(raw or "")}
    others = {m.group(1) + "/" + m.group(2) for m in NUM_YEAR.finditer(before)} - own
    if others:
        return "other act named before"
    same = bool(own) and any(m.group(1) + "/" + m.group(2) in own for m in NUM_YEAR.finditer(before))
    if eu:
        named_before = any(re.match(r"\W{0,6}(?:n[°ºo]\.?\s*|nr\.?\s*|no\.?\s*)?\d", before[m.end():m.end() + 12])
                           for m in _kind_rx(pack).finditer(before))
        if (EU_WORD.search(before) or named_before) and not same:
            return "other act named before"
    elif _kind_rx(pack).search(pack.self_rx.sub(" ", before) if pack.self_rx else before) and not same:
        return "other act named before"
    if not named and not eu:
        after = text[end:max(end, _bound_fwd(text, end)) + 1][:300]
        b = len(after)
        if _kind_rx(pack).search(after[:b]) or NUM_YEAR.search(after[:b]):
            return "other act named after"
    if not eu:
        lead = re.sub(r"^[\s#*>\-–—•·]*(?:\(?\w{1,3}[.)]\s+)?", "", line)
        if start - a <= len(line) - len(lead) and (re.match(r"\W{0,3}\d", raw or "") or _unit_start_rx(pack).match(raw or "")):
            return "heading or line-start cite"
    return None


def _repeal_age_ok(to, as_of) -> bool:
    try:
        d = date.fromisoformat(str(to)[:10])
        return d + timedelta(days=MIN_REPEAL_AGE) <= date.fromisoformat(str(as_of)[:10])
    except (ValueError, TypeError):
        return False


def _cite_date(row, act):
    for v in (row.get("in_force_from"), (act or {}).get("date_enacted"), (act or {}).get("in_force_from")):
        if v and re.match(r"\d{4}-\d\d-\d\d", str(v)[:10]):
            return str(v)[:10]
    return None


STRICT_PLACEHOLDER = None


def _strict_placeholder(pack, head: str) -> bool:
    """the target unit's whole text is a repeal or veto placeholder: 'Art. 28. (Revogado)', '제57조 삭제', '(weggefallen)'."""
    t = re.sub(r"\[\^\d+\]", "", head or "").strip()
    t = re.sub(r"^\s*#+\s*", "", t)
    t = re.sub(r"^\S{0,14}\s*[\dA-Za-z๐-๙٠-٩]{0,8}(?:[-/]\d{1,4})?[.:\-–—)]*\s*", "", t, count=1)
    t = re.sub(r"^\([^)]{0,80}\)\s*(?=\S)", lambda m: m.group(0) if pack.repeal.search(m.group(0)) else "", t)
    body = t.split("\n\n")[0].strip()
    if len(body) > 160:
        return False
    return bool(pack.repeal.search(body[:40])) or bool(re.match(r"^[\[(]{1,2}[^\])]{0,140}[\])]{1,2}\s*\S{0,20}$", body)
                                                        and pack.repeal.search(body))


# ------------------------------------------------------------------ the target act's held text (danglingRef 2nd check)
def _act_texts(cc, act_id):
    """[(prov_id, text)] of one act from index/<cc>/provisions.parquet (row groups chosen by act_id statistics)."""
    key = (cc, act_id)
    if key in _ACT:
        return _ACT[key]
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    from lawlint.detectors.common import INDEX
    if cc not in _PF:
        pf = pq.ParquetFile(INDEX / cc / "provisions.parquet")
        i = pf.schema_arrow.get_field_index("act_id")
        stats = []
        for g in range(pf.metadata.num_row_groups):
            s = pf.metadata.row_group(g).column(i).statistics
            stats.append((g, s.min, s.max) if s is not None and s.has_min_max else (g, None, None))
        _PF[cc] = (pf, stats)
    pf, stats = _PF[cc]
    gs = [g for g, lo, hi in stats if lo is None or lo <= act_id <= hi]
    out = None
    if len(gs) <= 4:
        t = pf.read_row_groups(gs, columns=["prov_id", "act_id", "text"])
        t = t.filter(pc.equal(t.column("act_id"), act_id))
        out = list(zip(t.column("prov_id").to_pylist(), t.column("text").to_pylist()))
    if len(_ACT) > 64:
        _ACT.clear()
    _ACT[key] = out
    return out


def _label_rx(lab: str):
    parts = [p for p in re.split(r"[^\w]+|(?<=\d)(?=[^\W\d])|(?<=[^\W\d])(?=\d)", lab or "") if p]
    if not parts:
        return None
    return re.compile(r"(?<![\w])" + r"[\s.\-–/]*".join(re.escape(p) for p in parts) + r"(?![\w])", re.I)


def _printed_top(pack, texts, lab, src_pid) -> bool:
    """the label is printed in the act as a unit's own label: at a line start, alone or after a unit word ('Article 45',
    '§ 45', '45.'); a label with letters or separators ('45a', 'L. 2210-13') in any form anywhere outside the citing
    provision."""
    rx = _label_rx(lab)
    if rx is None:
        return True
    plain = bool(re.fullmatch(r"\d+", lab))
    uw = _unit_word_rx(pack)
    for pid, t in texts:
        t = t or ""
        for m in rx.finditer(t):
            if not plain and pid != src_pid:
                return True
            a = t.rfind("\n", 0, m.start()) + 1
            if not t[a:m.start()].strip(" \t#*>-–—•·§.(["):
                return True                              # a line starting with the label: the unit's own heading
            if pid != src_pid and (uw.search(t[max(0, m.start() - 24):m.start()]) or "§" in t[max(0, m.start() - 4):m.start()]):
                return True                              # named with a unit word elsewhere in the act
    return False


def _printed_sub(pack, texts, uid, sub) -> bool:
    """the sub-label is printed in the unit in any bracket form, other than right after a unit word (a citation)."""
    lab = sub[-1]
    rx = re.compile(r"(?<![\w])[(\[]?" + re.escape(lab) + r"\s*[)\].°º]", re.I)
    uw = _unit_word_rx(pack)
    for pid, t in texts:
        if pid == uid or pid.startswith(uid + "/") or pid.startswith(uid + "~"):
            t = t or ""
            for m in rx.finditer(t):
                if not uw.search(t[max(0, m.start() - 24):m.start()]):
                    return True
    return False


def _fully_held(st) -> bool:
    """every row of the act reads clean, no unnumbered bulk, and its main numbered units run 1..max without a gap."""
    if st.get("ok", 0) < 0.999 or st.get("odd") or st.get("n", 0) < 3:
        return False
    nums = set()
    for (ser, lab) in (st.get("tops") or {}):
        m = re.fullmatch(r"(\d+)\w{0,6}", lab or "")
        if m and (not ser or len(ser) == 1 and not str(ser[0]).count(":")):
            nums.add(int(m.group(1)))
    if not nums:
        return False
    return min(nums) == 1 and len(nums) == max(nums)


def dangling_check(pack, ctx, tgt, st, c, u=None, src_pid=None) -> str | None:
    """the second, mechanical check before any danglingRef: None when the fault stands."""
    if ctx.get("cc") == "xx":                            # run_text: the one unit is the whole act
        texts = [(u.prov_id, u.text_head)] if u is not None else []
    else:
        if not _fully_held(st):
            return "target act not fully held with clean text"
        texts = _act_texts(ctx["cc"], tgt)
        if not texts:
            return "target text not available"
    if u is None:
        if _printed_top(pack, texts, c.top, src_pid):
            return "label printed in the target act"
    else:
        if _printed_sub(pack, texts, u.prov_id, c.sub):
            return "sub-label printed in the target unit"
    return None


def ref_faults(row, act, c, res, pack, ctx) -> list:
    """ctx: dict(structs, acts, src_top, amending, meta, cc)."""
    r = res["resolution"]
    if r not in ("not_found_in_act", "resolved", "self"):
        return []
    cc = ctx.get("cc")
    sw_d, sw_i, sw_w = switch("danglingRef", cc), switch("refToInactive", cc), switch("wrongReference", cc)
    if r == "not_found_in_act" and sw_d == "off" and sw_w == "off":
        return []
    if r != "not_found_in_act" and sw_i == "off" and sw_w == "off":
        return []
    text = row.get("text") or ""
    line, _ = _line(text, c.start)
    if "|" in line:
        return []                                        # a table: other acts' units listed
    if line.lstrip(" -*>(").startswith(c.raw.strip()[:12]) and re.match(r"\s*(?:[-–—.:]\s*|\(\w{1,4}\)\s*)?[A-ZÀ-Ý](?:[a-zà-ÿ]|\s)", text[c.end:c.end + 12]):
        return []                                        # 'Section 34-Misrepresentation ...': a heading, not a citation
    if line.lstrip(" -*>(#").startswith(c.raw.strip()[:12]) and text[c.end:c.end + 1] == ".":
        return []                                        # 'Art. 3. § 1er. ...': an article heading run into the text
    if pack.note_rx and pack.note_rx.search(line):
        return []                                        # an amendment or repeal note names what it changed
    if _in_quote(text, c.start):
        return []                                        # inside quoted words (text an amendment inserts)
    sent = _sentence(text, c.start)
    if pack.hist_rx and (pack.hist_rx.search(sent) or pack.hist_rx.search(line)):
        return []                                        # 'as in force before ...': the old text is meant
    if re.match(r"[.\-–/]\d", text[c.end:c.end + 2]) or re.match(r"\d", text[c.end:c.end + 1]):
        return []                                        # 'section 478.74': the label goes on past what was read
    out = []
    if not ctx.get("main_body", True):
        return []                                        # a preamble's enabling clause, a signature, a schedule
    named = bool(c.act_number or c.act_year or c.act_title or c.self_ref or c.act_kind)
    pre = text[max(0, c.start - 80):c.start].split("\n")[-1]
    if not named and ((pack.ext_after_rx and pack.ext_after_rx.match(text[c.end:c.end + 80]))
                      or (pack.ext_before_rx and pack.ext_before_rx.search(text[max(0, c.start - 80):c.start]))):
        return []                                        # another act named next to it, not by a pattern
    if not named and r == "not_found_in_act" and _kind_rx(pack).search(text[c.end:c.end + 100].split("\n")[0]):
        return []                                        # an act word right after it: the unit may be that act's
    if not named and r == "not_found_in_act" and _kind_rx(pack).search(pre) and not (pack.self_rx and pack.self_rx.search(pre)):
        return []                                        # an act named just before it ('Zakona o X, članak 5')
    if r == "not_found_in_act" and re.match(r"\s*/\s*\d", text[c.end:c.end + 6]):
        return []                                        # '12/09': a gazette or document number, not a unit
    if not named and r == "not_found_in_act" and pack.amend_rx and pack.amend_rx.search(line):
        return []                                        # an amending instruction names the amended act's units
    if not named and r == "not_found_in_act" and AMEND.search(str((act or {}).get("title") or "")):
        return []                                        # an amending act: the units it prints are the amended act's
    why_not = operative(row, act, pack, ctx, c.start, c.end, c.raw, named)
    if why_not:
        return []
    if sw_w != "off" and c.top is None and c.sub and c.sub_units and r in ("self", "not_found_in_act") \
            and ctx.get("src_top") is not None:
        lev, lab = c.sub_units[-1], c.sub[-1]
        ust, lst = pack.unit_style.get(lev), label_style(lab)
        held = {len(t) for t in ctx["src_top"].tuples if t and t[-1] == lab}
        want = (pack.levels.index(lev) - max(pack.levels.index(x) for x in pack.top_levels if x in pack.levels)) \
            if lev in pack.levels else None
        if ((ust == "roman" and lst == "lower") or (ust == "num" and lst in ("lower", "roman"))) and held and want \
                and want not in held and not ctx["amending"] and not _units_rx(pack).match(text[c.end:c.end + 60]):
            ev = {"cite": c.raw, "unit": lev, "label": lab, "unit_style": ust, "label_style": lst, "held_depths": sorted(held)}
            return [fault("wrongReference", row, act, _quote(text, c),
                          f"'{c.raw.strip()}': this kind of subdivision is designated in {ust} style; ({lab}) is "
                          f"another level of the provision", ev, "refs", meta=ctx["meta"], cc=ctx["cc"])]
    structs, acts = ctx["structs"], ctx["acts"]
    tgt = res.get("target_act_id")
    tact = acts.get(tgt) if tgt else None
    words = _quote(text, c)
    where = "this act" if tgt == row["act_id"] else (tact or {}).get("title") or tgt
    if r == "not_found_in_act":
        if sw_d == "off":
            return []
        if ctx["amending"] or getattr(c, "in_range", False):
            return []
        if re.search(r"[«»„“\"]", text[c.end:c.end + 120].split("\n")[0]):
            return []                                    # quoted words follow: an amending instruction
        if not named and pack.ahead_rx and pack.ahead_rx.search(text[c.end:c.end + 400].split("\n")[0]):
            return []                                    # an act named further on in the line may be the one meant
        if not named and re.search(r"(?:\b[A-ZÀ-Ý]\.\s?){2,}\s*,?\s*$|\b[A-ZÀ-Ý][A-ZÀ-Ý.\-]{1,7}\s*,?\s*$", pre):
            return []                                    # an act's abbreviation just before ('C. P. artículo 134A')
        st0 = structs.get(tgt) or {}
        if not c.self_ref and re.fullmatch(r"\d+", c.top or "") and int(c.top) > st0.get("max", 0):
            return []                                    # beyond the last unit held: the act is not held to that unit
        if c.top is None and _units_rx(pack).match(text[c.end:c.end + 60]):
            return []                                    # '(6) and (7) of section 259': the unit is named after it
        st = structs.get(tgt) or {}
        if st.get("ok", 0) < 0.9:
            return []                                    # the target's numbering is not fully held
        named = bool(c.act_number or c.act_year or c.act_title or c.self_ref)
        if res["why"] == "top":
            if st.get("n", 0) < 3 or st.get("odd"):
                return []                                # the act's units are not all held with their numbers
            pre = re.match(r"[a-z*]*", c.top or "").group(0)
            if not named and pre not in st.get("prefixes", {pre}):
                return []                                # 'L. 132-16-1' cited in an act numbered 1, 2, 3: a code's article
            if not named and pack.ahead_rx and pack.ahead_rx.search(text[c.end:c.end + 400].split("\n")[0]):
                return []                                # an act named further on in the sentence may be the one meant
            if not named and re.fullmatch(r"\d+", c.top or "") and int(c.top) > st.get("max", 0):
                return []                                # beyond the act's last unit and no act named: likely another act
            if not named and c.top and not re.search(r"\d", c.top):
                return []
            if c.self_ref and (act or {}).get("kind") in ("regulation", "order", "decree", "other"):
                return []                                # 'the Act' in regulations: the parent act, not this one
            if dangling_check(pack, ctx, tgt, st, c, None, row["prov_id"]):
                return []                                # the label is printed in the act, or the act is not fully held
            ev = {"cite": c.raw, "unit": c.unit, "label": c.top, "target_act": tgt, "act_max": st.get("max"),
                  "named": named, "resolution": r, "second_check": "label printed nowhere in the fully held act",
                  "refs_version": L15_VERSION}
            out.append(fault("danglingRef", row, act, words,
                             f"cites {c.raw.strip()}, but {where} has no {c.unit or 'unit'} {c.top}",
                             ev, "refs", target_citation=f"{where}, {c.unit or ''} {c.top}".strip(), meta=ctx["meta"], cc=ctx["cc"]))
        else:
            u = res.get("target_unit")
            if u is None or u.size < 40 or (not u.tuples and len(c.sub) > 1):
                return []
            if c.top is None and unit_family(u.code) not in {unit_family(t) for t in pack.top_levels} | {"sec", "art", "par"}:
                return []                                # a decision's points: 'pika 2' is not a paragraph of it
            sub = list(c.sub)
            unit_style = pack.unit_style.get(c.sub_units[0]) if c.sub_units else None
            lab_style = label_style(sub[0]) if sub else None
            anywhere = any(sub[-1] in t for t in u.tuples)
            if sw_w != "off" and unit_style and lab_style and unit_style != lab_style and lab_style != "roman" \
                    and anywhere and c.top is None:
                ev = {"cite": c.raw, "unit": c.sub_units[0], "label": sub, "unit_style": unit_style, "label_style": lab_style}
                out.append(fault("wrongReference", row, act, words,
                                 f"'{c.raw.strip()}': this level is designated in {unit_style} style, not ({sub[0]})",
                                 ev, "refs", meta=ctx["meta"], cc=ctx["cc"]))
                return out
            if anywhere:
                return []                                # printed at another level: a reading question, not a dangling one
            if u.amending or u.inactive:
                return []
            if dangling_check(pack, ctx, tgt, st, c, u, row["prov_id"]):
                return []
            ev = {"cite": c.raw, "top": c.top or u.label, "sub": sub, "held": sorted("/".join(t) for t in u.tuples)[:40],
                  "second_check": "sub-label printed nowhere in the unit of a fully held act", "refs_version": L15_VERSION}
            out.append(fault("danglingRef", row, act, words,
                             f"cites {c.raw.strip()}, but {'that unit' if c.top else 'the provision'} prints no "
                             f"({')('.join(sub)})", ev, "refs",
                             target_citation=f"{where}, {u.code} {u.label}({')('.join(sub)})", meta=ctx["meta"], cc=ctx["cc"]))
        return out
    # resolved | self
    u = res.get("target_unit")
    act_dead = bool(tact and (tact.get("status") in ("repealed", "expired")) and tgt != row["act_id"])
    unit_dead = bool(u is not None and u.inactive and c.top is not None)
    if not (act_dead or unit_dead) or ctx["amending"]:
        if sw_w != "off" and u is not None and pack.defined_rx and u.terms:
            pre = text[max(0, c.start - 120):c.start]
            if pack.defined_rx.search(pre):
                terms = QUOTED_TERM.findall(_sentence(text, c.start - 1))
                if terms:
                    term = terms[-1].strip().lower()
                    base = re.sub(r"s$", "", term)
                    if not any(base in t or (t in term and not t.startswith("\x00")) for t in u.terms):
                        ev = {"term": terms[-1], "cite": c.raw, "target_terms": sorted(u.terms)[:30]}
                        out.append(fault("wrongReference", row, act, words,
                                         f"'{terms[-1]}' is said to be defined in {c.raw.strip()}, which does not define it",
                                         ev, "refs", target_citation=f"{where}, {u.code} {u.label}",
                                         meta=ctx["meta"], cc=ctx["cc"]))
        return out
    if sw_i == "off":
        return []
    if getattr(c, "in_range", False) or c.in_list:
        return []
    if pack.repeal_rx.search(line) and len(line) < 300:
        return []
    as_of = ctx.get("as_of") or date.today().isoformat()
    if unit_dead:
        if not _strict_placeholder(pack, u.text_head) or (u.in_force_to and not _repeal_age_ok(u.in_force_to, as_of)):
            return []                                    # the unit is not held as a bare repeal or veto placeholder
        to = u.in_force_to
    else:
        to = (tact or {}).get("in_force_to")
        if not named or (tact or {}).get("status_source") != "official" or not to or not _repeal_age_ok(to, as_of):
            return []                                    # the act's repeal is not officially dated, or too recent
    if inactive_context(row, act, pack, ctx, c.start, c.end, c.raw):
        return []
    cdate = _cite_date(row, act)
    after = bool(cdate and to and cdate > str(to)[:10])
    if sw_i == "strict" and not after:
        return []
    ev = {"cite": c.raw, "target_act": tgt, "target_prov": res.get("target_prov_id"),
          "act_status": (tact or {}).get("status"), "act_in_force_to": str((tact or {}).get("in_force_to") or ""),
          "unit_inactive": unit_dead, "penal": bool(PENAL.search(sent)), "cited_after_repeal": after,
          "citing_date": cdate, "refs_version": L15_VERSION}
    if unit_dead:
        why = f"cites {c.raw.strip()}, which {'this act' if tgt == row['act_id'] else where} holds only as repealed"
        if u.in_force_to:
            why += f" (not in force since {str(u.in_force_to)[:10]})"
        ev["target_text"] = u.text_head[:160]
    else:
        why = f"cites {where}, which is {tact.get('status')}" + (f" since {str(to)[:10]}" if to else "")
    out.append(fault("refToInactive", row, act, words, why, ev, "refs",
                     target_citation=f"{where}" + (f", {u.code} {u.label}" if u is not None and c.top else ""),
                     meta=ctx["meta"], cc=ctx["cc"]))
    return out


def eu_keep(row, act, h, pack, ctx) -> bool:
    """refdata.eu_faults asks before a refToInactive on a repealed or expired EU act: operative text, family on, repeal
    officially dated at least MIN_REPEAL_AGE days ago; strict families also need the cite written after the repeal."""
    sw = switch("refToInactive", ctx.get("cc"))
    if sw == "off":
        return False
    if operative(row, act, pack, ctx, h["start"], h.get("end", h["start"] + len(h.get("raw") or "")), h.get("raw") or "",
                 True, eu=True):
        return False
    as_of = ctx.get("as_of") or date.today().isoformat()
    to = h.get("in_force_to")
    if not to or not _repeal_age_ok(to, as_of):
        return False
    celex, raw = h.get("celex") or "", h.get("raw") or ""
    if inactive_context(row, act, pack, ctx, h["start"], h.get("end", h["start"] + len(raw)), raw, eu=True):
        return False
    m = re.search(r"(\d{1,4})\s*/\s*(\d{2,4})", raw)
    if m and len(m.group(1)) == 4 and 2015 <= int(m.group(1)) <= int(str(as_of)[:4]) and celex[1:5] != m.group(1):
        return False                                     # '(EU) 2018/1976' joined to an act of 1976
    pre = (row.get("text") or "")[max(0, h["start"] - 60):h["start"]]
    pre = re.sub(r"(?<=\w)-\s*(?=\w)", "", pre)
    said = {k for k, rx in EU_KIND.items() if rx.search(raw) or rx.search(pre[-60:])}
    if len(celex) > 5 and said and celex[5] not in said:
        return False                                     # the words name another kind of EU act: matched to the wrong one
    if sw == "strict":
        cdate = _cite_date(row, act)
        return bool(cdate and cdate > str(to)[:10])
    return True
