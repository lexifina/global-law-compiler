# detector-id: outdated,names,reading engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, outdated.py. It needs the rest of the engine to run.
"""Outdated kinds (owned by lane L11). Entry point for run.py: faults(row, act, pack, ctx).

staleName  (a) an amount in a currency that had already ceased when the provision's text took effect (or, for a pack
           currency with scope text_before, one that ceased later: the same word now names a redenominated unit); the
           new currency in the same line, amending or quoted text, tables, history, footnotes and conversion wording
           are left out, as is every amount covered by the changeover's own conversion rule (text older than the change).
           (b) a body named by a name it no longer bears: ref/names/<cc>.csv rows of high confidence whose old name is a
           specific name (two or more words), kept only when acts made after the rename stop using the old name
           (names_use(): a name still used by later acts is a name still in use); transitional, amending, quoted and
           historical text and the renaming act itself are left out.
expired    no longer reported as a fault: a passed deadline was judged a spent one-off or dated provision, so these
           go to the spent list (spent_items(); results/<cc>/spent.jsonl), never to faults. Formerly: (reading) a deadline that has passed, still worded as binding; and a late extension: an amending text that
           moves a date forward when the date it replaces had already passed before the amendment took effect.
"""
from __future__ import annotations

import csv
import json
import os
import re
from datetime import date
from pathlib import Path

import regex

from lawlint.detectors.common import fault

REF = Path(os.environ.get("LAWLINT_REF", "/data/lint/ref"))
USE = Path(os.environ.get("LAWLINT_NAMES_USE", "/data/lint/work/lanes/L11/names_use"))
_cache = {}

QUOTES = "\"'«»„“”‚‘’‹›「」『』"
TRANSITIONAL = regex.compile(
    r"(?i)transitional|transitoire|transitori|transitóri|übergang|uebergang|přechodn|prechodn|prijelazn|prehodn|"
    r"преходн|преодн|прелазн|переходн|przejściow|átmeneti|μεταβατικ|tranzitor|overgang|övergång|siirtymä|üleminek|"
    r"pārejas|pereinamosios|kalimtare|keçid|geçici madde|経過措置|transitoire|ad interim")
CONVERT = regex.compile(
    r"(?i)\bconvert|\bconversion|umgerechnet|umrechn|preračun|přepočt|prepočt|convertit|convertid|convertis|"
    r"conversione|\bformerly\b|anciennement|\bancien(?:ne)?s? francs?\b|vormals|ehemals|dawn(?:iej|ych)|"
    r"бивш|stari(?:h)? (?:kun|dinar)|\bequivalent\b|équival|equivalen|entspr(?:icht|echend)|odpovídá|odgovara|"
    r"\bcontrevaleur|controvalore|contravalor|redenomina|denominaci")
CURRENT_HOMONYM = regex.compile(r"(?i)^\s*\.?\s*(?:CFP|CFA|XPF|XOF|XAF|suisses?|CHF|pacifique|congolais|guin|burund|"
                                r"rwand|djibout|comori|malgache|belges?\s+convert)")
CITE_CTX = re.compile(r"ABl|Abl\.|BGBl|LGBl|Amtsbl|\bOJ\b|\bJO\b|\bGU\b|Nr\.|\bvom \d|\bp\.|\bpp\.|Seite|page")
QUALIFIED = regex.compile(r"(?i)ancien|vechi|star|стар|viej|\bold\b|\balt|reajust|\breal\b|hrvatski|fuerte|soberano|ישן|"
                          r"malgache|cruzeiro|novo|nouveau")
ACT_NO = re.compile(r"(?i)(?:\b(?:nr|no|n|nº|č|br|núm|num|number|numéro|numero)\.?|n°|№|број|номер)\s*\d[\w/.-]*[,\s]+"
                    r"(?:\w+\s+){0,2}$")
BUDGET = regex.compile(r"(?i)budget|begroting|haushalt|bilancio|orçament|presupuest|rozpo[čc]|prora[čc]un|budżet|бюджет|"
                        r"buxhet|költségvet|προϋπολογ|\bcrédits?\b|kredyt|recettes|dépenses|uitgaven|ontvangsten|"
                        r"einnahmen|ausgaben|entrate|spese|receitas|despesas|ingresos|gastos|příjm|výdaj")
URLISH = re.compile(r"https?://|www\.|<sup>|\[\^?\d+\]")
YEAR = re.compile(r"(?<!\d)(1[89]\d\d|20\d\d)(?!\d)")
REPLACE_RX = regex.compile(r"(?i)zëvendës|ndryshohet|ndryshohen|nahrazuj|zamjenjuj|zamenjuj|zamenuj|remplac|ersetzt|sostituit|substitu|sustitu|"
                           r"replaced|zastępuj|заменя|замен|замјењ|înlocui|vervangen|korvataan|ersätts|erstattes|"
                           r"αντικαθίστ|helyébe|nadomesti|nahrádza|asendatakse|aizstāj|keičiami")
CASED = regex.compile(r"\p{Lu}")
FUNCTIONAL = regex.compile(r"(?i)nadležn|competent|compétent|responsible|responsabl|zuständig|competente|příslušn|"
                           r"príslušn|właściw|компетентн|отговорн|надлежн|chargée?s? d|in charge|incaricat|bevoegd|"
                           r"illetékes|αρμόδι|competent|pristojn|nadležan|toimivaltai|behörig|kompetent")
FUNCTION_START = {"de", "del", "della", "dello", "dei", "degli", "al", "alla", "la", "le", "les", "the", "of", "a", "à",
                  "du", "des", "en", "in", "na", "za", "u", "od", "do", "в", "на", "за", "от", "од", "i", "e", "y",
                  "et", "und", "il", "lo", "o", "os", "as", "das", "dos", "da", "do", "el", "los", "las", "di", "von",
                  "der", "die", "dem", "den", "des", "ve", "pro", "při", "při", "з", "і", "и", "й"}


TREATY = regex.compile(
    r"(?i)(?<!\w)(?:convention|konvent|übereinkommen|abkommen|agreement|accordo|accord\b|acuerdo|acordo|treaty|traité|"
    r"trattato|tratado|smlouv|ugovor|sporazum|umow|konwencj|protocol|protokol|memorand|dohod|конвенц|споразум|договор|"
    r"spogodb|megállapodás|σύμβαση|συμφωνία|acord|convenți|ratifi|aderim|adhésion|adesione|beitritt|přistoupení|"
    r"pristupanj|charter|charte|statut(?:e|o)? of the|articles of agreement)")
