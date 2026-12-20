"""absorb: whole-corpus screen for nodes that absorb what should be separate nodes.

Interface (stable):
    python -m compiler.tests.shared.absorb <shard_dir> [--family F] [--out hits.tsv] [--stats stats.json]
    scan_shard(shard_dir, family) -> (hits: list[Hit], stats: dict)
    scan_tree(rows, blob) -> list[Hit]      rows: node rows of one tree; blob(sha) -> bytes|None

A shard dir holds tables/node.jsonl[.gz] and blobs/<sha256> (or blobs/blobs.tar.gz).
A node's OWN text is its segments minus its children's segments.  A hit is a line of
a node's own text that begins with a marker that should start a new node, on a line
other than the node's first line.  Classes:
    provision  article/section markers (all languages held) inside another node
    paragraph  numbered paragraph markers ((2), 2.) in a node, where the same tree
               splits such paragraphs elsewhere (inconsistent split)
    division   chapter/part/section/title headings inside a node
    annex      annex/schedule/appendix headings inside a node
    signature  closing formulas, place-date lines and signers inside a node
    enacting   enacting formula inside a title/heading/provision
    judgment   section/operative-part markers of decisions inside another node
    dup_label  two sibling nodes of the same kind with the same printed label
Each hit has conf "high" (counted in the rate) or "low" (inserted or quoted text,
notes, annex bodies; listed but not counted).
TSV columns: HIT_COLUMNS.
"""
from __future__ import annotations

DETECTOR = "v3"  # stats tag; mirrors (e.g. preflight) should read this constant

import gzip
import io
import json
import os
import re
import sys
import tarfile
from collections import defaultdict
from typing import Callable, Iterable, NamedTuple, Optional

HIT_COLUMNS = ("family", "shard", "tree_id", "unit", "format", "node_key", "kind", "label",
               "cls", "lang", "conf", "marker", "blob", "offset", "excerpt")


class Hit(NamedTuple):
    family: str
    shard: str
    tree_id: str
    unit: str
    format: str
    node_key: str
    kind: str
    label: str
    cls: str
    lang: str
    conf: str
    marker: str
    blob: str
    offset: int
    excerpt: str


_D = r"(?:[0-9٠-٩۰-۹０-９]+|[IVXLC]+\b)"
_N = r"[0-9٠-٩۰-۹０-９]+"
_K = r"[0-9０-９一二三四五六七八九十百千〇]+"
_ORD_ES = r"(?:PRIMER[OA]?|SEGUND[OA]|TERCER[OA]?|CUART[OA]|QUINT[OA]|SEXT[OA]|S[EÉ]PTIM[OA]|SETIM[OA]|OCTAV[OA]|NOVEN[OA]|D[EÉ]CIM[OA]|[ÚU]NIC[OA]|Primer[oa]?|Segund[oa]|Tercer[oa]?|Cuart[oa]|Quint[oa]|Únic[oa]|Unic[oa])"
_END = r"(?=\s|$|[.:\-–—)])"

# (class, lang, regex) ; regex is matched at line start after _PREFIX
PROVISION = [
    ("vi", r"Điều\s+" + _N + r"[a-zđ]?\s*[.:]"),
    ("es/pt", r"(?:Art\.|Artigo|ARTIGO|Artículo|ARTÍCULO|ARTICULO|Articulo)\s*" + _N + r"\s*(?:[º°ºo]|\.|-|–|:|bis|ter)"),
    ("ko", r"제\s*" + _N + r"\s*조(?:의\s*" + _N + r")?(?=\s|\(|$)"),
    ("zh/ja", r"第" + _K + r"[条條](?:の" + _K + r")?(?:之" + _K + r")?(?=\s|　|$|[（(：:])"),
    ("en/fr", r"(?:Article|ARTICLE|Art\.|ART\.)\s+" + _N + r"(?:er|re)?[A-Za-z]?\s*(?:[.:\-–—]|$)"),
    ("en/fr", r"(?:Article|ARTICLE)\s+(?:1er|premier|PREMIER)\s*(?:[.:\-–—]|$)"),
    ("slavic-cyr", r"(?:Член|Чл\.|Члан|Статья|Стаття|Статия|Стаћа)\s*" + _N + r"[а-я]?\.?(?=\s|$)"),
    ("ar/fa", r"(?:ماده|مادة|المادة|الفصل|الماده)\s*" + _N + r"\s*(?:[-–:.]|$)"),
    ("de/at/ch", r"(?:§|Art\.)\s*" + _N + r"[a-z]?\.?\s*(?=$|[A-ZÄÖÜ(])"),
    ("pl/cs/sk", r"(?:Art\.|§|Čl\.|čl\.|Článek|Článok|Člen|Član|Članak|Clanak|Član)\s*" + _N + r"[a-z]?\.(?=\s|$)"),
    ("nl/nordic", r"(?:Artikel|ARTIKEL|Art\.)\s+" + _N + r"[a-z]?\.?(?=\s*$)"),
    ("it", r"(?:Art\.|Articolo|ARTICOLO)\s*" + _N + r"(?:-?(?:bis|ter|quater))?\.?(?=\s*$|\s+[-–(])"),
    ("ro", r"(?:Articolul|ARTICOLUL|Art\.)\s*" + _N + r"(?=\s*$|\s*[.:\-–])"),
    ("hu", _N + r"\.\s*§(?=\s|$)"),
    ("tr", r"(?:MADDE|Madde)\s*" + _N + r"\s*[-–—:.]"),
    ("id/ms", r"(?:Pasal|PASAL|Seksyen|Section)\s+" + _N + r"[A-Z]?(?=\s*$)"),
    ("th", r"มาตรา\s*[0-9๐-๙]+(?=\s|$)"),
    ("en-us", r"(?:SEC\.|Sec\.|SECTION|§)\s*" + _N + r"[A-Za-z]?\.(?=\s|$)"),
    ("lt/lv/ee", r"(?:" + _N + r"\s*straipsnis|" + _N + r"\.\s*pants|§\s*" + _N + r"\.)(?=\s|$)"),
    ("el", r"(?:Άρθρο|ΑΡΘΡΟ|Αρθρο)\s*" + _N + r"(?=\s|$|[.:])"),
    ("fi/se/dk", _N + r"\s*§(?=\s*$)"),
]

DIVISION = [
    ("fr", r"(?:TITRE|CHAPITRE|LIVRE|Chapitre|Titre|Section|SECTION|Sous-section)\s+(?:" + _D + r"|[Ii]er|PREMIER|premier|UNIQUE|unique)\b"),
    ("en", r"(?:CHAPTER|PART|Chapter|Part|DIVISION|Division|Subdivision|SUBPART|Subpart)\s+" + _D + r"[A-Z]?(?=\s*$|\s*[-–—.:]|\s+[A-Z])"),
    ("es/pt", r"(?:T[ÍI]TULO|CAP[ÍI]TULO|Cap[íi]tulo|SECCI[ÓO]N|SEÇÃO|SECÇÃO|Secci[óo]n|Seção|LIBRO|LIVRO)\s+(?:" + _D + r"|" + _ORD_ES + r")\b"),
    ("de", r"(?:Abschnitt|ABSCHNITT|Kapitel|KAPITEL|Teil|TEIL|Titel|Unterabschnitt)\s+" + _D + r"\b|" + _N + r"\.\s+(?:Abschnitt|Kapitel|Teil|Titel)\b"),
    ("nl", r"(?:Hoofdstuk|HOOFDSTUK|Afdeling|AFDELING|Paragraaf|Titel)\s+" + _D + r"[a-z]?\b"),
    ("pl/cs/sk", r"(?:Rozdział|ROZDZIAŁ|DZIAŁ|Dział|ČÁST|Část|HLAVA|Hlava|Oddíl|ODDIEL|Oddiel|ČASŤ|Časť)\s+" + _D + r"\b"),
    ("it", r"(?:CAPO|Capo|TITOLO|Titolo|SEZIONE|Sezione)\s+" + _D + r"\b"),
    ("ro", r"(?:CAPITOLUL|Capitolul|SECȚIUNEA|SECŢIUNEA|Secțiunea|TITLUL|Titlul)\s+(?:" + _D + r"|[aâ]?\s*" + _N + r"-a)\b"),
    ("slavic", r"(?:ГЛАВА|Глава|РАЗДЕЛ|Раздел|ГЛАВА|Poglavlje|POGLAVLJE|Glava|GLAVA|Odjeljak|Dio|DIO)\s+" + _D + r"\b"),
    ("ar", r"(?:الباب|الفصل|القسم)\s+(?:الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر|" + _N + r")\b"),
    ("zh/ja", r"第" + _K + r"[章節节編编款](?=\s|　|$)"),
    ("ko", r"제\s*" + _N + r"\s*[장절관편](?=\s|$)"),
    ("vi", r"(?:Chương|CHƯƠNG|Mục|MỤC)\s+" + _D + r"\b"),
    ("id", r"(?:BAB|Bagian|BAGIAN)\s+(?:" + _D + r"|Kesatu|Kedua|Ketiga|KESATU|KEDUA)\b"),
    ("tr", r"(?:BÖLÜM|KISIM)\s*" + _D + r"?\b|(?:BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ)\s+(?:BÖLÜM|KISIM)\b"),
    ("hu", r"(?:" + _D + r"\.\s*(?:FEJEZET|Fejezet|CÍM|RÉSZ))\b"),
    ("el", r"(?:ΚΕΦΑΛΑΙΟ|Κεφάλαιο|ΜΕΡΟΣ|ΤΜΗΜΑ)\s+\S+"),
]
ANNEX = [
    ("hu", r"(?:\d+\.\s+)?(?:MELLÉKLET|Melléklet|melléklet)\b"),
    ("hr", r"(?:PRILOG|Prilog)\s+[IVX]+\b"),
    ("en", r"(?:ANNEX|Annex|SCHEDULE|Schedule|APPENDIX|Appendix|ANNEXURE|Annexure|EXHIBIT|Exhibit|ATTACHMENT)(?:\s+(?:" + _D + r"|[A-Z])\b|\s*$)"),
    ("fr", r"(?:ANNEXE|Annexe)(?:\s+(?:" + _D + r"|[A-Z]|unique)\b|\s*$)"),
    ("es/pt", r"(?:ANEXO|Anexo|APÉNDICE|Apéndice)(?:\s+(?:" + _D + r"|[A-Z]|[ÚU]NICO)\b|\s*$)"),
    ("de/nl", r"(?:ANLAGE|Anlage|ANHANG|Anhang|BIJLAGE|Bijlage)(?:\s+(?:" + _D + r"|[A-Z])\b|\s*$)"),
    ("de", r"(?:BEILAGE|Beilage)(?:\s+(?:" + _D + r"|[A-Z])\b|\s*$|(?=\s+Paritätische Kommission\b))"),
    ("pl/cs/sk/slavic", r"(?:Załącznik|ZAŁĄCZNIK|Příloha|PŘÍLOHA|Príloha|PRÍLOHA|Prilog|PRILOG|Priloga|ПРИЛОЖЕНИЕ|Приложение|Додаток)(?:\s+(?:nr\s*|č\.\s*|№\s*|br\.\s*)?" + _N + r"\b|\s*$)"),
    ("it/ro", r"(?:ALLEGATO|Allegato|ANEXA|Anexa|ANEXĂ)(?:\s+(?:nr\.\s*)?(?:" + _D + r"|[A-Z])\b|\s*$)"),
    ("zh/ja", r"(?:附件|附表|別表|别表|附録|附則|附则)(?:" + _K + r")?(?=\s|　|$|[（(：:])"),
    ("ko", r"(?:부칙|별표|별지)(?=\s|$|[<(])"),
    ("ar", r"(?:الملحق|ملحق)(?:\s+(?:رقم\s*)?" + _N + r")?\s*$"),
    ("vi/id", r"(?:PHỤ LỤC|Phụ lục|LAMPIRAN|Lampiran)(?:\s+" + _D + r")?\b"),
]
SIGNATURE = [
    ("de", r"(?:Geschehen (?:zu|in)|Unterzeichnet (?:zu|in|am))\b"),
    ("it", r"Ordiniamo che il presente\b"),
    ("en", r"Given under my Seal\b"),
    ("pt", r"(?:Visto e aprovado em Conselho|Aprovad[oa] em|Promulgad[oa] em|Assinad[oa] em)\b"),
    ("es", r"San José,\s*(?=\d{1,2} de )"),
    ("uk", r"Голова Верховної Ради України\b"),
    ("es", r"(?:Publ[íi]quese|PUBL[ÍI]QUESE|Comun[íi]quese|COMUN[ÍI]QUESE|Dado en|DADO EN|Dada en|Reg[íi]strese|Cúmplase|Dése al Registro|Dé?se cuenta|Por tanto:? Ejecútese|Por tanto,? ordeno)\b"),
    ("pt", r"(?:Palácio d[oa]s?|PALÁCIO D[OA]|Bras[íi]lia,\s*" + _N + r"|Publique-se|Registe-se|Cumpra-se|Dado em|Sala das Sessões)\b"),
    ("fr", r"(?:Fait à|Fait le|Donné à|Par le (?:Président|Premier ministre|Roi)\s*[:,]|Le Président de la République,?\s*$|Le Premier ministre,?\s*$)"),
    ("en", r"(?:IN WITNESS WHEREOF|In witness whereof|Given under my hand|GIVEN under|Dated (?:at|this)|Made (?:at|this)|Passed (?:by|in) the .{0,40}this|By Command|BY ORDER OF|By order of the)\b"),
    ("de", r"(?:Der Bundespräsident\s*$|Die Bundeskanzlerin\s*$|Der Bundeskanzler\s*$|Bonn, den|Berlin, den|Wien, am|Bern, den|Gegeben zu|Ausgefertigt)"),
    ("pl", r"(?:Prezydent Rzeczypospolitej|Prezes Rady Ministrów\s*:?\s*$|Minister\s+\w+\s*:?\s*\S*\s*$|Marszałek Sejmu)"),
    ("cs/sk/hu", r"(?:v\.\s*r\.\s*$|Predseda vlády|předseda vlády\s*$|Prezident republiky\s*$|ZÁRADÉK|Budapest,\s*" + _N + r")"),
    ("vi", r"(?:Nơi nhận\s*:|TM\.\s|KT\.\s|CHỦ TỊCH\s*$|THỦ TƯỚNG\s*$|BỘ TRƯỞNG\s*$|Hà Nội, ngày)"),
    ("lv/lt/ee", r"(?:Ministru prezident[sei]|Valsts prezident[sei]|Rīgā\s+" + _N + r"|Respublikos Prezident|Tallinn,?\s*" + _N + r")"),
    ("ru/uk", r"(?:Президент Российской Федерации|Президент України|Москва, Кремль|м\.\s*Київ)"),
    ("ar", r"(?:صدر\s+(?:في|ب)|حرر\s+في|رئيس الجمهورية\s*$)"),
    ("it", r"(?:Dato a Roma|Data a Roma|IL PRESIDENTE DELLA REPUBBLICA\s*$|Visto, il Guardasigilli)"),
    ("nl", r"(?:Gegeven te|Lasten en bevelen dat|Gedaan te)\b"),
    ("id/ms", r"(?:Salinan sesuai dengan aslinya|SALINAN SESUAI DENGAN ASLINYA|Ditetapkan di|DITETAPKAN DI|Diundangkan di|DIUNDANGKAN DI|NIP\.?\s*" + _N + r")"),
]
ENACTING = [
    ("es", r"(?:EL (?:SENADO|CONGRESO) Y (?:LA )?C[ÁA]MARA DE|DECRETA\s*:|D E C R E T A|RESUELVE\s*:|R E S U E L V E|SANCIONAN CON FUERZA|HA DADO LA LEY SIGUIENTE|ACUERDA\s*:)"),
    ("pt", r"(?:DECRETA\s*:|RESOLVE\s*:|Faço saber que|FAÇO SABER QUE|O PRESIDENTE DA REPÚBLICA,? (?:no uso|faço))"),
    ("fr", r"(?:D[ÉE]CR[ÈE]TE\s*:|ARR[ÊE]TE\s*:|A ADOPT[ÉE]|L'Assemblée nationale a adopté|Le Sénat et la Chambre)"),
    ("en", r"(?:BE IT ENACTED|Be it enacted|NOW,? THEREFORE|ENACTED by|IT IS HEREBY ORDERED)"),
    ("de", r"(?:Der Bundestag hat (?:mit Zustimmung )?(?:das folgende|folgendes)|Die Bundesversammlung .{0,40}beschliesst|verordnet\s*:)"),
]
JUDGMENT = [
    ("fr", r"(?:MOYENS? ANNEXES? au présent arrêt|AUX MOTIFS QUE)\s*$"),
    ("fr", r"Sur la demande de [^:;,!?\n.]{3,145},\s*$"),
    ("fr", r"Sur les [^:;,!?\n.]{3,130} :(?= En application de )"),
    ("nl", r"ONTSTAAN EN LOOP VAN (?:HET GEDING|DE GEDINGEN)\s*$"),
    ("en", r"Judgment\s*$"),
    ("fr", r"(?:PAR CES MOTIFS|Par ces motifs|DÉCIDE\s*:|D É C I D E|DECIDE\s*:|Exposé du litige|Réponse de la Cour|Portée et conséquences de la cassation|Faits et procédure|Examen du(?:s)? moyen|Sur le moyen)"),
    ("pl", r"(?:SENTENCJA|UZASADNIENIE|Uzasadnienie\s*$|POSTANAWIA\s*:?|ORZEKA\s*:?|WYROK\s*$|Postanowienie\s*$)"),
    ("de", r"(?:Tenor\s*$|Gründe\s*:?\s*$|Entscheidungsgründe\s*:?\s*$|Tatbestand\s*:?\s*$|G\s*r\s*ü\s*n\s*d\s*e|Leitsatz\s*$|Leitsätze\s*$|beschlossen\s*:|für Recht erkannt)"),
    ("nl", r"(?:BESLISSING\s*$|Beslissing\s*$|De beslissing|Overwegingen\s*$|BESLUIT\s*$|Uitspraak\s*$)"),
    ("it/es/pt", r"(?:P\.Q\.M\.|dispositivo\s*$|DISPOSITIVO\s*:?\s*$|FALLO\s*$|F A L L O|FALLAMOS|RESUELVE\s*:|ANTECEDENTES DE HECHO|FUNDAMENTOS DE DERECHO|ACORDAM\s*$)"),
    ("en", r"(?:ORDER\s*$|JUDGMENT\s*$|HELD\s*:|For these reasons|FOR THESE REASONS|IT IS ORDERED|DISPOSITION\s*$)"),
]