NONLEG = regex.compile(r"(?i)(?:^|[/\s])(?:audit|temyiz|courts?|rulings?|private-rulings?|judg[e]?ments?|jurisprudenc\w*|"
                       r"caselaw|elections?|solucoes-de-consulta|parecer(?:es)?|opinions?|stenogramm\w*|hansard|debates?|"
                       r"transcripts?|bulletins?|ozelge|verdrag)(?:/|$)")
# acts made for one year or one payment: their amounts and names are those of that year
SPENT_TITLE = regex.compile(r"(?i)règlement définitif|compte général|kesin hesap|\bpe anul\s+\d|au titre de l'année\s+\d|"
                            r"repartizarea unei sume|suplimentarea bugetului|bugetului de stat|for the (?:financial )?year\s+\d|"
                            r"voor het jaar\s+\d|für das (?:Haushalts)?jahr\s+\d|ukončení platnosti")
# the title of an annual budget, a budget settlement or an annual plan (sub-national acts, wlmech-l4-7): its amounts are
# spent appropriations stated in the currency of that year, not a standing rule
ANNUAL_BUDGET = regex.compile(r"(?i)eindregeling van de begroting|houdende de (?:algemene )?(?:uitgaven|middelen)begroting|"
                              r"aanpassing van de (?:uitgaven|middelen)begroting|"
                              r"\bOrçamento d[aoe]\b.{0,80}?\bpara\s+(?:o ano (?:económico )?(?:de )?)?\d{4}|"
                              r"\bPlano (?:Regional )?Anual\b.{0,40}?\bpara\s+\d{4}|"
                              r"\bPresupuestos?(?: Generales)?\b.{0,140}?\bpara\s+(?:el (?:año|ejercicio)(?: económico)?(?: de)?\s+)?\d{4}|"
                              r"\bHaushaltsgesetz(?:es)?\s+\d{4}|\bHaushaltsplan\w* für\b")
# lines of a settled account or a payment table, not a rule
ACCOUNT_LINE = regex.compile(r"(?i)^\s*(?:\d+\.\s*)?(?:total\b|d[ée]penses\b|cr[ée]dits\b|fonds budg|diminutions\b|augmentations\b)")
PARITY = regex.compile(r"\d\s*=\s*\p{L}{1,4}\.?\s*\d|\p{L}{2,4}\s*\d[\d.,]*\s*=\s*\p{L}{1,4}")
CUR_SKIP_LINE = regex.compile(r"(?i)Wirtschaftswert|Meldeb|SUBSTITUTION OF")
OVERSEAS = regex.compile(r"(?i)Curaçao|Sint Maarten|Caribisch|Antill|Aruba")
EXECUTORY = regex.compile(r"(?i)^\s*(?:\(Voir[^)]*\)\s*|<Voir[^>]*>\s*)?Notre Ministre|charg[ée]s? de l'exécution|"
                          r"belast met de uitvoering|mit dem Vollzug|is charged with the execution")
HERALDRY = regex.compile(r"(?i)^\s*(?:metálico|nacional|circular|romano|de ponta|sobre|contendo|bordado|oval|esquartelado|"
                         r"de armas|heráldico|azu(?:l|is)\b|\(escudet|com\b|em\b|de (?:ouro|prata|azul|vermelho|verde))")
PREAMBLE_CITE = regex.compile(r"(?i)^\W*(?:gelet op|vu\b|having regard|tendo em vista|considerando|având în vedere|"
                               r"(?:het|de|le|la|l\x27)\s*(?:besluit|decreet|wet|ordonnantie|décret|arrêté|loi|ordonnance)\s+(?:van|du|de)\s)")
DENOMINATION = regex.compile(r"(?i)(?:novčanic|kovanic|banknot|bankovk|bancnot|billet|pièce|coin|moned|munt|münze|kovanec)\w*\s+"
                              r"(?:od|of|de|van|von|din|z|po|à)?\s*\d[\d.,\s]*$")
CASH_TITLE = regex.compile(r"(?i)zamjen\w* gotov|prigodn\w* kovanic|novčanic|kovanic|banknot|bankovk|bancnot|\bcoins?\b|\bmünz|"
                           r"exchange of (?:cash|banknotes|notes)|výmen\w* bankoviek|zamenjav\w* gotovin")
ACT_CITE_PT = regex.compile(r"(?i)(?:decreto(?:-lei)?|lei|portaria|despacho|resolução)\s+n\.?\s*[º°]")
_FAM = {}


def family(cc):
    if not _FAM:
        try:
            with open("/data/lint/work/rows.json", encoding="utf-8") as fh:
                _FAM.update({r["code"].lower(): r.get("fam") for r in json.load(fh)})
        except OSError:
            _FAM["_"] = None
    if cc not in _FAM and cc and "-" in cc:           # sub/local unit: the parent country family
        cc = cc.split("-")[0]
    return _FAM.get(cc)


CURRENCY_OFF = {"it"}            # families where the judged currency hits were all titles, notes or budget charges
SNAPSHOT = regex.compile(r"(?i)úplné zn[eě]n|pročišćen|tekst jednolit|jednolitego tekstu|texte coordonn|testo coordinat|"
                         r"консолидиран|пречистен")
TRANS_PATH = re.compile(r"(?i)(?:^|[#/])(?:trans|transitori|übergang|prijelaz|přechod|prechod)")
NOTE_BLOCK = re.compile(r"(?m)AGGIORNAMENTO|^\s*-{5,}|\(Anm\.|Anmerkung:|^\s*\(?Note:|Napomena:|^\s*\[?Nota\b|N\.d\.R")


CONDITIONAL = regex.compile(r"(?i)(?<!\w)(?:if|where|wenn|falls|sofern|soweit|provided that|in the case of|dans le cas|"
                            r"lorsque|pokud|jestliže|ak|keď|ukoliko|ako je|jeżeli|jeśli|в случае|ако|qualora|nel caso|cuando|"
                            r"caso|quando|born|nés?|geboren|nascid|nat[io]|narozen|rođen|urodzon|built|construit|"
                            r"gebaut|placed on|mis sur le marché|in Verkehr gebracht|uveden|acquired|acquis|erworben)(?!\w)")


WEAK_DL = regex.compile(r"(?i)before|prior|avant|(?<!\w)vor(?!\w)|antes|prima|před|prije|przed|преди|înainte|"
                        r"(?<!\w)voor(?!\w)|före|innan|ennen|πριν|önce|mennyiben|elõtt|előtt")
PARTICIPLE = regex.compile(r"(?i)(?:ant|ants|ante|antes|ée|és|ées|ise|ises|us|ue|ues|ts|tes|ed|ing|ado|ada|ados|adas|"
                           r"ido|ida|idos|idas|ato|ata|ati|ate|uto|uti|iert|ierte|ierten|ene|ené|ený|ená|ané|eno|"
                           r"ен|ена|ено|ени|é)\s*,?\s*$")
PREAMBLE = regex.compile(r"(?i)^\s*(?:vu\b|considérant|whereas|having regard|gelet op|overwegende|in erwägung|gestützt auf|"
                         r"visto\b|vista\b|considerando|tendo em vista|atendendo|na základě|s obzirom|uzimajući|vzhledem)")
NOTE_LINE = re.compile(r"^\s*[\(\[]?(?:Anm\.|Anmerkung|Note\b|N\.d\.R|Nota\b|Napomena|AGGIORNAMENTO|Poznámka)")
AGG = re.compile(r"(?m)^\s*AGGIORNAMENTO")
NOTES_AFTER_RULE = re.compile(r"_{4,}\s*(?:Notes?|Noten|Anmerkungen|Notas?)\b")


def act_gate(act, row):
    """acts whose words are not the legislator's live words: treaty texts (they keep their original wording) and
    published consolidation snapshots ('úplné znění' as at a past date)"""
    a = act or {}
    title = str(a.get("title") or "")
    if a.get("kind") == "treaty" or TREATY.search(title) or SNAPSHOT.search(title):
        return False
    if NONLEG.search(f"{a.get('act_id') or (row or {}).get('act_id') or ''} {a.get('kind_native') or ''}"):
        return False                                   # audit rulings, court decisions, ... rulings: they tell the past
    return True


def _line_of(text, pos):
    a = text.rfind("\n", 0, pos) + 1
    b = text.find("\n", pos)
    line = text[a: len(text) if b < 0 else b]
    if len(line) > 300:
        s = max(a, pos - 150)
        return text[s:s + 300]
    return line


def _text_date(row, act):
    d = str(row.get("in_force_from") or (act or {}).get("date_enacted") or (act or {}).get("in_force_from") or "")[:10]
    if not d and (act or {}).get("year"):
        d = f"{act['year']}-01-01"
    return d


def _quoted(text, s, e):
    """the span sits inside quotation marks opened on the same line"""
    a = text.rfind("\n", 0, s) + 1
    pre = text[a:s]
    for o, c in (("«", "»"), ("„", "“"), ("„", "”"), ("“", "”"), ("‘", "’"), ("‚", "‘"), ("「", "」"), ("‹", "›")):
        if pre.count(o) > pre.count(c):
            return True
    return pre.count('"') % 2 == 1