CLASSES = {"provision": PROVISION, "division": DIVISION, "annex": ANNEX,
           "signature": SIGNATURE, "enacting": ENACTING, "judgment": JUDGMENT}
_PREFIX = re.compile(r"^[\s#*>\-\u00a0\u3000\u200c\u200f\u200e|_]*")
_COMPILED = {c: [(lang, re.compile(p)) for lang, p in pats] for c, pats in CLASSES.items()}
_PARA = {"paren": re.compile(r"\((\d{1,3})[a-z]?\)\s"), "dot": re.compile(r"(\d{1,3})\.\s+\S"),
         "letter": re.compile(r"([a-z])\)\s")}
_QUOTE_OPEN = "«“„\"'‘‚「『"
_QUOTE_PAIRS = (("«", "»"), ("“", "”"), ("„", "“"), ("「", "」"), ("『", "』"))
_INSERT = re.compile(r"(?i)(replaced by|following|as follows|suivant|suivante|ainsi rédigé|siguiente|siguientes|seguinte|folgende|wie folgt|ersetzt|eingefügt|insert|brzmienie|dodaje się|nueva redacción|redação|vervangen door|komt te luiden|toegevoegd|изложить|дополнить|sau đây|như sau|التالي|aşağıdaki|следующ|гласи|гласит|glasi|următorul|următoarele|sostituit[oaie]|aggiunt[oaie]|така|както следва)[^\n]{0,80}[:：]\s*$")
# an amending instruction whose grammatical subject is the cited article (Член 31 се изменя така:;
# 제11조 중 "A"를 "B"로 한다.): the marker is the operand of an edit, not the start of a new provision.
# Not for pt/es/it/fr: there "Art. 16 Ficam revogadas ..." is the article's own text.
_OPERAND = re.compile(r"(?i)^[\s.,:]*(?:(?:,|и|și|i|und|and|et|y|e)?\s*(?:ал|алинея|alin|ust|Abs|par|para|paragraph|al|lit|т|точка|odst|pkt|§)\.?\s*\(?\d+\)?\w{0,3}\s*)*"
    r"(?:се\s+(?:изменя|изменят|отменя|отменят|създава|допълва|заличава|променя|менува|брише|додава)|"
    r"(?:mijenja|briše|dodaje|menja)\s+se|se\s+(?:modifică|modifica|abrogă|abroga|completează|înlocuiește|mijenja|briše)|"
    r"otrzymuje\s+brzmienie|skreśla\s+się|uchyla\s+się|zní|znie|se\s+zrušuje|sa\s+zrušuje|sa\s+vypúšťa|"
    r"wird\s+(?:wie\s+folgt|aufgehoben|gestrichen|ersetzt)|erhält\s+folgende|"
    r"(?:is|are|shall\s+be)\s+(?:hereby\s+)?(?:amended|repealed|replaced|substituted|deleted|omitted)|shall\s+read|"
    r"изложить|признать\s+утратившей|дополнить|исключить)")
_OPERAND_KO = re.compile(r"^(?!\s*\()[^\n]{0,120}?(?:중\s*[“\"「‘']|(?:를|을)\s*다음과\s*같이|(?:를|을)\s*(?:삭제|신설)한다|(?:로|으로)\s*한다\.?\s*$)")
_END_PUNCT = ".:;!?)]。：；！？"
LOW_HOSTS = {"annex", "note", "editorial", "carried", "furniture", "quote", "table", "cell", "row", "formula", "image"}
GAP_HOSTS = {"instrument", "decision"}
COURT_KINDS = {"decision", "operative_part", "reasoning", "facts", "header"}
# page furniture carried inside a node's own text: a form feed with a lone folio number,
# or a printed gazette masthead (Thai native digits; Greek gazette running head)
_FOLIO_NUM = re.compile(r"^\s*[\[(]?\s*(?:[0-9]{1,4}|[\u0e50-\u0e59]{1,4})\s*[\])]?\s*$")
# Greek capitals as printed text layers give them: Latin look-alikes (T for Τ, E for Ε, ...), U+2206 for Δ and
# U+2126 for Ω (FLAG-20329: "ΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ"), either spelling of the running head
_GR_LOOK = {"Α": "A", "Β": "B", "Δ": "\u2206", "Ε": "E", "Η": "H", "Ι": "I", "Κ": "K", "Μ": "M", "Ν": "N", "Ρ": "P",
            "Τ": "T", "Υ": "Y", "Ω": "\u2126"}


def _gr(word):
    return "".join("[%s%s]" % (c, _GR_LOOK[c]) if c in _GR_LOOK else c for c in word)


_MASTHEAD = [("th", re.compile(r"^\s*(?:หน้า\s*[0-9\u0e50-\u0e59]{1,4}\s*$|เล่ม\s*[0-9\u0e50-\u0e59]{1,4}.{0,60}ราชกิจจานุเบกษา)")),
             ("el", re.compile(r"^\s*" + _gr("ΕΦΗΜΕΡΙ") + "(?:" + _gr("Σ") + "|" + _gr("ΔΑ") + r")\s+" + _gr("ΤΗΣ") + r"\s+"
                               + _gr("ΚΥΒΕΡΝΗΣ") + "(?:" + _gr("ΕΩΣ") + "|" + _gr("ΗΣ") + ")"))]


def folio_line(t: str, nxt: str = ""):
    """Return (lang, marker) when line t is printed page furniture, else None.
    A lone number counts only next to a form feed; a masthead counts on its own."""
    for lang, rx in _MASTHEAD:
        if rx.match(t.replace("\f", "")):
            return lang, "masthead"
    if "\f" in t:
        rest = t.replace("\f", "")
        if _FOLIO_NUM.match(rest):
            return "any", "FF " + rest.strip()
        if not rest.strip() and _FOLIO_NUM.match(nxt):
            return "any", "FF " + nxt.strip()
        if not rest.strip():
            for lang, rx in _MASTHEAD:
                if rx.match(nxt):
                    return lang, "FF masthead"
    return None


_NUMTOK = re.compile(r"[0-9]+|[〇一二三四五六七八九十百千]+|[IVXLC]+")
_KANJI = {c: i for i, c in enumerate("〇一二三四五六七八九")}