# ---------------------------------------------------------------------------------------------------- currencies
def ref_currencies(cc):
    """ref/currencies.csv rows of a country as pack-style currency entries."""
    if ("cur", cc) not in _cache:
        out = []
        p = REF / "currencies.csv"
        if p.exists():
            with open(p, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    if (r.get("country") or "").lower() != cc or not r.get("names") or not r.get("withdrawn_on"):
                        continue
                    # short abbreviations ('L.', 'S', 'F') name acts and pages as often as money: left out
                    words = [w for w in r["names"].split("|") if w and (len(w.strip(".")) >= 3 or not w.strip(".").isalpha())]
                    if not words:
                        continue
                    try:
                        wd = date.fromisoformat(r["withdrawn_on"][:10])
                    except ValueError:
                        continue
                    rb = (r.get("replaced_by") or "").strip()
                    if rb[:2] == r["currency"][:2] and not QUALIFIED.search(r["names"]):
                        continue           # a redenomination that kept the word ('manat', 'cedi'): old and new read alike
                    body = "|".join(regex.escape(w) for w in sorted(words, key=len, reverse=True))
                    out.append(dict(code=r["currency"], name=r.get("currency_name") or r["currency"], cc=[cc], withdrawn=wd,
                                    replaced_by=r.get("replaced_by"), note=f"replaced by {r.get('replaced_by')} at {r.get('rate')}"
                                    if r.get("rate") else None, rx=regex.compile(r"(?<!\w)(?:" + body + r")(?!\w)")))
        _cache[("cur", cc)] = out
    return _cache[("cur", cc)]


def _new_currency_rx(c):
    """the new currency named in the same line (a conversion or a dual amount); not for a redenomination that keeps
    the word ('cedi' before and after 2007)"""
    key = ("new", c.get("code"), c.get("replaced_by"))
    if key not in _cache:
        words = [r"€", r"\beur(?:o|os|a|u|om|ima|ów|y|ach)?\b", r"\bEUR\b"]
        rb = (c.get("replaced_by") or "").strip()
        if rb and rb.upper() != "EUR" and c.get("scope") != "text_before":
            last = rb.split()[-1]
            if len(last) >= 3 and not c["rx"].search(last):
                words.append(r"\b" + regex.escape(last[:6]))
        _cache[key] = regex.compile("|".join(words), regex.I)
    return _cache[key]


def currency_hits(pack, text, cc=None):
    out = []
    W = "|".join(regex.escape(w) for w in list(pack.num_words) + list(pack.num_scales)) or "(?!)"
    amount_before = regex.compile(rf"(?:\d[\d,.' ]*|(?:(?:{W})[\s-]+(?:and\s+)?)+)\s*$", regex.I)
    own = {c.get("code") for c in pack.currencies}
    for c in list(pack.currencies) + ([x for x in ref_currencies(cc.split("-")[0]) if x["code"] not in own] if cc else []):
        if cc and c.get("cc") and cc not in c["cc"] and cc.split("-")[0] not in c["cc"]:  # sub/local unit: parent country
            continue
        for m in c["rx"].finditer(text):
            if m.group(0) in ("¢", "£") or m.group(0).startswith("£"):
                if not re.match(r"\s?\d", text[m.end():m.end() + 3]) and not amount_before.search(text[max(0, m.start() - 40):m.start()]):
                    continue
            elif not (amount_before.search(text[max(0, m.start() - 60):m.start()]) or re.match(r"\s?\d", text[m.end():m.end() + 3])):
                continue
            out.append({"name": c["name"], "start": m.start(), "end": m.end(), "c": c})
    return out


SPENT_LINE = regex.compile(r"(?i)\brespectiv\b|lei vechi|\(ROL\)|revogad[oa]s?\b|crédito (?:especial|suplementar|extraordinário)|"
                            r"capital (?:social )?inicial|année budgétaire|pounds? per centum")


def currency_faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc, as_of = [], ctx["meta"], ctx["cc"], ctx["as_of"]
    pdate = _text_date(row, act)
    if not pdate or ctx.get("amending") or not act_gate(act, row) or NOTE_BLOCK.search(text):
        return out
    if cc != "xx" and family(cc) in CURRENCY_OFF:
        return out
    title = str((act or {}).get("title") or "")
    if SPENT_TITLE.search(title) or ANNUAL_BUDGET.search(title) or OVERSEAS.search(title) or OVERSEAS.search(text):
        return out                         # a one-year account or payment; the overseas parts keep their own unit
    head = f"{row.get('heading') or ''} {' '.join(row.get('context') or [])}"
    if CUR_SKIP_LINE.search(head):
        return out
    seen = set()
    for h in currency_hits(pack, text, cc):
        c, s, e = h["c"], h["start"], h["end"]
        wd = c.get("withdrawn")
        if not wd or wd.isoformat() > as_of or c["name"] in seen:
            continue
        before = c.get("scope") == "text_before"
        if before and pdate >= wd.isoformat():
            continue                       # same word, new unit
        if before and not ((act or {}).get("status") == "in-force" and (act or {}).get("status_source") == "official"):
            continue                       # an old-unit amount counts only in an act officially in force
        if not before and pdate < wd.isoformat():
            continue                       # older text: the changeover's conversion rule reads the amount in the new unit
        tok = text[s:e].strip(". \t\r\n")
        if regex.compile("(?i)" + c["rx"].pattern).search(title):
            continue                       # the act is about that unit (its withdrawal, its conversion)
        if len(tok) <= 3 and tok.isalpha():
            pre15, aft = text[max(0, s - 15):s], text[e:e + 24]
            if (re.search(r"(?:artikel|art\.|No\.|Staatsblad|Stb\.|\w\.)\s*$", pre15) and not re.search(r"\d\s*$", pre15)):
                continue                   # 'artikel F 9', 'No. F 284', 'K.K.F': a label
            if re.match(r"\s?\d+[A-Za-z]", aft) or re.search(r"\d\.\s*$", pre15):
                continue                   # 'F 9b', 'Tema 14. Rol': a label
            if len(tok) == 1 and tok.isupper() and re.search(r"(?<![\d.,])\d{1,4}\s?$", pre15) and re.match(r"\s?\d{1,4}(?![\d.,])", aft):
                continue                   # '55 F 5', '698 F 6': a cadastral section and parcel
            if len(tok) == 1 and tok.isupper() and not re.search(r"\d\s*$", pre15) and not re.match(r"\s?\d{1,3}(?:[.,]\d{3})+|\s?\d+,[-–\d]", aft):
                continue                   # '55 F 5' (a cadastral section): no amount format
        if tok.casefold() == "rol" and (tok.islower() or re.match(r"\s+[A-ZĂÂÎȘȚ]{2,}", text[e:e + 6]) or re.match(r"\s?[1-4](?!\d|[.,]\d)", text[e:e + 4])
                                        or not (re.search(r"\d\s*$", text[max(0, s - 6):s]) or re.match(r"\s?\d", text[e:e + 3]))
                                        or re.search(r"(?i)(?:joc|nivel|formațiun|formatiun)\w*\s+(?:de\s+)?$", text[max(0, s - 20):s])):
            continue                       # 'joc de rol', 'ROL 2' (a medical role level): not money
        if tok.casefold().startswith("escudo") and (not re.search(r"\d[\d.,\s]*$", text[max(0, s - 20):s]) or HERALDRY.match(text[e:e + 20])):
            continue                       # 'um escudo nacional': heraldry, not money
        if tok[:1] == "C" and tok.casefold() == "cruzeiro" and (regex.match(r"(?i)\s+do\s+Sul\b", text[e:e + 9])
                                                                  or not re.search(r"\d\s?$", text[max(0, s - 2):s])):
            continue                       # 'Cruzeiro do Sul', 'nº 153, Cruzeiro', 'RA XI - CRUZEIRO': a place, not money
        if tok == "cruzeiro" and HERALDRY.match(text[e:e + 20]) and not re.search(r"\d\s?$", text[max(0, s - 2):s]):
            continue                       # 'um cruzeiro em ouro' (a cross on a coat of arms): heraldry, not money
        if re.match(r"-[A-ZÀ-Ý]|\s+bord\b", text[e:e + 6]) or ("£" in tok and re.search(r"[A-Za-z]$", text[max(0, s - 1):s])):
            continue                       # FRANC-WARET (a place), franc bord (freeboard), o...927 (a misread of)
        if DENOMINATION.search(text[max(0, s - 60):s]) or CASH_TITLE.search(title):
            continue                       # a banknote or coin of that unit described, or an act on exchanging its cash
        if "$" in tok and ACT_CITE_PT.search(text[max(0, s - 160):s]):
            continue                       # an amount in the title of a cited act
        if in_open_quote(text, s) and (REPLACE_RX.search(text[e:e + 120]) or CUR_SKIP_LINE.search(text[:s])):
            continue                       # quoted old words being replaced, or a quoted schedule substituted
        if ACCOUNT_LINE.match(_line_of(text, s)) or CUR_SKIP_LINE.search(_line_of(text, s)):
            continue
        if len(tok) <= 2 and (not re.match(r"\s?\d", text[e:e + 3]) or text[e:e + 1] in ".)"
                              or CITE_CTX.search(text[max(0, s - 45):s])):
            continue                       # 'S. 1' / 'vom 13.4.2006 S 54' is a page, 'f)' a label
        line = _line_of(text, s)
        lo = text.rfind("\n", 0, s) + 1
        if ("|" in line or URLISH.search(line) or _quoted(text, s, e) or BUDGET.search(line) or editorial(text, s) or CURRENT_HOMONYM.match(text[e:e + 14])
                or _new_currency_rx(c).search(line) or CONVERT.search(line) or PARITY.search(line) or REPLACE_RX.search(line) or SPENT_LINE.search(line)
                or SPENT_LINE.search(title)
                or (pack.hist_rx and pack.hist_rx.search(line)) or (pack.amend_rx and pack.amend_rx.search(line))):
            continue
        # an amount for a past year ('for 1996', 'no mês de agosto de 1990') is history, not a rule
        if any(int(y) <= wd.year for y in YEAR.findall(line)) and not before:
            continue                       # a pre-change year in the same line: a past amount, a title, a history
        seen.add(c["name"])
        note = f" ({c['note']})" if c.get("note") else ""
        out.append(fault("staleName", row, act, line,
                         f"states an amount in {c['name']}, which ceased on {wd.isoformat()}{note}, in text in force from "
                         f"{pdate}", {"form": "currency", "currency": c["name"], "matched": text[s:e],
                                      "withdrawn": wd.isoformat(), "replaced_by": c.get("replaced_by"), "text_date": pdate},
                         "outdated", meta=meta, cc=cc))
    return out


# ---------------------------------------------------------------------------------------------------- body names
def _good_name(r):
    old, new = (r.get("old_name") or "").strip(), (r.get("new_name") or "").strip()
    if (r.get("confidence") or "").lower() != "high" or not old or not new or not r.get("date"):
        return False
    basis = (r.get("basis") or "").lower()
    try:
        cnt = int(r.get("count") or 0)
    except ValueError:
        cnt = 0
    if basis == "replace" and cnt < 3:
        return False
    toks = old.split()
    if not (2 <= len(toks) <= 10) or len(old) > 90 or re.search(r"[,;:()«»\"„“”\d]", old):
        return False
    if toks[0].casefold() in FUNCTION_START or toks[-1].casefold() in FUNCTION_START or len(toks[0]) < 3:
        return False
    if old.lower() != old.upper() and not CASED.match(old):
        return False                                   # a cased script: a name starts with a capital
    if FUNCTIONAL.search(old):
        return False                                   # 'the ministry responsible for health': a role, not a name
    if old.casefold() == new.casefold() or old.casefold() in new.casefold() and len(new) - len(old) < 4:
        return False
    return True


def names(cc):
    """(compiled regex of old names, {old_casefold: dict}) for a country: high-confidence, specific names only."""
    if ("names", cc) not in _cache:
        info = {}
        p = REF / "names" / f"{cc}.csv"
        if p.exists():
            with open(p, encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh):
                    if _good_name(r):
                        k = r["old_name"].strip().casefold()
                        if k not in info:
                            info[k] = dict(old=r["old_name"].strip(), new=r["new_name"].strip(), date=str(r["date"]).strip(),
                                           source=r.get("source") or "", basis=r.get("basis"))
        rx = None
        if info:
            alts = sorted((regex.escape(k) for k in info), key=len, reverse=True)
            rx = regex.compile(r"(?<!\w)(?:" + "|".join(alts) + r")(?!\w)", regex.I)
        _cache[("names", cc)] = (rx, info)
    return _cache[("names", cc)]


def _trie(words):
    t = {}
    for w in words:
        d = t
        for ch in w:
            d = d.setdefault(ch, {})
        d[""] = 1

    def emit(d):
        ks = sorted(k for k in d if k)
        if not ks:
            return ""
        alts = [re.escape(k) + emit(d[k]) for k in ks]
        s = alts[0] if len(alts) == 1 else "(?:" + "|".join(alts) + ")"
        return "(?:" + s + ")?" if "" in d else s
    return emit(t)


def prefilter(cc):
    """a fast test on the case-folded text (a trie of the case-folded old names) before the exact match"""
    if ("pre", cc) not in _cache:
        rx, info = names(cc)
        _cache[("pre", cc)] = re.compile(_trie(info)) if info else None
    return _cache[("pre", cc)]


def names_use(cc):
    """{old_casefold: {acts, after, hits}} from names_use_build(); None when not built (then no name faults)."""
    if ("use", cc) not in _cache:
        p = USE / f"{cc}.json"
        _cache[("use", cc)] = json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
    return _cache[("use", cc)]


def _year(s):
    m = re.match(r"\s*(\d{4})", str(s or ""))
    return int(m.group(1)) if m else None


def _act_year(act, row=None):
    y = (act or {}).get("year")
    try:
        return int(y) if y else _year(_text_date(row or {}, act))
    except (TypeError, ValueError):
        return None


def _name_hits(text, rx, info):
    """(match, info) for old names whose match is not the start of the new name ('Ministry of Culture' in 'Ministry
    of Culture and Tourism'), not quoted, not in a line that amends or replaces"""
    for m in rx.finditer(text):
        d = info.get(m.group(0).casefold())
        if d is None:
            continue
        nw = d["new"].casefold()
        if nw.startswith(d["old"].casefold()) and text[m.start():m.start() + len(nw)].casefold() == nw:
            continue
        if _quoted(text, m.start(), m.end()):
            continue
        yield m, d


def pair_usable(d, use):
    """a rename pair is used only when acts made after the rename have (nearly) stopped using the old name"""
    u = (use or {}).get(d["old"].casefold())
    if not u:
        return False
    after, acts = u.get("after", 0), u.get("acts", 0)
    return acts > 0 and after <= 3 and (after <= 1 or after / acts < 0.05)


def name_faults(row, act, pack, ctx) -> list:
    cc = ctx["cc"]
    rx, info = names(cc)
    text = row.get("text") or ""
    use = names_use(cc)
    if rx is None or not text or use is None or ctx.get("amending") or not prefilter(cc).search(text.casefold()):
        return []
    head = f"{row.get('heading') or ''} {' '.join(row.get('context') or [])} {text[:160]}"
    if (TRANSITIONAL.search(head) or TRANSITIONAL.search(str((act or {}).get("title") or ""))
            or TRANS_PATH.search(row.get("prov_id") or "") or not act_gate(act, row)
            or SPENT_TITLE.search(str((act or {}).get("title") or ""))):
        return []
    act_id = row.get("act_id") or ""
    pdate = _text_date(row, act)
    out, seen = [], set()
    for m, d in _name_hits(text, rx, info):
        when = d["date"]
        if d["old"] in seen or str(when)[:10] > ctx["as_of"] or not pair_usable(d, use):
            continue
        if act_id and act_id in d["source"]:
            continue                                   # the renaming act
        ry = _year(when)
        if not pdate or (pdate < str(when)[:10] if len(str(when)) >= 10 else (_year(pdate) or 0) <= (ry or 9999)):
            continue                                   # text older than the rename: the name was right when written
        if d["new"].casefold() in text.casefold():
            continue                                   # the new name is printed too: a transition clause
        line = _line_of(text, m.start())
        if editorial(text, m.start()) or in_quote(text, m.start()) or EXECUTORY.search(line):
            continue                                   # quoted inserted words; the enacting formula, spent at adoption
        if cc == "tr" and (any(w[:1].islower() for w in d["old"].split()[1:]) or regex.match(r"\s*merkez kuru", text[m.end():m.end() + 14])):
            continue                                   # a phrase, not a name ('Bakanlıktan alacağı', '... merkez kuruluşu')
        lead = text[text.rfind("\n", 0, m.start()) + 1:m.start()]
        if PREAMBLE_CITE.match(lead) and (any(True for _ in pack.date_hits(lead)) or YEAR.search(lead)):
            continue                                   # Gelet op het besluit van 24 maart 2017 ...: a dated act cited by title
        back = text[max(text.rfind("\n", 0, m.start()) + 1, m.start() - 140):m.start()]
        if any(True for _ in pack.date_hits(back)) or YEAR.search(back[-60:]):
            continue                                   # 'decree of 7 May 2004 establishing the X agency': an act's title
        ahead = text[m.end():m.end() + 80]
        if ry and any(int(y) <= ry for y in YEAR.findall(ahead)):
            continue                                   # 'decision of the X of 24 September 2014': the body as it then was
        if (REPLACE_RX.search(line) or CONVERT.search(line) or (pack.hist_rx and pack.hist_rx.search(line))
                or (pack.amend_rx and pack.amend_rx.search(line))):
            continue
        seen.add(d["old"])
        out.append(fault("staleName", row, act, line,
                         f"names '{m.group(0)}', a body renamed '{d['new']}' ({when}), in text in force from {pdate}",
                         {"form": "name", "old_name": d["old"], "new_name": d["new"], "date": when, "text_date": pdate,
                          "source": d["source"]}, "names", meta=ctx["meta"], cc=cc))
    return out


def names_use_build(cc, out_dir=USE):
    """count, per old name, the acts that print it (outside amending, quoted and transitional text) and those of them
    made after the rename; written to names_use/<cc>.json for name_faults()"""
    import pyarrow.parquet as pq
    from lawlint.grammars import loader
    rx, info = names(cc)
    pre = prefilter(cc)
    res = {k: {"acts": 0, "after": 0, "hits": 0} for k in info}
    if rx is not None:
        acts = {r["act_id"]: r for r in pq.read_table(f"/data/lint/index/{cc}/acts.parquet").to_pylist()}
        seen_act = {}
        try:
            meta_langs = list(json.loads(Path(f"/data/lint/index/{cc}/META.json").read_text()).get("languages") or [])
        except (OSError, ValueError):
            meta_langs = []
        pf = pq.ParquetFile(f"/data/lint/index/{cc}/provisions.parquet")
        packs = {}
        for b in pf.iter_batches(batch_size=20000, columns=["act_id", "text", "in_force_from"]):
            for act_id, text, iff in zip(*(b.column(i).to_pylist() for i in range(3))):
                if not text or not pre.search(text.casefold()) or not rx.search(text):
                    continue
                act = acts.get(act_id) or {}
                lang = act.get("language") or ""
                if lang not in packs:
                    try:
                        packs[lang] = loader.pack_for(tuple(x for x in [lang] + meta_langs if x))
                    except Exception:
                        packs[lang] = None
                pk = packs[lang]
                if pk is not None and pk.amend_rx and pk.amend_rx.search(text):
                    continue
                ay = _act_year(act, {"in_force_from": iff})
                for m, d in _name_hits(text, rx, info):
                    if REPLACE_RX.search(_line_of(text, m.start())):
                        continue
                    k = d["old"].casefold()
                    res[k]["hits"] += 1
                    if (act_id, k) in seen_act:
                        continue
                    seen_act[(act_id, k)] = 1
                    res[k]["acts"] += 1
                    ry = _year(d["date"])
                    if ay and ry and ay > ry and act_id not in d["source"]:
                        res[k]["after"] += 1
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    (Path(out_dir) / f"{cc}.json").write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
    return res


# ---------------------------------------------------------------------------------------------------- deadlines
def in_quote(text, s):
    """the position sits inside quotation marks opened earlier in the provision (an amendment's quoted new words)"""
    pre = text[:s]
    if pre.count("«") > pre.count("»") or pre.count("‘") > pre.count("’"):
        return True
    if "„" in pre:                                     # „X“ (de, cs) or „X” (pl, hu, ro)
        if pre.count("„") > pre.count("“") + pre.count("”"):
            return True
    elif pre.count("“") > pre.count("”"):
        return True
    return pre.count('"') % 2 == 1


def in_open_quote(text, s):
    """in_quote, and the quotation also closes after the position (a stray scanned quote mark opens nothing)"""
    if not in_quote(text, s):
        return False
    post = text[s:]
    return any(c in post for c in ("»", "’", "“", "”", chr(34)))


def editorial(text, s):
    """a publisher's note: a note line, an open '(Anm.: ...' bracket, or an Italian AGGIORNAMENTO block"""
    line = text[text.rfind("\n", 0, s) + 1:s]
    if NOTE_LINE.match(line):
        return True
    for o, c in (("(Anm", ")"), ("(Note", ")"), ("[Nota", "]"), ("(N.d.R", ")")):
        k = text.rfind(o, 0, s)
        if k >= 0 and c not in text[k:s]:
            return True
    return bool(AGG.search(text, 0, s) or NOTES_AFTER_RULE.search(text, 0, s))


# duty forms the language packs lack, used only on the deadline path (its hits go to the spent list, never to faults)
DUTY_EXTRA = re.compile(
    r"\b(?:mora(?:ju|mo|te|jo)?|morajo|je povinn\w*|sú povinn\w*|sa musí|musia|musí|"
    r"(?:hat|haben|ist|sind)\b[^.;\n]{0,80}?\bbis zum|prüf\w*\b[^.;\n]{0,40}?\bbis zum|"
    r"devr(?:a|ont) être|doi(?:t|vent) être|suivent, au plus tard|a más tardar|se zaključi|"
    r"shall|must)\b", re.I)
# a version formula ('ve znění účinném ode dne ...') names the wording in force, not the history of the line
HIST_VERSION = re.compile(r"\bve znění účinném\b", re.I)


# '. ' after a number or a short abbreviation ('člankom 6. ovoga', 'ods. 4', 'Abs. 2') does not end the sentence
_NOT_STOP = re.compile(r"(?:\d|\b(?:ods|odst|odd|Abs|Art|art|čl|st|stav|br|no|No|Nr|nr|par|písm|pism|al|t|toč|tč|lit|Bd|vol|resp|tzv|napr|např|zb|Sb|Coll|bzw|vgl|ggf|pkt|poz))$")


def _sent_stop(text, s):
    k = text.rfind(". ", 0, s)
    while k >= 0 and _NOT_STOP.search(text[max(0, k - 6):k]) and s - k < 251:
        k = text.rfind(". ", 0, k)
    return k


def expired_faults(row, act, pack, ctx) -> list:
    text = row.get("text") or ""
    out, meta, cc, as_of = [], ctx["meta"], ctx["cc"], ctx["as_of"]
    duty_rx = pack.duty_rx
    if not (duty_rx and pack.deadline_rx) or ctx.get("amending"):
        return out                                     # amending text: its dates belong to the amended act
    if not act_gate(act, row) or TRANS_PATH.search(row.get("prov_id") or ""):
        return out                                     # treaties; transitional articles of appended amending decrees
    ay = _act_year(act, row)
    unknown = (act or {}).get("status") in (None, "unknown")
    for s, e, dt, raw, wd in pack.date_hits(text):
        if dt is None or dt.isoformat() >= as_of:
            continue
        if dt.year < 1990:
            continue                                   # a pre-1990 deadline sits in a spent act far more often than not
        pre = text[max(0, s - 40):s]
        m = pack.deadline_rx.search(pre)
        if not m or pre[m.end():].strip(" ,the") != "":
            continue
        line = _line_of(text, s)
        hm = pack.hist_rx.search(line) if pack.hist_rx else None
        if hm and HIST_VERSION.fullmatch(hm.group(0)):
            hm = pack.hist_rx.search(HIST_VERSION.sub(" ", line))
        if PREAMBLE.match(line) or hm:
            continue
        # a deadline is a duty and a date by which it is done. A 'before' date ahead of the duty is a criterion
        # ('placed on the market before 20 April 2016 shall not ...', 'born on or before ...'), as is any date in an
        # 'if/where' clause; 'by'/'no later than' dates may come before or after the duty word.
        a = max(_sent_stop(text, s), text.rfind("\n", 0, s), text.rfind(";", 0, s), s - 251) + 1
        ends = [x for x in (text.find(". ", e), text.find("\n", e), text.find(";", e)) if x >= 0]
        b = min(ends + [e + 150])
        before, after = text[a:s], text[e:b]
        if CONDITIONAL.search(text[max(text.rfind("\n", 0, s) + 1, s - 250):s]):
            continue
        weak = bool(WEAK_DL.search(m.group(0)))
        ps = max(0, s - 40) + m.start()
        if weak and PARTICIPLE.search(text[max(0, ps - 40):ps]):
            continue                                   # 'existant avant le ...', 'construits avant ...': a criterion
        if not (duty_rx.search(before) or (not weak and duty_rx.search(after))
                or DUTY_EXTRA.search(before) or (not weak and DUTY_EXTRA.search(after))):
            continue
        if in_quote(text, s) or editorial(text, s):
            continue
        if row.get("in_force_from") and str(row["in_force_from"])[:10] > dt.isoformat():
            continue
        if ay and dt.year < ay - 10:
            continue                                   # long before the act itself: a past period, not a deadline
        out.append(fault("expired", row, act, line, f"a deadline of {raw}, passed, still worded as binding",
                         {"form": "deadline", "date": dt.isoformat(), "phrase": m.group(0)}, "outdated",
                         basis="reading", meta=meta, cc=cc))
    return out


def late_extension_faults(row, act, pack, ctx) -> list:
    """an amending text replaces one date by a later one ('31 December 2023' by '31 December 2024') although the
    replaced date had passed before the amendment took effect: the rule lapsed in between"""
    text = row.get("text") or ""
    if not (pack.amend_rx and pack.amend_rx.search(text)) or not act_gate(act, row):
        return []
    eff = str(row.get("in_force_from") or (act or {}).get("in_force_from") or (act or {}).get("date_enacted") or "")[:10]
    ay = _act_year(act, row)
    out, seen = [], set()
    hits = [h for h in pack.date_hits(text) if h[2] is not None]
    for (s1, e1, d1, raw1, _), (s2, e2, d2, raw2, _) in zip(hits, hits[1:]):
        if s2 - e1 > 160 or "\n" in text[e1:s2] or not (d1 < d2) or d1.isoformat() >= ctx["as_of"]:
            continue
        mid = text[e1:s2]
        if not (REPLACE_RX.search(mid) or (pack.amend_rx and pack.amend_rx.search(mid))):
            continue
        if ACT_NO.search(text[max(0, s1 - 45):s1]) or ACT_NO.search(text[max(0, s2 - 45):s2]):
            continue                                   # 'law no. 7638 of 19.11.1992' -> another act: a citation, no limit
        pre1 = text[max(0, s1 - 40):s1]
        dl = pack.deadline_rx.search(pre1) if pack.deadline_rx else None
        bare = re.search(r"[«„“\"']\s*$", pre1)
        if not (bare or (dl and pre1[dl.end():].strip(" ,the") == "")):
            continue                                   # 'l'arrêté royal du 26 septembre 1994': a date naming an act
        if not (_quoted(text, s1, e1) or _quoted(text, s2, e2) or re.search(r"[«„“\"']", text[max(0, s1 - 3):s1])):
            continue                                   # dates written as words of the amendment, not as its wording
        late = (eff and eff > d1.isoformat()) or (not eff and ay and ay > d1.year)
        if not late or (d1, d2) in seen:
            continue
        seen.add((d1, d2))
        out.append(fault("expired", row, act, _line_of(text, s1),
                         f"moves '{raw1}' to '{raw2}', but '{raw1}' had passed before this amendment took effect "
                         f"({eff or ay}): the rule lapsed in between", {"form": "late_extension", "old": d1.isoformat(),
                                                                         "new": d2.isoformat(), "effective": eff or ay},
                         "outdated", basis="reading", meta=ctx["meta"], cc=ctx["cc"]))
        out[-1]["subkind"] = "lateExtension"          # sub-tag of expired; id keeps kind 'expired'
    return out


SUN_SELF = (r"(?:this|the present) (?:Act|Ordinance|Order|Regulations?|Rules|section|Part|Schedule|Decree|Proclamation)|"
        r"(?:le |la )?présente? (?:loi|ordonnance|décret|arrêté|article|chapitre|section|disposition)|le présent (?:article|décret|arrêté|chapitre|titre)|"
        r"(?:dieses?|diese) (?:Gesetz|Verordnung|Vorschrift|Paragraph|Abschnitt)|"
        r"(?:deze|dit) (?:wet|besluit|regeling|artikel|hoofdstuk|paragraaf|verordening)|"
        r"(?:la presente|este|esta|el presente) (?:ley|decreto|real decreto|orden|artículo|disposición|resolución|reglamento)|"
        r"(?:esta|este|a presente|o presente) (?:lei|decreto|portaria|artigo|resolução|medida provisória)")
SUN_END = (r"(?:shall|will) (?:expire|cease to have effect|cease to be in force|lapse|remain in force until|continue in force until|have effect until|be in force until)|expires? on|"
       r"cesse(?:ra)? d'(?:être en vigueur|avoir effet|produire (?:ses )?effets?|être applicable(?! jusqu))|(?:est|sont|reste|restent|demeure|demeurent) (?:applicables?|en vigueur) jusqu'au|s'applique jusqu'au|"
       r"tritt [^.\n]{0,30}außer Kraft|gilt bis|"
       r"treedt [^.\n]{0,30}buiten werking|vervalt (?:met ingang van|op)|"
       r"(?:estará|permanecerá|regirá|estarán) vigente hasta|tendrá vigencia hasta|regirá hasta|"
       r"vigorará até|vigerá até|terá vigência até|vigorará pelo prazo")
SUNSET = regex.compile(r"(?i)(?<!\w)(?:" + SUN_SELF + r")\b[^.;\n]{0,80}?(?:" + SUN_END + r")[^.;\n]{0,40}?((?:19[5-9]|20[0-2])\d)(?!\d)")
SUN_WHOLE = regex.compile(r"(?i)^(?:(?:this|the present|le |la |el |dieses?|diese|deze|dit|la presente|este|esta|el presente|a presente|o presente)\s*)?"
                          r"(?:présente?\s+|real\s+)?(?:act|ordinance|order|regulation|rules|decree|proclamation|loi|ordonnance|décret|arrêté|"
                          r"gesetz|verordnung|wet|besluit|regeling|verordening|ley|decreto|orden|resolución|reglamento|lei|portaria|resolução|medida)")
SUN_SAVING = regex.compile(r"(?i)restent|demeurent?\b|reste applicable|antérieure? (?:au|à la) présent|rédaction antérieure|version antérieure|dans leur rédaction|bleven|blijven|seguirán|continuarão|"
                           r"continue to apply|apart from")

SUN_NOTE = regex.compile(r"(?i)^\s*(?:>|t[ée]ngase en cuenta|conform[ée]ment (?:à|au|aux)\b|nota\b|note\b|NOTE\s*:)")
SUN_CRIT = regex.compile(r"(?i)on or (?:before|after)|or upon|avant le|au plus tard|\[nvdr|\(nvdr")
SUN_OPEN = regex.compile(r"(?i)^[^.;\n]{0,25}?(?:\bou,? si\b|prolong|or,? if\b|unless extended|o hasta|ou até|of zoveel)")


AMEND_TITLE = re.compile(r"\((?:Second |Third |Fourth )?Amendment\) Act|\bAmendment Act\b|\bfurther to amend\b", re.I)


def sunset_hits(row, act, pack, ctx):
    """a provision that limits its own time ('this section shall cease to have effect on 31 July 2007', 'le présent
    article est applicable jusqu'au 31 décembre 2022') with the date passed while the row is printed as live.
    Yields (start, line, date, whole): whole = the act limits itself (it lapsed: a spent item, not a fault)."""
    text = row.get("text") or ""
    if ctx.get("amending") or not act_gate(act, row) or not SUNSET.search(text):
        return
    for m in SUNSET.finditer(text):
        s = m.start()
        if in_quote(text, s) or editorial(text, s):
            continue
        dates = [d for d in pack.date_hits(text[m.start():m.end() + 30]) if d[2] is not None] if pack else []
        dt = dates[0][2].isoformat() if dates else f"{m.group(1)}-12-31"
        if dt >= ctx["as_of"]:
            continue
        line = _line_of(text, s)
        if NOTE_LINE.match(line) or PREAMBLE.match(line) or SUN_NOTE.match(line):
            continue                                   # an editor's note under the text, not the text
        win = text[max(text.rfind("\n", 0, s) + 1, text.rfind(". ", 0, s) + 1, text.rfind("; ", 0, s) + 1, s - 160):min(len(text), m.end() + 80)]
        if SUN_CRIT.search(win) or "»" in text[m.end():(text.find("\n", m.end()) + 1 or len(text))]:
            continue                                   # a date as a criterion, an editor's note, or quoted words
        if SUN_OPEN.search(text[m.end():m.end() + 80]):
            continue                                   # 'until 30 August 2020 or, if extended, ...': the term runs on
        back = text[max(text.rfind("\n", 0, s) + 1, s - 120):s]
        head = f"{row.get('heading') or ''} {' '.join(row.get('context') or [])} {text[:160]} {(act or {}).get('title') or ''}"
        whole = (bool(SUN_WHOLE.match(m.group(0))) or bool(SUN_SAVING.search(m.group(0))) or bool(SUN_SAVING.search(back))
                 or bool(TRANSITIONAL.search(head)) or bool(TRANS_PATH.search(row.get("prov_id") or ""))
                 or bool(AMEND_TITLE.search((act or {}).get("title") or "")))   # a temporary section in an amending act
        yield s, line, dt, whole, m.group(0)


def sunset_faults(row, act, pack, ctx) -> list:
    out = []
    for s, line, dt, whole, ph in sunset_hits(row, act, pack, ctx):
        if whole:
            continue
        out.append(fault("expired", row, act, line, f"limited to {dt} by its own words; that date has passed and the text is still printed as in force",
                         {"form": "sunset", "date": dt, "phrase": ph[:160]}, "outdated", basis="reading", meta=ctx["meta"], cc=ctx["cc"]))
        break
    return out


def outdated_faults(row, act, pack, ctx) -> list:
    """currency staleName + expired deadlines (the former wording.outdated_faults)"""
    if not (row.get("text") or "").strip():
        return []
    return currency_faults(row, act, pack, ctx) + sunset_faults(row, act, pack, ctx)


def spent_items(row, act, pack, ctx) -> list:
    """dated provisions whose date has passed (statute-law-revision candidates, not faults): a deadline that passed, or
    an amendment that moved a date already passed. Judged provisions of this form were one-off or dated provisions
    (spent), so they are listed here and never reported as expired."""
    if not (row.get("text") or "").strip():
        return []
    out = []
    for f in expired_faults(row, act, pack, ctx) + late_extension_faults(row, act, pack, ctx):
        ev = json.loads(f.get("evidence") or "{}") if isinstance(f.get("evidence"), str) else (f.get("evidence") or {})
        out.append({"cc": ctx["cc"], "kind": "expired", "subkind": f.get("subkind"),
                    "act_id": f.get("act_id"), "prov_id": f.get("prov_id"), "citation": f.get("citation"),
                    "official_url": f.get("official_url"),
                    "date": ev.get("date") or ev.get("old"), "event": "deadline passed" if ev.get("form") == "deadline"
                    else "date moved after it had passed", "phrase": ev.get("phrase"), "words": f.get("words"),
                    "act_status": (act or {}).get("status")})
    for s, line, dt, whole, ph in sunset_hits(row, act, pack, ctx):
        if whole:
            out.append({"cc": ctx["cc"], "kind": "expired", "subkind": None,
                        "act_id": row.get("act_id"), "prov_id": row.get("prov_id"), "citation": row.get("citation"),
                        "official_url": row.get("official_url") or (act or {}).get("official_url"), "date": dt,
                        "event": "time limit in its own words passed", "phrase": ph[:160], "words": line[:300],
                        "act_status": (act or {}).get("status")})
    return out


def faults(row, act, pack, ctx) -> list:
    if not (row.get("text") or "").strip():
        return []
    sp = ctx.get("spent_sink")
    if sp is not None:
        sp.extend(spent_items(row, act, pack, ctx))
    return outdated_faults(row, act, pack, ctx) + name_faults(row, act, pack, ctx)