def _num(tok: str) -> Optional[int]:
    m = _NUMTOK.search(tok.translate(str.maketrans("０１２３４５６７８９٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "0123456789" * 3)))
    if not m:
        return None
    t = m.group(0)
    if t.isdigit():
        return int(t)
    if t[0] in "IVXLC":
        v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
        s = 0
        for a, b in zip(t, t[1:] + " "):
            s += -v[a] if b in v and v[b] > v[a] else v[a]
        return s
    total, cur = 0, 0
    for ch in t:
        if ch in _KANJI:
            cur = _KANJI[ch]
        else:
            total += (cur or 1) * {"十": 10, "百": 100, "千": 1000}[ch]
            cur = 0
    return total + cur


def _coalesce(segs):
    """Join touching or overlapping ordered segments of one blob, so a line split across them is read whole."""
    out = []
    for sg in segs:
        if out and out[-1][0] == sg[0] and out[-1][1] <= sg[1] <= out[-1][2]:
            out[-1] = [out[-1][0], out[-1][1], max(out[-1][2], sg[2])] + list(out[-1][3:])
        else:
            out.append(list(sg))
    return out


_MATE = {"«": "»", "“": "”", "„": "“", '"': '"', "'": "'", "‘": "’", "‚": "‘", "「": "」", "『": "』"}


def _quote_close(b: bytes, first: int, lead: str) -> int:
    """Offset just past the mate of the node-initial quote; len(b) when no mate is found (stay uncertain)."""
    t = b[first:].decode("utf-8", "ignore")
    o, c, depth = lead, _MATE.get(lead, lead), 1
    for i in range(1, len(t)):
        ch = t[i]
        if ch == c:
            depth = 0 if o == c else depth - 1
            if depth == 0:
                return first + len(t[:i + 1].encode("utf-8"))
        elif ch == o:
            depth += 1
    return len(b)


def _subtract(spans, holes):
    out = []
    for s, e in spans:
        cur = s
        for hs, he in holes:
            if he <= cur or hs >= e:
                continue
            if hs > cur:
                out.append((cur, hs))
            cur = max(cur, he)
        if cur < e:
            out.append((cur, e))
    return out


# what follows a marker in running text rather than in a heading:
# "Section 2.5 of this bill", "Section 454.51.", "Chapter 3 of", "Part 2 and", "Annex I to"
_NOT_HEADING = re.compile(
    r"(?:[.,]\d|\.\d|[.]?\s*(?:of|to|and|or|in|under|as|is|shall|may|which|that|de la|de los|del|do|da|der|des|du|und|oder)\b"
    r"|\s+[a-zß-öø-ÿ]{2,}|\s*,)")
_NOT_DIV = re.compile(r"\s*\(\d")


def _heading_rest(rest: str) -> bool:
    """A division or annex marker must open a heading: nothing after it, or a separator
    and a capitalised (or uncased) title, or a space and a capitalised title."""
    r = rest.rstrip()
    if not r:
        return True
    if r[0] in "(),;/":
        return False
    if r[0] in ".:-–—":
        r2 = r.lstrip(".:-–— ")
        return not r2 or not r2[0].islower() and not r2[0].isdigit() and r2[0] not in "(,"
    if r[0].isspace():
        r2 = r.lstrip()
        return r2[0].isupper() or not r2[0].isalnum() and r2[0] not in "(,;" or (not r2[0].islower() and not r2[0].isupper() and not r2[0].isdigit())
    return False


_WRAP_END = re.compile(r"(?:[,\-‐]|\b(?:of|in|to|under|and|or|the|by|with|see|per|from|at|de|del|la|las|los|el|do|da|dos|das|des|du|le|les|au|aux|et|der|die|das|den|dem|von|vom|im|nach|gemäß|und|oder|i|w|z|ze|na|do|oraz|lub|по|в|на|и|со|ст\.|van|het|een|en|di|della|del|dell|e|o|ve|ile|dan|atau|của|và|theo|tại))\s*$", re.I)


_ABBR_END = re.compile(r"(?:^|\s)(?:[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,2}|tv|ust|pkt|lit|nr|abs|art|ст|ч|n|no|nº)\.\s*$", re.I)


def match_line(text: str):
    """Return (cls, lang, marker) for a line that starts with a node marker, else None."""
    body = _PREFIX.sub("", text, count=1)
    if not body:
        return None
    for cls, pats in _COMPILED.items():
        for lang, rx in pats:
            m = rx.match(body)
            if m:
                rest = body[m.end():]
                if cls in ("division", "annex", "provision") and (_NOT_HEADING.match(rest)
                                                                   or (cls != "provision" and not _heading_rest(rest))):
                    continue
                return cls, lang, m.group(0).strip()
    return None


def _label_num(row) -> Optional[int]:
    lab = row.get("label_raw") or ""
    return _num(lab) if lab else None


def _excerpt(b: bytes) -> str:
    s = b[:160].decode("utf-8", "replace").replace("\t", " ").replace("\r", "")
    return s.replace("\n", "⏎")[:100]


def _lines_in(blob: bytes, s: int, e: int):
    """Yield (offset, line_bytes) for every line START inside [s, e)."""
    p = s
    if p > 0 and blob[p - 1:p] != b"\n":
        nl = blob.find(b"\n", p, e)
        if nl < 0:
            return
        p = nl + 1
    while p < e:
        nl = blob.find(b"\n", p, e)
        end = e if nl < 0 else nl
        yield p, blob[p:end]
        if nl < 0:
            break
        p = nl + 1


def _prev_line(blob: bytes, off: int) -> bytes:
    if off <= 0:
        return b""
    q = blob.rfind(b"\n", 0, off - 1)
    return blob[q + 1:off - 1].rstrip(b"\r")


def _prev_nonblank(blob: bytes, off: int, floor: int) -> bytes:
    while off > floor:
        pl = _prev_line(blob, off)
        if pl.strip():
            return pl
        off = blob.rfind(b"\n", 0, off - 1) + 1
        if off <= 0:
            break
    return b""


def _next_nonblank(blob: bytes, off: int, ceil: int) -> bytes:
    # lazy line search: same result as the first non-blank line of blob[off:ceil], without copying the suffix
    while off < ceil:
        j = blob.find(b"\n", off, ceil)
        if j < 0:
            j = ceil
        ln = blob[off:j]
        if ln.strip():
            return ln
        off = j + 1
    return b""


_OPENING_PL = re.compile(r"podaje do (?:powszechnej )?wiadomości|^\s*(?:PROMULGA\b|EMANA\b|Sur (?:le|la|les) (?:rapport|proposition)\b|Vu (?:la|le|les|l')\s|Visas?\s*$|hanno approvato)")
_PREAMBLE_PREV = re.compile(r"(?:hanno approvato\s*;?|^[#*\s]*Visas?)\s*$")
_BARE_ART = re.compile(r"[#*\s]*(?:Art\.|Artículo|ARTÍCULO|Articulo|ARTICULO|Artigo|ARTIGO|Article|ARTICLE)\s*\d+\w{0,3}\s*[.:\-–—º°o]*\s*")


# Inline sibling starts (FLAG-20287). A flattened court paragraph can hold the next items of its own series run in
# after a sentence end, with or without a closing quotation mark ((三)“…。”(四)…), or a caption run into the first
# numbered paragraph (Procedural Background 3. The hearing began.). The series is corroborated by the node's own
# leading marker (or the caption's number) and each run-in marker must be the next number of the same style, outside
# quotation marks and not at a line start (line starts are screened line by line).
_CN_DIGIT = {c: i for i, c in enumerate("一二三四五六七八九", 1)}
_INLINE_ITEM = re.compile(r"[（(]([一二三四五六七八九十]{1,3}|\d{1,2})[）)]|(?<![\w.])(\d{1,3})\.(?=[ \t]*[^\d\s])")
_INLINE_CAPTION = re.compile(r"([A-Z][A-Za-z'’\-]*(?:[ \t]+(?:[A-Z][A-Za-z'’\-]*|of|and|the|on|for|to|in)){0,5})"
                             r"[ \t]+(\d{1,3})\.[ \t]+(?=[A-Z])")
_INLINE_REF = {"article", "art", "section", "sec", "paragraph", "para", "rule", "chapter", "part", "schedule", "clause",
               "no", "case", "order", "regulation", "annex", "appendix", "item", "point", "page", "p", "pp", "volume", "vol"}
_INLINE_END = ".!?。．！？；;"
_INLINE_CLOSE = "”」』»"
_INLINE_OPEN = "“「『«"


def _cn_int(s: str) -> Optional[int]:
    if s.isdigit():
        return int(s)
    tens, sep, ones = s.partition("十")
    if not sep:
        return _CN_DIGIT.get(s) if len(s) == 1 else None
    if (tens and tens not in _CN_DIGIT) or (ones and ones not in _CN_DIGIT):
        return None
    return (_CN_DIGIT[tens] if tens else 1) * 10 + (_CN_DIGIT[ones] if ones else 0)


def _inline_starts(t: str) -> list:
    """(character index, marker) of the run-in sibling starts in a court node's own text t."""
    out = []
    lead = len(t) - len(t.lstrip())
    m0 = _INLINE_ITEM.match(t, lead)
    if m0:
        style, n, pos = ("paren" if m0.group(1) else "dot"), _cn_int(m0.group(1) or m0.group(2)), m0.end()
    else:
        c = _INLINE_CAPTION.match(t, lead)
        if not c or c.group(1).split()[-1].lower().strip("'’-") in _INLINE_REF:
            return out
        out.append((c.start(2), c.group(2) + "."))
        style, n, pos = "dot", int(c.group(2)), c.end()
    if n is None:
        return out
    for m in _INLINE_ITEM.finditer(t, pos):
        if ("paren" if m.group(1) else "dot") != style or _cn_int(m.group(1) or m.group(2)) != n + 1:
            continue
        before = t[:m.start()]
        if not before[before.rfind("\n") + 1:].strip():
            continue  # at a line start
        if sum(before.count(q) for q in _INLINE_OPEN) > sum(before.count(q) for q in _INLINE_CLOSE):
            continue  # inside a quotation
        if before.rstrip().rstrip(_INLINE_CLOSE + "\"'").rstrip()[-1:] not in _INLINE_END:
            continue  # not after a sentence end
        out.append((m.start(), m.group(0)))
        n += 1
    return out


def scan_tree(rows: list, blob: Callable[[str], Optional[bytes]], family: str = "", shard: str = "",
              fmt_of: Optional[dict] = None) -> list:
    hits = []
    if not rows:
        return hits
    tree_id = rows[0].get("tree_id", "")
    root = rows[0]
    unit = ((root.get("ext") or {}).get("unit")) or ""
    court = any(r.get("kind") in COURT_KINDS for r in rows[:3])
    kids = defaultdict(list)
    for r in rows:
        if r.get("parent_key"):
            kids[r["parent_key"]].append(r)
    splits_paras = any(r.get("kind") in ("paragraph", "point") for r in rows) and not court
    cache = {}

    def getb(sha):
        if sha not in cache:
            cache[sha] = blob(sha)
        return cache[sha]

    def H(r, cls, lang, conf, marker, sha, off, b):
        fmt = (fmt_of or {}).get(sha, "")
        hits.append(Hit(family, shard, tree_id, unit, fmt, r.get("node_key", ""), r.get("kind", ""),
                        (r.get("label_raw") or "")[:40], cls, lang, conf, marker[:60], sha, off, _excerpt(b)))

    # marker repetition across the tree (running headers)
    for r in rows:
        segs = [s for s in (r.get("segments") or []) if s and s[0]]
        if not segs:
            continue
        kind = r.get("kind", "")
        holes = defaultdict(list)
        stack = list(kids.get(r.get("node_key"), ()))
        seen_d = set()
        while stack:  # every descendant, not only children: a grandchild in a child's hole is not ours
            c = stack.pop()
            if id(c) in seen_d:
                continue
            seen_d.add(id(c))
            for s in c.get("segments") or []:
                if s and s[0]:
                    holes[s[0]].append((s[1], s[2]))
            stack.extend(kids.get(c.get("node_key"), ()))
        segs = _coalesce(segs)
        first = min((s[1] for s in segs if s[0] == segs[0][0]), default=0)
        _b0 = getb(segs[0][0]) or b""
        _e0 = segs[0][2]
        _t0 = _b0[first:min(_e0, first + 400)].decode("utf-8", "ignore")
        _lead = _t0.lstrip()[:1]
        first += len(_t0[:len(_t0) - len(_t0.lstrip())].encode("utf-8"))
        quoted_node = bool(_lead) and _lead in _QUOTE_OPEN
        q_end = _quote_close(_b0, first, _lead) if quoted_node else 0
        _lab = (r.get("label_raw") or "").lower()
        preamble_like = any(x in _lab for x in ("präambel", "preamble", "préambule", "preambolo", "preámbulo", "preâmbulo", "ingress"))
        host_num = _label_num(r)
        first_match = None
        n0 = len(hits)
        fl = ""
        seen_folio = []
        for si, (sha, s, e, *_r) in enumerate(segs):
            b = getb(sha)
            if b is None or b[:5] == b"%PDF-":
                continue
            fl_end = b.find(b"\n", first)
            fl_end = len(b) if fl_end < 0 else fl_end
            if si == 0:
                fl = b[b.rfind(b"\n", 0, first) + 1:fl_end].decode("utf-8", "replace")
                first_match = match_line(fl)
                if host_num is None and first_match and first_match[0] == "provision":
                    host_num = _num(first_match[2])
            own = _subtract([(s, e)], sorted(holes.get(sha, [])))
            later_prov = False
            numbered = []
            for os_, oe in own:
                for off, lb in _lines_in(b, os_, oe):
                    if off <= first <= off + len(lb) and sha == segs[0][0]:
                        continue  # node's own first line
                    t = lb.decode("utf-8", "replace")
                    if splits_paras and kind in ("provision", "paragraph"):
                        pm = _PARA["paren"].match(t.lstrip()) or _PARA["dot"].match(t.lstrip())
                        if pm:
                            numbered.append((int(pm.group(1)), off, lb))
                    fo = folio_line(t, _next_nonblank(b, off + len(lb), e).decode("utf-8", "replace") if "\f" in t else "")
                    if fo and not seen_folio:
                        seen_folio.append(off)
                        H(r, "folio", fo[0], "low" if kind in LOW_HOSTS or court else "high", fo[1], sha, off, lb)
                    m = match_line(t)
                    if not m:
                        continue
                    cls, lang, mk = m
                    if cls == "enacting" and (preamble_like or not b[off + len(lb):e].strip()):
                        continue  # enacting words closing the node: the node is the preamble
                    if (cls == "judgment" and sha == segs[0][0] and off - first < 60
                            and not (first_match and first_match[0] == "provision")
                            and all(len(x.strip()) <= 25 for x in b[first:off].split(b"\n"))):
                        # the node's own heading (ISTO POSTO / ACORDAM); a node that opens with an
                        # article marker is an article, so a decision heading after it is not its own
                        continue
                    if cls == "enacting" and kind in ("preamble", "enacting_words", "heading", "title"):
                        continue  # enacting words belong in the preamble
                    if cls == "signature" and kind in ("signature", "furniture", "signatures"):
                        continue  # signer lines inside a signature node
                    if (cls == "signature" and kind == "provision" and sha == segs[0][0]
                            and not b[fl_end:off].strip() and fl_end - (b.rfind(b"\n", 0, first) + 1) < 40
                            and ((first_match and first_match[0] == "provision"
                                  and not re.sub(r"[\s#*.:\-–—ºo°]", "", fl.split(first_match[2], 1)[-1]))
                                 or _BARE_ART.fullmatch(fl))):
                        continue  # the closing formula IS the article text (Artículo 2.- Comuníquese ...)
                    if court and cls not in ("judgment",):
                        conf = "low"
                    elif court:
                        hostsec = {"operative_part": ("PAR CES", "SENTENCJA", "Tenor", "DÉCIDE", "D É C I D E", "BESLISSING", "FALLO", "P.Q.M", "ORDER", "DISPOSITIVO", "ORZEKA", "POSTANAWIA"),
                                   "reasoning": ("UZASADNIENIE", "Gründe", "Entscheidungsgründe", "Uzasadnienie", "Overwegingen", "FUNDAMENTOS", "Réponse de la Cour", "Sur le moyen", "Examen du"),
                                   "facts": ("Tatbestand", "Exposé du litige", "Faits et procédure", "ANTECEDENTES")}
                        conf = "low" if any(mk.startswith(x) for x in hostsec.get(kind, ())) else "high"
                    else:
                        conf = "low" if kind in LOW_HOSTS else "high"
                        if cls == "division" and kind in ("heading", "preamble", "title"):
                            conf = "low"  # heading stack or table of contents
                        if (cls == "provision" and mk.lstrip().startswith("§") and not court
                                and not (first_match and first_match[0] == "provision"
                                         and first_match[2].lstrip().startswith("§"))
                                and kind in ("provision", "paragraph")):
                            conf = "low"  # § inside an article is a paragraph (es/pt/fr/be/br usage)
                    if kind in GAP_HOSTS and conf == "high":
                        conf = "root"
                    pl = _prev_line(b, off)
                    pls = pl.decode("utf-8", "replace").rstrip()
                    if cls in ("provision", "division", "annex") and len(pls.strip()) > 30 and pls[-1:] not in _END_PUNCT:
                        conf = "low"  # wrapped citation / running text
                    pnb = _prev_nonblank(b, off, s).decode("utf-8", "replace")
                    if cls in ("provision", "division", "annex") and _WRAP_END.search(pnb):
                        conf = "low"  # previous line breaks inside a sentence: a cross-reference
                    if _INSERT.search(pnb) or t.lstrip()[:1] in _QUOTE_OPEN:
                        conf = "low"  # inserted or quoted text
                    if cls == "provision" and host_num is not None and not court:
                        n = _num(mk)
                        if n is not None and n <= host_num and kind == "provision":
                            conf = "low"  # not ascending: citation or repeat
                    if quoted_node and (sha != segs[0][0] or off < q_end):
                        conf = "low"  # inside the node-initial quotation (inserted text)
                    if cls == "annex" and sha == segs[0][0] and first_match and first_match[0] == "provision" \
                            and not b[fl_end:off].strip() and not re.sub(r"[\s#*.:\-–—ºo°]", "", fl.split(first_match[2], 1)[-1]):
                        conf = "low"  # the article's own heading line (Article 38 / Appendix)
                    if cls == "provision" and len(pls.strip()) > 15 and _ABBR_END.search(pls):
                        conf = "low"  # previous line ends with an abbreviation: a wrapped citation (a Ve. / 78. §)
                    nnb = _next_nonblank(b, off + len(lb), e).decode("utf-8", "replace").lstrip()
                    if (cls in ("provision", "division", "annex") and nnb[:1].islower()
                            and t.rstrip()[-1:] not in _END_PUNCT):
                        conf = "low"  # the line continues into the next (Part I / of the ... Act, shall extend)
                    if cls == "signature" and (_OPENING_PL.search(t) or _OPENING_PL.search(nnb)
                                               or _PREAMBLE_PREV.search(pnb.rstrip())):
                        conf = "low"  # opening formula of an announcement, not a signer
                    if cls == "provision" and not court:
                        tl = t.lstrip(" \t#*>")
                        rest = tl[len(mk):] if tl.startswith(mk) else t.split(mk, 1)[-1]
                        if _OPERAND.match(rest) or (lang == "ko" and _OPERAND_KO.match(rest)):
                            conf = "low"  # operand of an amending instruction (Член 31 се изменя; 제11조 중 ...)
                    if cls == "provision":
                        later_prov = True
                    H(r, cls, lang, conf, mk, sha, off, lb)
            if court and si == 0 and own and kind not in LOW_HOSTS:
                os_, oe = own[0]
                t0 = b[os_:oe].decode("utf-8", "replace")
                for ci, mk in _inline_starts(t0):
                    off = os_ + len(t0[:ci].encode("utf-8"))
                    H(r, "paragraph", "any", "low", mk + " (inline)", sha, off, b[off:b.find(b"\n", off) if b.find(b"\n", off) >= 0 else oe])
            if (si == 0 and first_match and first_match[0] in ("division", "annex", "signature")
                    and kind in ("provision", "paragraph") and later_prov):
                fls = b.rfind(b"\n", 0, first) + 1
                H(r, first_match[0], first_match[1], "high", first_match[2] + " (leading)", sha, fls, b[fls:fl_end])
            if len(numbered) >= 2:
                ns = [n for n, _, _ in numbered]
                if ns[0] <= 2 and ns == sorted(ns) and len(set(ns)) >= 2 and not kids.get(r.get("node_key")):
                    n, off, lb = numbered[1]
                    H(r, "paragraph", "any", "high" if kind == "provision" else "low", "(%d)" % n, sha, off, lb)
        # a preamble holding body text: provision markers count only when >= 2 ascend
        if kind == "preamble":
            idx = [i for i in range(n0, len(hits)) if hits[i].cls == "provision" and hits[i].conf == "high"]
            nums = [_num(hits[i].marker) for i in idx]
            nums = [x for x in nums if x is not None]
            if not (len(nums) >= 2 and nums == sorted(nums) and len(set(nums)) >= 2):
                for i in idx:
                    hits[i] = hits[i]._replace(conf="low")
    # duplicate labels: only ADJACENT siblings of the same kind (a later repeat is a new act's numbering)
    for pk, cs in kids.items():
        prev = None
        for c in cs:
            lab = re.sub(r"\s+", " ", (c.get("label_raw") or "")).strip().rstrip(".").lower()
            if c.get("kind") in ("note", "editorial", "furniture", "carried", "heading"):
                continue
            k = (c.get("kind"), lab)
            if lab and k == prev:
                seg = (c.get("segments") or [[None, 0, 0]])[0]
                b = getb(seg[0]) if seg[0] else None
                H(c, "dup_label", "any", "high", lab, seg[0] or "", seg[1], (b or b"")[seg[1]:seg[1] + 100])
            prev = k
    return hits


def _open(path):
    if os.path.exists(path):
        return open(path, "rb")
    if os.path.exists(path + ".gz"):
        return gzip.open(path + ".gz", "rb")
    return None


class Blobs:
    """blobs/<sha256> files, or blobs/blobs.tar.gz (packed shards)."""

    def __init__(self, shard_dir: str):
        self.dir = os.path.join(shard_dir, "blobs")
        self.tar = None
        tp = os.path.join(self.dir, "blobs.tar.gz")
        if os.path.exists(tp):
            self.tar = {}
            with tarfile.open(tp, "r:gz") as tf:
                for m in tf:
                    if m.isfile():
                        self.tar[os.path.basename(m.name)] = tf.extractfile(m).read()

    def __call__(self, sha: str) -> Optional[bytes]:
        if self.tar is not None:
            return self.tar.get(sha)
        p = os.path.join(self.dir, sha)
        try:
            with open(p, "rb") as f:
                return f.read()
        except OSError:
            return None


def iter_trees(shard_dir: str) -> Iterable[list]:
    f = _open(os.path.join(shard_dir, "tables", "node.jsonl"))
    if f is None:
        return
    cur, tid, done = [], None, set()
    with f:
        for line in f:
            r = json.loads(line)
            if r.get("tree_id") != tid:
                if cur:
                    yield cur
                    cur = []
                if r.get("tree_id") in done:
                    raise ValueError("tree_id reopened in shard: %s" % r.get("tree_id"))
                if tid is not None:
                    done.add(tid)
            tid = r.get("tree_id")
            cur.append(r)
    if cur:
        yield cur


def _formats(shard_dir: str) -> dict:
    out = {}
    f = _open(os.path.join(shard_dir, "tables", "text.jsonl"))
    if f is None:
        return out
    with f:
        for line in f:
            r = json.loads(line)
            out[r.get("text_sha256", "")] = r.get("method") or r.get("extractor") or ""
    return out


def scan_shard(shard_dir: str, family: str = "", shard: str = "") -> tuple:
    blobs = Blobs(shard_dir)
    fmt = _formats(shard_dir)
    hits, trees, nodes = [], 0, 0
    affected = defaultdict(set)
    for rows in iter_trees(shard_dir):
        trees += 1
        nodes += len(rows)
        th = scan_tree(rows, blobs, family, shard or os.path.basename(shard_dir.rstrip("/")), fmt)
        hits.extend(th)
        for h in th:
            affected[(h.cls, h.conf)].add(h.tree_id)
    any_high = set().union(*[v for (c, k), v in affected.items() if k == "high"] or [set()])
    stats = {"detector": DETECTOR, "family": family, "shard": shard, "trees": trees, "nodes": nodes, "hits": len(hits),
             "trees_affected_high": len(any_high),
             "by_class": {f"{c}|{k}": len(v) for (c, k), v in sorted(affected.items())}}
    return hits, stats


def write_tsv(hits, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(HIT_COLUMNS) + "\n")
        for h in hits:
            f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in h) + "\n")


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("shard_dir")
    ap.add_argument("--family", default="")
    ap.add_argument("--shard", default="")
    ap.add_argument("--out", default="-")
    ap.add_argument("--stats", default="")
    a = ap.parse_args(argv)
    hits, stats = scan_shard(a.shard_dir, a.family, a.shard)
    if a.out == "-":
        w = sys.stdout
        w.write("\t".join(HIT_COLUMNS) + "\n")
        for h in hits:
            w.write("\t".join(str(x) for x in h) + "\n")
    else:
        write_tsv(hits, a.out)
    if a.stats:
        with open(a.stats, "w") as f:
            json.dump(stats, f)
    else:
        print(json.dumps(stats), file=sys.stderr)


if __name__ == "__main__":
    main()
