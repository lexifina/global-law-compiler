"""census_v3: acceptance version 3 census over EVERY document of a candidate (B1 v3, ACC3, 18 Dec 2026).

Independent of the builders: it imports no front end. It reads a glcv store (tables/node.jsonl[.gz] + blobs/)
and the held source bytes, and writes one row per document with every structural lead it finds.
Every lead routes the document to a reader; a document with no lead goes to the residual sample frame.

    python -m compiler.tests.glcv.census_v3 scan STORE [STORE ...] --out OUT.jsonl [--rerun STORE ...]
           [--units UNITS.json --stage ROOT]   # differential against the lint index split
           [--procs N] [--family F] [--publisher-index GITDIR@COMMIT]
    python -m compiler.tests.glcv.census_v3 summary OUT.jsonl [--known KNOWN.jsonl] [--out S.json]

Lead classes (a lead is a reason to read, never a verdict):
  lost, dup                     non-whitespace source bytes owned by no node / owned by two nodes
  rerun                         the second build differs for this document (node rows)
  md_heading, designation       a markdown heading / a designation line inside a node's own text (not its first line)
  caps_heading                  an all-capitals or Roman-numbered caption line inside a provision
  whole_act                     >= 2 designation lines in the source, <= 1 provision in the tree
  seq_repeat, seq_back, seq_gap numbering of sibling provisions (gap only when a missing number is printed
                                as a designation line somewhere in the source)
  label                         a node's printed label is not on its first line
  empty_body                    a labelled provision with no text of its own beyond its label line
  furniture                     page number, page-of, URL, gazette masthead, or a line repeated on >= 3 pages
                                inside a provision
  carry                         a provision ends with a short detached caption line and the next node is a provision
  false_caption                 a caption node continued by a lower-case line (a wrapped sentence start)
  closing                       a date/place/signer/execution/publication line inside the last provision
  closing_mid                   the same inside an earlier provision
  merged                        an enacting/operative formula line inside a provision or preamble body
  annex_in_body                 an attachment/approval heading (PATVIRTINTA, Annex, Prilog...) inside a provision
  unparsed_structure            an unparsed region holding designation lines or headings
  absorb_high, absorb_low       compiler/tests/shared/absorb.py hits (v2 Rule 6 detector), both confidences
  diff_index                    the lint index (separate implementation) starts a provision on a line that is
                                inside one tree node's own text
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor

_HERE = os.path.dirname(os.path.abspath(__file__))
_REPO = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)

from compiler.tests.shared import absorb  # noqa: E402  (detector, not a builder)

VERSION = "census-v3.13"
# v3.13 (ACC5, 18 Dec 2026): calibration of the court families (courts, courts2, p6courts, courts_repo) and scripts.
# Added, each from a reader-confirmed defect class (ast-wave2/classes/*.md, verdicts V4 V5 V12 V16 V17 V22 V30 V33 V34):
# court_* leads (see _court_leads), front_matter_in_body (courts, scripts), attachment_in_body (scripts); gazette:
# whole_act reads bare numbered points, whole_body_one_provision (V26). Purely additive: every v3.12 lead routes as
# before in every family (listing whole_act in the court families was tried and dropped: the pre-registered residual
# reading of 18 Dec failed, ast-wave2/acc5/read). Court families and scripts stay on v2 draws until a reading passes.
# v3.12 (H1, 18 Dec 2026; review ruling on F11's repeated member files): lost and dup are counted per member
# occurrence when a root reads member files (ext.members) and two of its positions hold the same text. Each copy must
# be owned exactly once by its own nodes (ext.member = its position); equal bytes in two files are not double
# ownership. Any node that cannot be bound to one copy keeps the whole tree one space, as in v3.11. Nothing else changes.
# Listed but not routed (each was measured in calibration; the residual sample bounds what they could hide):
# absorb low hits (v2 Rule 6 does not count them either), designations/headings inside annex, division or note
# bodies, quoted text, the operand of an amending instruction, a subordinate paragraph mark inside an article,
# and one short caption-like last sentence that is not part of a series.
# v3.11 (ACC4, review rulings a-d, 18 Dec 2026; false alarms on correct trees, each narrowed to a proof):
#   label_publisher_index  a label read from the publisher's index: label_source publisher_markup from the act
#                          README, the README at the corpus pin lists this very file (git blob = the held source)
#                          and its row prints exactly this label
#   quote_unclosed_held    the quotation opened in an amending provision closes inside its children that carry the
#                          quoted role (scope quote:...): guillemets balance over the host and those children, the
#                          host's own text ends with the opening guillemet, and the closing guillemet ends the last
#                          quoted child (no quoted text in the host, nothing unquoted after the close)
#   furniture_in_table     publisher text (family multilang) only, in a provision-like node: a furniture line inside a
#                          table block (pipe table rows and the cells between them, or a flattened table: >= 6
#                          consecutive short one-paragraph cells holding >= 2 numbers or pipe rows, not word fragments)
#   caps_heading_signer    in a signature node, "C. DUPONT" / "L. VAN DEN BOSSCHE": a one-letter initial that looks
#                          like a Roman numeral, the whole line signer names, followed by a title line, a signer
#                          line or the end of the node
# Enabled rulings. Reading (ACC4 PREREG rounds 1-2): b, c and d leads were false alarms, but the BE documents they
# alone routed hold other serious defects no census check finds yet (chapter headings and articles run into one-line
# provisions, annex bodies in headings, an annex in a provision); so b, c, d stay off (their v3.10 leads route) until
# detectors for those classes exist. Experiments: --rulings abcd.
RULINGS = {"a"}
NONGATING_PREFIX = ("quoted_",)
NONGATING_SUFFIX = ("_operand", "_sub", "_echo", "_in_annex", "_in_division", "_in_note", "_in_heading", "_in_table",
                    "_in_furniture", "_in_instrument", "_in_unparsed")
NONGATING = {"absorb_low", "carry_single", "furniture_year", "md_heading_bare",
             "label_publisher_index", "quote_unclosed_held", "furniture_in_table", "caps_heading_signer"}


def gating(cls: str) -> bool:
    return not (cls in NONGATING or cls.startswith(NONGATING_PREFIX) or cls.endswith(NONGATING_SUFFIX))

BODY = {"provision", "paragraph", "point", "article", "section", "rule", "clause", "regulation", "item",
        "preamble", "enacting_words", "annex", "division", "schedule", "decision", "reasoning", "operative_part",
        "facts", "header", "chapter", "part"}
PROV = {"provision", "article", "section", "rule", "clause", "regulation"}
NONTEXT = {"furniture", "note", "unparsed", "heading", "table"}
NOTBODY = {"instrument", "note", "furniture", "heading", "table", "image", "formula", "cell", "row", "caption"}
LOWBODY = {"annex", "division", "schedule", "quote", "carried", "editorial"}

# ---- independent designation grammar (line start, after markdown/quote/list prefix) ----------------------
_NUM = r"(?:\d{1,4}|[IVXLC]{1,7})"
_W = (r"(?:Art(?:\.|icle|icolo|ículo|iculo|igo|ikel|icolul|ykuł)?|ARTICLE|ARTÍCULO|ARTICULO|ARTIGO|ARTIKEL|ARTICOLO|ARTICOLUL|"
      r"Arto\.|Artº|Član(?:ak)?|Clan(?:ak)?|ČLAN(?:AK)?|Čl\.|čl\.|Člen|ČLEN|Článok|ČLÁNOK|Článek|ČLÁNEK|Neni|NENI|"
      r"Члан|Член|ЧЛАН|ЧЛЕН|Чл\.|Статья|Стаття|Статия|СТАТЬЯ|Section|SECTION|Sec\.|SEC\.|Sect\.|Regulation|REGULATION|"
      r"Reg\.|Rule|RULE|By-?law|BY-?LAW|Clause|CLAUSE|Paragraph|PARAGRAPH|Para\.|Pasal|PASAL|Madde|MADDE|Điều|ĐIỀU|"
      r"Άρθρο|ΑΡΘΡΟ|Artykuł|ARTYKUŁ|Cikk|Pykälä|Punkt|PUNKT|Tačka|Točka|Pont|Ponto|Inciso|Numeral|Ordinal|Mukhtasari|"
      r"Kifungu|Sehemu|Seksyen|Fasal|Bab|BAB|Kapitel|KAPITEL|Kreu|KREU|KAPITULLI|Kapitulli|Poglavlje|POGLAVLJE|Glava|"
      r"GLAVA|Глава|ГЛАВА|Раздел|РАЗДЕЛ|Hlava|HLAVA|Časť|ČASŤ|Část|ČÁST|Oddiel|ODDIEL|Oddíl|Chapter|CHAPTER|Part|PART|"
      r"Division|DIVISION|Schedule|SCHEDULE|Annex|ANNEX|Annexe|ANNEXE|Anexo|ANEXO|Prilog|PRILOG|Príloha|PRÍLOHA|"
      r"Příloha|PŘÍLOHA|Priedas|PRIEDAS|Pielikums|Anlage|ANLAGE|Appendix|APPENDIX|Título|TÍTULO|Titulo|TITULO|Titre|"
      r"TITRE|Chapitre|CHAPITRE|Capítulo|CAPÍTULO|Capitulo|CAPITULO|Capitolo|CAPO|Capo|Teil|TEIL|Abschnitt|ABSCHNITT|"
      r"Hoofdstuk|HOOFDSTUK|Rozdział|ROZDZIAŁ|Dział|DZIAŁ|Bölüm|BÖLÜM|Fejezet|FEJEZET|Peatükk|Nodaļa|NODAĻA|Skyrius|"
      r"SKYRIUS|Skirsnis|SKIRSNIS|Dalis|DALIS|Straipsnis|STRAIPSNIS|Punktas|Kafli|KAFLI|Luku|LUKU|Kapittel|KAPITTEL|"
      r"Afsnit|AFSNIT|Avsnitt|AVSNITT|Hluti|Odjeljak|ODJELJAK|Dio|DIO|Deo|DEO|Pjesa|PJESA|Seksioni|SEKSIONI|"
      r"Nenkreu|Odsek|ODSEK|Pododdiel|Oddelek|ODDELEK|Poglavje|POGLAVJE|Razdel|RAZDEL)")
_PREF = re.compile(r"^[\s#*>\- 　|_]*")
_DESIG = [
    re.compile(r"^" + _W + r"\s*(?:\d{1,4}(?:ère|ème|er|re|e|º|°|ª|o|a)?(?![0-9A-Za-zÀ-ÿ])|[IVXLC]{1,7}(?:er|ère|re)?(?![A-Za-z0-9])|"
               r"premier|PREMIER|primero|PRIMERO|[ÚU]nic[oa]|[ÚU]NIC[OA]|unique|UNIQUE|único|uno)"),
    re.compile(r"^§\s*\d{1,4}"),
    re.compile(r"^\d{1,4}\s*(?:\.|-)?\s*(?:§|gr\.|straipsnis|STRAIPSNIS|pants|PANTS|modda|cikk|punktas|skyrius|"
               r"SKYRIUS|skirsnis|SKIRSNIS|dalis|DALIS|kafli|luku|kapitel|nodaļa|NODAĻA)(?=\s|$|\.)"),
    re.compile(r"^(?:[IVXLC]{1,7})\s*\.?\s*(?:SKYRIUS|SKIRSNIS|DALIS|SKYRIAUS|NODAĻA|kafli|KAFLI|luku|LUKU)\b"),
    re.compile(r"^第\s*[0-9０-９一二三四五六七八九十百千〇]+\s*[条條章節节編编款]"),
    re.compile(r"^제\s*\d+\s*[조장절관편]"),
    re.compile(r"^(?:ماده|مادة|المادة|الفصل|الماده|الباب)\s*[0-9٠-٩۰-۹]+"),
    re.compile(r"^มาตรา\s*[0-9๐-๙]+|^ข้อ\s*[0-9๐-๙]+"),
]
_ROMAN_HEAD = re.compile(r"^[IVXLC]{1,7}\s*[.)\-–]\s*\S")             # "II. ORGANIZIMI", "V. FORMAT"
_NUM_CAPTION = re.compile(r"^\d{1,3}\s*\.\s+[A-ZÀ-ÞĀ-Ž][^\n]{0,80}$")  # "2. IMPOSITION OF LAND TAX"
_MD = re.compile(r"^\s{0,3}#{1,6}\s+\S")
_QUOTED = re.compile(r"^[\s>]*[«“„\"'‘‚「『>]")


_NUMBERED = re.compile(r"(?i)\d|[IVXLC]{1,7}(?:er|ère|re)?\s*$|\b[IVXLC]{1,7}\b|1er|premier|unique|[úu]nic[oa]|primer")
_BARE_MD = re.compile(r"^\s{0,3}#{1,6}\s+[^\W\d_]+\.?\s*$")
_SPACED = re.compile(r"^((?:[A-ZÀ-ÝČŠŽ] ){3,}[A-ZÀ-ÝČŠŽ])\b")


def designation(line: str):
    """(kind, marker) when the line opens with a designation, else None. Independent of the builders."""
    body = _PREF.sub("", line, count=1).lstrip("*_ ")
    if not body:
        return None
    m = _SPACED.match(body)
    if m:  # letter-spaced caption: "A N N E X E I I" -> "ANNEXE II"
        rest = body[m.end():]
        sp = re.match(r"^((?: [IVXLC0-9])+)\b", rest)
        body = m.group(1).replace(" ", "") + (" " + sp.group(1).replace(" ", "") if sp else "") + rest[sp.end() if sp else 0:]
    for rx in _DESIG:
        m = rx.match(body)
        if m:
            return "desig", m.group(0)[:40]
    m = absorb.match_line(line)
    if m and m[0] in ("provision", "division", "annex"):
        return m[0], m[2][:40]
    return None


_CAPS_OK = re.compile(r"[A-Za-zÀ-ɏͰ-ϿЀ-ӿ]")


def caps_line(t: str) -> bool:
    s = _PREF.sub("", t).strip().strip("*_")
    if len(s) < 6 or len(s) > 120:
        return False
    letters = [c for c in s if _CAPS_OK.match(c)]
    if len(letters) < 5:
        return False
    up = sum(1 for c in letters if c.isupper())
    return up / len(letters) >= 0.85 and len(s.split()) >= 2 and not s.endswith((",", ";"))


# ---- furniture ------------------------------------------------------------------------------------------
_PAGE = [re.compile(r"^\s*[-–—(\[]?\s*\d{1,4}\s*[-–—)\]]?\s*$"),
         re.compile(r"(?i)^\s*(?:page|pag\.|página|pagina|strana|stranica|str\.|seite|psl\.|faqe|lpp\.|sivu|side|sida)"
                    r"\s*\d{1,4}(?:\s*(?:of|od|z|de|von|/|iš|nga)\s*\d{1,4})?\s*$"),
         re.compile(r"^\s*\d{1,4}\s*/\s*\d{1,4}\s*$"),
         re.compile(r"^\s*[-–—]\s*\d{1,4}\s*[-–—]\s*$")]
_URL = re.compile(r"(?i)^\s*(?:site\s*:|web\s*:|e-?mail\s*:)?\s*(?:https?://|www\.)\S+\s*$")
_GAZ = re.compile(r"(?i)^\s*(?:bulletin officiel|journal officiel|official gazette|gazette|government gazette|"
                  r"diário oficial|diario oficial|boletín oficial|boletin oficial|registro oficial|službeni (?:list|glasnik)|"
                  r"службени (?:лист|гласник)|úradný vestník|narodne novine|zbierka zákonov|sbírka zákonů|"
                  r"teisės aktų registras|official journal)\b[^\n]{0,80}$")


def page_line(t: str) -> bool:
    return any(rx.match(t) for rx in _PAGE) or bool(_URL.match(t)) or bool(_GAZ.match(t))


# ---- table blocks (v3.11 ruling c: furniture is never read inside a table; page_furniture never reads table rows) --
_CELL_END = re.compile(r"[.;:]\s*$")
_NUMCELL = re.compile(r"^[\s+\-–—()]*\d[\d.,%'  ]*[\s)]*$")


def _cell(t: str) -> bool:
    s = t.strip()
    return 0 < len(s) <= 40 and not s.startswith("#") and (not _CELL_END.search(s) or bool(_NUMCELL.match(s)))


def table_lines(bb: bytes) -> set:
    """Start offsets of the lines inside table blocks: (1) a pipe table row ("|" first) and a cell printed between
    pipe rows (a pipe row among the two non-blank lines before it and among the two after it); (2) a flattened
    table: a run of >= 6 consecutive non-blank short cells (<= 40 characters, no sentence end unless a number)
    holding >= 2 numbers or pipe rows, each cell its own paragraph (a blank line between cells, as publisher text
    prints a table), and not a run of broken word fragments (a vertical watermark: "D / oc / um / en / to")."""
    nb = [(off, lb.decode("utf-8", "replace"), off + len(lb)) for off, lb in _lines(bb, 0, len(bb)) if lb.strip()]
    pipe = [t.strip().startswith("|") for _o, t, _e in nb]
    cell = [p or _cell(t) for p, (_o, t, _e) in zip(pipe, nb)]
    # a blank line separates non-blank line k from k + 1
    para = [k + 1 < len(nb) and bb[nb[k][2]:nb[k + 1][0]].count(b"\n") >= 2 for k in range(len(nb))]
    out = set()
    for k, (off, _t, _e) in enumerate(nb):
        if pipe[k] or (any(pipe[max(0, k - 2):k]) and any(pipe[k + 1:k + 3])):
            out.add(off)
    k = 0
    while k < len(nb):
        if not cell[k]:
            k += 1
            continue
        j = k
        while j + 1 < len(nb) and cell[j + 1] and para[j]:
            j += 1
        run = range(k, j + 1)
        frag = sum(1 for i in run if _FRAG.match(nb[i][1].strip()))
        if (len(run) >= 6 and sum(1 for i in run if pipe[i] or _NUMCELL.match(nb[i][1].strip())) >= 2
                and frag * 4 <= len(run)):
            out.update(nb[i][0] for i in run)
        k = j + 1
    return out


_FRAG = re.compile(r"^[a-zà-ÿ]{1,3}[.,:;]?$")


# ---- signer names (v3.11 ruling d: an initial "C." / "L." in a signature block is not a Roman numeral) ---------
_INIT = r"(?:[A-ZÀ-Þ][a-z]?\.\s?-?\s?)+"
_SURN = r"(?:[dD]['’]\s?)?[A-ZÀ-ÞĀ-Ž][A-ZÀ-ÞĀ-Ž'’\-]+"
_PART = r"(?:van|de|der|den|di|du|le|la|von|ter|ten|vande|del|da|dos|t['’])"
_NAME = _INIT + _SURN + r"(?:\s+(?:" + _SURN + "|" + _PART + r"))*"
_SIGNERS = re.compile(r"^(?:%s)(?:\s*[;,]?\s+(?:%s)){0,5}\s*\.?$" % (_NAME, _NAME))
_ONE_INITIAL = re.compile(r"^[IVXLC]\.\s?[^.\s]")


def signer_initial_line(s: str, nxt) -> bool:
    """s (prefix stripped) is flagged only for a one-letter 'Roman numeral' that is a signer's initial: the whole line
    is signer names ("C. DUPONT", "L. MICHEL J. VANDE LANOTTE", "L. ONKELINX; M. LEBRUN"), and the next line of the
    signature is a title ("Le Ministre de la Justice,"), another signer line, or none (end of the node)."""
    if not _ONE_INITIAL.match(s) or len(s) > 120 or not _SIGNERS.match(s):
        return False
    if nxt is None:
        return True
    n = _PREF.sub("", nxt).strip().strip("*_")
    if not n or designation(nxt) or _MD.match(nxt):
        return False
    return (len(n) <= 200 and n.endswith((",", ":", ";"))) or bool(_SIGNERS.match(n))


# ---- closing lines ----------------------------------------------------------------------------------------
_CLOSE = re.compile(
    r"(?i)^[\s#*>\-]*(?:[^\n]{0,140}?,\s*(?:em\s+|en\s+)?\d{1,2}(?:\.?º)?\s+de\s+[^\W\d_]+\s+de\s+\d{4}|délibéré|délibérée|deliberated|ประกาศ\s*ณ\s*วันที่|ให้ไว้\s*ณ\s*วันที่|สั่ง\s*ณ\s*วันที่|fait [àa4]|done at|given (?:at|under)|dado en|dada en|dated (?:at|this)|made (?:at|this|by)|"
    r"passed (?:by|at|in|this)|adopted (?:by|at|on)|signed\b|sgd\b|\(sgd|\(signed|l\.\s?s\.|m\.\s?p\.|v\.\s?r\.|s\.\s?r\.|"
    r"publ[íi]quese|comun[íi]quese|c[úu]mplase|reg[íi]strese|notif[íi]quese|t[ée]ngase|archívese|dése|"
    r"publique-se|registe-se|cumpra-se|broj\s*:|br\.\s*:|број\s*:|klasa\s*:|urbroj\s*:|číslo\s*:|č\.\s*j\.|"
    r"predsjedni(?:k|ca)|председни(?:к|ца)|kryetar|primátor|primator|starost(?:a|ka)|mayor\b|lord mayor|chairman|"
    r"chairperson|presidente\b|president\b|alcalde|intendente|secretar|clerk\b|town clerk|meras|merė|"
    r"bürgermeister|burgemeester|maire\b|le maire|ministr|minister\b|patvirtinta|tvirtinu|"
    r"published (?:in|on)|objavljen|zverejnen|vyvesen|paskelbta|nadobúda účinnosť|stupa na snagu|stupa na snazi|"
    r"entra en vigor|entrará en vigor|hyn në fuqi|v\s+\S+\s+(?:dňa|dne)\s|u\s+\S+,\s*\d|(?:\S+,\s*)?\d{1,2}\.\s?\d{1,2}\.\s?\d{4}\.?\s*$|"
    r"(?:\S+,\s*)?(?:dňa|dne|den|le|el|on|the)?\s*\d{1,2}\.?\s+(?:januar|februar|march|mars|april|may|mai|june|juin|july|"
    r"juillet|august|août|september|octob|novemb|decemb|enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|"
    r"octubre|noviembre|diciembre|janu|febr|marc|apríl|máj|jún|júl|augus|septemb|októb|novemb|decemb|siječ|velj|ožuj|"
    r"trav|svib|lip|srp|kolov|ruj|listop|stud|prosin)\w*\.?\s+\d{4})")


_SIGNER = re.compile(
    r"(?i)^[\s#*>\-]*(?:(?:le|la|el|the|der|die|il|lo|o|a)\s+)?(?:predsjedni(?:k|ca)|председни(?:к|ца)|kryetar|primátor|primator|starost(?:a|ka)|mayor\b|lord mayor|"
    r"chairman|chairperson|presidente\b|president\b|alcalde|intendente|secretar|clerk\b|town clerk|meras|merė|"
    r"bürgermeister|burgemeester|maire\b|le maire|ministr|minister\b|prefeit[oa]|vereador|skarbnik|wójt|burmistrz|"
    r"przewodnicząc|prezydent|starosta|kmet|gradonačelnik|načelnik|župan|wethouder|secretary|mayor|"
    r"ministras|ministrė|pirmininkas|pirmininkė|seimo pirmininkas|respublikos prezident|direktorius|direktorė|"
    r"savivaldybės meras|administracijos direktor)")
_SIGN2 = re.compile(r"(?i)(?:documento assinado|assinado (?:eletronicamente|digitalmente)|assinatura eletr|"
                    r"gabinete d[oa] prefeit|signed electronically|digitally signed|elektronicky podpísan|"
                    r"\(signed\)|\(sgd\.?\)|sgd\.|m\.\s?p\.\s*$|v\.\s?r\.\s*$|s\.\s?r\.\s*$)")


_STRONG = re.compile(r"(?i)^[\s#*>\-]*(?:délibéré|délibérée|fait [àa] |done at |given under|dado en |dada en |"
                     r"ประกาศ\s*ณ\s*วันที่|ให้ไว้\s*ณ\s*วันที่)")
_TABSIGN = re.compile(r"^\S[^\n]{1,80}?[ \t\u00a0\u2007\u202f]{5,}(?:[A-ZÀ-ÞĀ-ŽА-ЯЁ][\w.'’-]+\s?){1,4}$")


def closing_line(t: str) -> bool:
    if _TABSIGN.match(t.strip()):
        return True                      # "Ministras Pirmininkas<gap>Name": a title, a printed gap, a signer
    s = re.sub(r"[ \t\u00a0\u2007\u202f]+", " ", t).strip()
    if _STRONG.match(s):
        return True                      # a deliberation/done-at formula, however long its list of members
    if not s or len(s) > 160:
        return False
    if _SIGN2.search(s) and len(s) <= 160:
        return True
    if _SIGNER.match(s) and len(s) <= 60 and len(s.split()) <= 7 and not s.rstrip().endswith((",", ";")):
        return True
    if _SIGNER.match(s) and not re.search(r"\d{4}", s):
        return False                     # a long line opening with an office word and no date is running text
    return bool(_CLOSE.match(s))


_OPERATIVE = re.compile(
    r"^[\s#*>\-]*(?:R\s*E\s*S\s*U\s*E\s*L\s*V\s*E|RESUELVO|D\s*E\s*C\s*R\s*E\s*T\s*A|ACUERDA|ORDENA|DISPONE|D\s*[ÉE]\s*C\s*I\s*D\s*E|"
    r"ARR[ÊE]TE|ODLUČUJE|N\s*A\s*R\s*I\s*A\s*Ď\s*U\s*J\s*E|N\s*U\s*S\s*P\s*R\s*E\s*N\s*D\s*Ž\s*I\s*A|NUTARIA|SPRENDŽIA|"
    r"ĮSAKAU|VENDOS|HAS ADOPTED|BE IT ENACTED|NOW,? THEREFORE|IT IS HEREBY|beschließt|verordnet|POR TANTO)\b")

_WORD = re.compile(r"^[\s#*>\-]*(§|[^\W\d_]{2,}\.?)", re.U)
_SUB_OF = {"art": {"§", "parágrafo", "parágrafo único", "párrafo", "paragraph", "para.", "inciso", "alínea", "ust.",
                   "odst.", "stav", "pkt"},
           "section": {"para.", "paragraph", "subsection"},
           "§": {"ust.", "odst.", "pkt", "abs."}}


def _word(t: str) -> str:
    m = _WORD.match(t or "")
    if not m:
        return ""
    w = m.group(1).lower().rstrip(".")
    if w.startswith(("art", "člán", "član", "clan", "neni", "čl", "член", "члан", "стат")):
        return "art"
    if w.startswith(("sec", "sect")):
        return "section"
    return w


def _subordinate(host_word: str, body: str) -> bool:
    if host_word != "art":
        return host_word == "§" and bool(re.match(r"(?i)^(?:ust\.|odst\.|abs\.)", body))
    return bool(re.match(r"(?i)^(?:§|par[áa]grafo|p[áa]rrafo|inciso|al[íi]nea)", body))


def _running(t: str, rep) -> bool:
    """A line printed >= 3 times in the source (digits aside), short, not a list item or a sentence end."""
    s = t.strip()
    n = _norm(s)
    if rep.get(n, 0) < 3 or len(n) < 6 or len(s) > 90:
        return False
    if re.match(r"^(?:#|[-•*]|\(?[a-z#]\))", n) or s.endswith((";", ":", ",", ".")):
        return False
    return len(s.split()) >= 2 or bool(re.search(r"\d", s))


_ENACT = re.compile(
    r"^[\s#*>\-]*(?:R\s*E\s*S\s*U\s*E\s*L\s*V\s*E|RESUELVO|D\s*E\s*C\s*R\s*E\s*T\s*A|ACUERDA|ORDENA|DISPONE|D\s*[ÉE]\s*C\s*I\s*D\s*E|"
    r"ARR[ÊE]TE|O\s*D\s*L\s*U\s*K\s*U|ODLUČUJE|R\s*J\s*E\s*Š\s*E\s*N\s*J\s*E|N\s*A\s*R\s*I\s*A\s*Ď\s*U\s*J\s*E|VYDÁVA|"
    r"U\s*Z\s*N\s*E\s*S\s*E\s*N\s*I\s*E|USNESENÍ|N\s*U\s*S\s*P\s*R\s*E\s*N\s*D\s*Ž\s*I\s*A|NUTARIA|SPRENDŽIA|ĮSAKAU|"
    r"V\s*E\s*N\s*D\s*I\s*M|VENDOS|HAS ADOPTED|BE IT ENACTED|NOW,? THEREFORE|IT IS HEREBY|beschließt|verordnet|"
    r"POR TANTO|CONSIDERANDO|Considerando|CONSIDÉRANT|Considérant|WHEREAS|Whereas|VISTOS?|Visto|"
    r"S\s*T\s*A\s*T\s*U\s*T|O\s*D\s*L\s*U\s*K\s*A|P\s*R\s*A\s*V\s*I\s*L\s*N\s*I\s*K|NAREDB[AU]|NAREDBU|"
    r"VŠEOBECNE ZÁVÄZNÉ NARIADENIE|Všeobecne záväzné nariadenie|IN EXERCISE OF|In exercise of)\b")
_ANNEXH = re.compile(r"(?i)^[\s#*>\-]*(?:\d{1,3}\s*)?(?:patvirtinta|priedas|prilog|príloha|příloha|annex|annexe|anexo|schedule|appendix|"
                     r"attachment|anlage|pielikums|aneks|shtojc)\b")


# ---- store reading ----------------------------------------------------------------------------------------
def _open(p):
    if os.path.exists(p):
        return open(p, "rb")
    if os.path.exists(p + ".gz"):
        return gzip.open(p + ".gz", "rb")
    return None


def trees(store):
    f = _open(os.path.join(store, "tables", "node.jsonl"))
    if f is None:
        return
    cur, tid = [], None
    with f:
        for line in f:
            r = json.loads(line)
            if r.get("tree_id") != tid and cur:
                yield cur
                cur = []
            tid = r.get("tree_id")
            cur.append(r)
    if cur:
        yield cur


def _rowsig(rows):
    h = hashlib.sha256()
    for r in sorted(rows, key=lambda r: r.get("node_key", "")):
        h.update(json.dumps([r.get("node_key"), r.get("parent_key"), r.get("kind"), r.get("label_raw"),
                             r.get("segments"), (r.get("ext") or {}).get("role")], sort_keys=True).encode())
    return h.hexdigest()


def _doc_id(rows):
    root = rows[0]
    ext = root.get("ext") or {}
    unit, f = ext.get("unit") or "", ext.get("act") or ext.get("file") or ""
    if unit and f:
        return unit + "/" + re.sub(r"\.md$", "", f)
    return root.get("tree_id", "")


def _lines(b: bytes, s: int, e: int):
    """(offset, bytes) of each line overlapping [s, e), clipped."""
    out = []
    i = s
    while i < e:
        j = b.find(b"\n", i, e)
        j = e if j < 0 else j
        out.append((i, b[i:j]))
        i = j + 1
    return out


def _subtract(span, holes):
    s, e = span
    out = []
    for hs, he in sorted(holes):
        if he <= s or hs >= e:
            continue
        if hs > s:
            out.append((s, hs))
        s = max(s, he)
        if s >= e:
            break
    if s < e:
        out.append((s, e))
    return out


def _member_space(root, rows, by_key):
    """v3.12: node_key -> member position when each copy of a repeated member file is its own coordinate space,
    else None (the whole tree is one space). Requires a root with no parent that lists distinct whole-number
    positions (ext.members), one plain segment per position (no role) and a text at two or more positions; and
    every other node names one of those positions (ext.member), cites only that position's text, and hangs from
    the root or from a node of the same position."""
    ext = root.get("ext") or {}
    members, sg = ext.get("members"), root.get("segments")
    if (root.get("parent_key") or not isinstance(members, list) or not members or not isinstance(sg, list)
            or any(type(m) is not int for m in members) or len(set(members)) != len(members) or len(sg) != len(members)
            or any(not isinstance(s, (list, tuple)) or len(s) < 3 or not isinstance(s[0], str) or any(s[3:])
                   or type(s[1]) is not int or type(s[2]) is not int for s in sg)):
        return None
    texts = [s[0] for s in sg]
    if len(set(texts)) == len(texts):
        return None
    text_of = dict(zip(members, texts))
    out = {}
    for r in rows:
        if r is root:
            continue
        m = (r.get("ext") or {}).get("member")
        if type(m) is not int or m not in text_of:
            return None
        if any(not isinstance(s, (list, tuple)) or len(s) < 3 or s[0] != text_of[m]
               or type(s[1]) is not int or type(s[2]) is not int for s in (r.get("segments") or [])):
            return None
        p = r.get("parent_key")
        if p != root.get("node_key") and ((by_key.get(p) or {}).get("ext") or {}).get("member") != m:
            return None
        out[r.get("node_key")] = m
    return out


_LABNUM = re.compile(r"(\d{1,4})\s*[-–]?\s*([a-z]{0,2})(?![a-z0-9])", re.I)


def _labnum(lab: str):
    if not lab:
        return None
    m = _LABNUM.search(lab)
    if not m:
        return None
    return int(m.group(1)), (m.group(2) or "").lower()


def _labtuple(lab: str):
    m = re.search(r"(\d{1,4}(?:\.\d{1,4})*)\s*[-–]?\s*([a-z]{0,2})(?![a-z0-9])", lab or "", re.I)
    if not m:
        return None
    return tuple(int(x) for x in m.group(1).split(".")), (m.group(2) or "").lower()


def _norm(t: str) -> str:
    return re.sub(r"\d+", "#", re.sub(r"\s+", " ", t.strip().lower()))


# ---- publisher's index (v3.11 ruling a) --------------------------------------------------------------------------
PUBINDEX = []      # [(git_dir, commit)] of the held corpus history at its pin (--publisher-index GITDIR@COMMIT)
_PI_CACHE = {}
_IDX_ROW = re.compile(r"^\|\s*([^|]*?)\s*\|\s*\[[^\]]*\]\(([^)\s]+\.md)\)")


def _git(gd, *args) -> bytes:
    import subprocess
    try:
        return subprocess.run(["git", "--git-dir", gd] + list(args), capture_output=True, timeout=120).stdout
    except Exception:
        return b""


def _index_rows(gd, commit, act):
    k = (gd, commit, act)
    if k not in _PI_CACHE:
        txt = _git(gd, "cat-file", "-p", "%s:%s/README.md" % (commit, act)).decode("utf-8", "replace")
        rows = {}
        for line in txt.splitlines():
            m = _IDX_ROW.match(line)
            if m and m.group(1) and m.group(1) != "Provision":
                rows.setdefault(m.group(2), m.group(1))
        _PI_CACHE[k] = rows
    return _PI_CACHE[k]


def publisher_index_label(root, r, src: bytes) -> bool:
    """r's label was read from the publisher's index and matches it: label_source publisher_markup with label_from
    readme; the document's file at the corpus pin is byte-identical to the held source (git blob id); the act
    folder's README table at the pin lists that file, and its row prints exactly r's label."""
    ext, rx = root.get("ext") or {}, r.get("ext") or {}
    if r.get("label_source") != "publisher_markup" or rx.get("label_from") != "readme" or not PUBINDEX or not src:
        return False
    act, f = (ext.get("act") or "").rstrip("/"), ext.get("file") or ""
    if not act or not f.startswith(act + "/"):
        return False
    gid = hashlib.sha1(b"blob %d\0" % len(src) + src).hexdigest()
    for gd, commit in PUBINDEX:
        if _git(gd, "rev-parse", "%s:%s" % (commit, f)).strip().decode("ascii", "replace") != gid:
            continue
        lab = _index_rows(gd, commit, act).get(f[len(act) + 1:])
        return lab is not None and lab == (r.get("label_raw") or "")
    return False


_QUOTE_END = re.compile(r"\u00bb[\s.;,:)\]]{0,4}$")   # the quotation closes the last quoted child


def _quoted_child(c) -> bool:
    x = c.get("ext") or {}
    return (c.get("kind") == "quote" or x.get("role") in ("quoted", "quote")
            or any(str(s).startswith("quote:") for s in (x.get("scope") or [])))


def check_tree(rows, blob, index_starts=None, family=""):
    """Return (doc_id, leads) for one tree. leads: list of [cls, node_key, offset, excerpt]."""
    leads = []
    if not rows:
        return "", leads
    root = rows[0]
    by_key = {r["node_key"]: r for r in rows}
    kids = defaultdict(list)
    for r in rows:
        if r.get("parent_key"):
            kids[r["parent_key"]].append(r)

    sub_segs = {}

    def subtree(k):  # every descendant's segments (a grandchild in a child's hole is not ours either)
        if k in sub_segs:
            return sub_segs[k]
        st, post = [k], []
        while st:
            x = st.pop()
            post.append(x)
            st.extend(c["node_key"] for c in kids.get(x, ()))
        for x in reversed(post):
            if x in sub_segs:
                continue
            acc = []
            for c in kids.get(x, ()):
                acc.extend((s[0], s[1], s[2]) for s in (c.get("segments") or []) if s and s[0])
                acc.extend(sub_segs[c["node_key"]])
            sub_segs[x] = acc
        return sub_segs[k]

    cache = {}

    def B(sha):
        if sha not in cache:
            cache[sha] = blob(sha)
        return cache[sha]

    def L(cls, r, off, txt=b""):
        if isinstance(txt, bytes):
            txt = txt.decode("utf-8", "replace")
        leads.append([cls, (r or {}).get("node_key", ""), off, txt.strip()[:100]])

    tcache = {}

    def in_table(sha, off, lb):
        bb = B(sha) or b""
        if bb[off:off + len(lb)] != lb:      # the line is read from another blob: never exempt
            return False
        if sha not in tcache:
            tcache[sha] = table_lines(bb)
        return (bb.rfind(b"\n", 0, off) + 1) in tcache[sha]

    def seg_text(c):
        return "".join((B(s[0]) or b"")[s[1]:s[2]].decode("utf-8", "replace") for s in (c.get("segments") or []) if s and s[0])

    # own spans per node
    own = {}
    for r in rows:
        holes = defaultdict(list)
        for sha, a, b in subtree(r["node_key"]):
            holes[sha].append((a, b))
        o = []
        for s in r.get("segments") or []:
            if s and s[0]:
                for a, b in _subtract((s[1], s[2]), holes.get(s[0], [])):
                    o.append((s[0], a, b))
        own[r["node_key"]] = o

    # ---- source present? (a missing source is a lead, never a silent pass) -------------------------------
    rs = [x for x in (root.get("segments") or []) if x and x[0]]
    if not rs or B(rs[0][0]) is None:
        L("no_source", root, 0, (rs[0][0] if rs else "no segments")[:16])
        return _doc_id(rows), leads
    # ---- lost / dup -------------------------------------------------------------------------------------
    pdf = False
    space = _member_space(root, rows, by_key)
    if space is None:
        root_own = own[root["node_key"]]
    else:   # each copy of a repeated member file against its own nodes only
        held = defaultdict(lambda: defaultdict(list))
        for r in rows[1:]:
            for s in r.get("segments") or []:
                held[space[r["node_key"]]][s[0]].append((s[1], s[2]))
        root_own = [(s[0], a, b) for m, s in zip(root["ext"]["members"], root["segments"])
                    for a, b in _subtract((s[1], s[2]), held[m][s[0]])]
    for sha, a, b in root_own:
        bb = B(sha)
        if bb is None:
            continue
        if bb[:5] == b"%PDF-":
            pdf = True
            continue
        seg = bb[a:b]
        if seg.strip():
            L("lost", root, a, seg[:80])
    spans = defaultdict(list)
    for r in rows[1:]:
        for sha, a, b in own[r["node_key"]]:
            spans[(space[r["node_key"]] if space else 0, sha)].append((a, b, r["node_key"]))
    for (_, sha), sp in spans.items():
        sp.sort()
        end, ek = -1, None
        for a, b, k in sp:
            if a < end and k != ek:
                bb = B(sha) or b""
                if bb[a:min(b, end)].strip():
                    L("dup", by_key[k], a, bb[a:min(b, end)][:60])
            if b > end:
                end, ek = b, k
    if pdf:
        return _doc_id(rows), leads

    # ---- node order, first lines ------------------------------------------------------------------------
    def first_off(r):
        ss = [s for s in (r.get("segments") or []) if s and s[0]]
        if not ss:
            return None
        sha, a = ss[0][0], min(s[1] for s in ss if s[0] == ss[0][0])
        bb = B(sha) or b""
        e = max(s[2] for s in ss if s[0] == sha)
        while a < e and bb[a:a + 1] in (b" ", b"\n", b"\r", b"\t"):
            a += 1
        return sha, a

    order = []
    for r in rows[1:]:
        fo = first_off(r)
        if fo:
            order.append((fo[1], r))
    order.sort(key=lambda x: x[0])
    starts = set()
    start_lines = set()
    src_sha = (root.get("segments") or [[None]])[0][0]
    src = B(src_sha) or b""
    for off, r in order:
        starts.add(off)
        start_lines.add(src.rfind(b"\n", 0, off) + 1)

    front = set()
    for r in rows:
        if (r.get("ext") or {}).get("role") in ("front_matter",) or r.get("kind") == "note" and (r.get("ext") or {}).get("role") == "front_matter":
            for sha, a, b in own[r["node_key"]]:
                front.add((sha, a, b))

    def in_front(off, sha=None):
        sha = sha or src_sha
        return any(s_ == sha and a <= off < b for s_, a, b in front)

    # repeated lines (running heads / footers) over the whole source
    rep = Counter()
    for off, lb in _lines(src, 0, len(src)):
        t = lb.decode("utf-8", "replace")
        n = _norm(t)
        if len(n) >= 6 and not n.startswith("|") and not set(n) <= set("-=_*#| ") and not designation(t):
            rep[n] += 1

    provs = [r for _, r in order if r.get("kind") in PROV]
    body_nodes = [r for _, r in order if r.get("kind") in BODY]
    last_body = None
    for _, r in order:
        if r.get("kind") in PROV:
            last_body = r

    # source designation lines (outside front matter)
    src_desig = []
    for off, lb in _lines(src, 0, len(src)):
        if in_front(off):
            continue
        t = lb.decode("utf-8", "replace")
        d = designation(t)
        if d and not _QUOTED.match(t):
            src_desig.append((off, t))
    md_lines = [(off, lb) for off, lb in _lines(src, 0, len(src)) if not in_front(off) and _MD.match(lb.decode("utf-8", "replace"))]

    # ---- whole act ------------------------------------------------------------------------------------
    # v3.13 (ACC5, V26 gazette LV/UA): an act of numbered points ("1. Noteikumi nosaka ...", "<p>2. ...", a designation
    # after an HTML tag "<p>2. pants</p>") prints its units with no designation word; two consecutive top-level points
    # at line starts count as two designations for whole_act (gazette only)
    pts_seq = False
    if family == "gazette" and len(provs) <= 1 and len(src_desig) < 2:
        seq, tagged = [], 0
        for off, lb in _lines(src, 0, len(src)):
            if in_front(off):
                continue
            t = _TAGS.sub("", lb.decode("utf-8", "replace"))
            m = _POINT.match(t)
            if m:
                seq.append(int(m.group(1)))
            elif lb.lstrip()[:1] == b"<" and designation(t) and not _QUOTED.match(t):
                tagged += 1
        pts_seq = tagged >= 2 or any(n_ - 1 in seq[:i_] for i_, n_ in enumerate(seq))
    if family == "gazette" and len(provs) == 1 and not any(
            r.get("kind") in ("heading", "preamble", "signature", "enacting_words", "title") for _o, r in order):
        nl_ = sum(1 for sha, a, b in own[provs[0]["node_key"]] for _x, lb in _lines(B(sha) or b"", a, b) if lb.strip())
        if nl_ >= 4:   # V26 class B: title, number, date, preamble, the one instruction and the signers in one provision
            L("whole_body_one_provision", provs[0], first_off(provs[0])[1] if first_off(provs[0]) else 0,
              b"one provision, no title/preamble/signature node")
    if len(provs) <= 1 and (len(src_desig) >= 2 or len(md_lines) >= 3 or pts_seq):
        if len(src_desig) >= 2 or len(md_lines) >= 3:
            L("whole_act", provs[0] if provs else root,
              src_desig[0][0] if src_desig else md_lines[0][0],
              (src_desig[1][1] if len(src_desig) > 1 else md_lines[1][1].decode("utf-8", "replace")))
        else:
            L("whole_act", provs[0] if provs else root, 0, b"numbered points printed, <= 1 provision")

    # ---- inner lines of body nodes ----------------------------------------------------------------------
    carries = []
    for oi, (off0, r) in enumerate(order):
        kind = r.get("kind")
        role = (r.get("ext") or {}).get("role")
        if kind in NOTBODY or r is root:
            continue
        own_lines = []
        for sha, a, b in own[r["node_key"]]:
            bb = B(sha) or b""
            for off, lb in _lines(bb, a, b):
                own_lines.append((off, lb))
        if kind == "unparsed":
            for off, lb in own_lines:
                t = lb.decode("utf-8", "replace")
                if designation(t) or _MD.match(t):
                    L("unparsed_structure", r, off, lb)
                    break
            continue
        nsha = own[r["node_key"]][0][0] if own[r["node_key"]] else src_sha
        src_n = B(nsha) or b""
        first_line_off = src_n.rfind(b"\n", 0, off0) + 1
        nonblank = [(off, lb) for off, lb in own_lines if lb.strip() and off != first_line_off and not (off < off0 <= off + len(lb))]
        is_prov = kind in PROV or kind in ("paragraph", "point")
        host_lab = (r.get("label_raw") or "")
        host_word = _word(host_lab or src_n[first_line_off:first_line_off + 80].decode("utf-8", "replace"))
        text_host = kind not in LOWBODY
        undivided = kind in LOWBODY and not kids.get(r["node_key"])
        # v3.11 (c): table blocks are exempt only in the publisher-text family (multilang) and in provision-like nodes
        table_ok = "c" in RULINGS and family == "multilang" and kind in PROV | {"paragraph", "point"}
        hm = re.match(r"^\s*\(?(\d{1,3})[.)]?\s*$", host_lab)
        host_num = int(hm.group(1)) if hm else None
        for i, (off, lb) in enumerate(nonblank):
            t = lb.decode("utf-8", "replace")
            if in_front(off, nsha):
                continue
            quoted = bool(_QUOTED.match(t))
            prevt = nonblank[i - 1][1].decode("utf-8", "replace") if i else ""
            d = designation(t)
            ismd = bool(_MD.match(t))
            if ismd or d:
                base = "md_heading" if ismd else "designation"
                body = _PREF.sub("", t).lstrip("*_ ")
                rest = body[len(d[1]):] if d and body.startswith(d[1]) else body
                if not text_host and undivided:
                    cls = base + "_undivided"           # an annex/division leaf holding numbered structure: routed
                elif not text_host:
                    cls = base + "_in_" + kind          # annex / division bodies with their own children: listed
                elif quoted:
                    cls = "quoted_" + base
                elif absorb._INSERT.search(prevt) or absorb._OPERAND.match(rest):
                    cls = base + "_operand"             # an amending instruction's operand (quoted new wording)
                elif _subordinate(host_word, body):
                    cls = base + "_sub"                 # e.g. a § paragraph inside a Brazilian Art.
                elif i == 0 and host_lab and _labtuple(body) and _labtuple(body) [0] == (_labtuple(host_lab) or ((),))[0] \
                        and _word(body) == _word(host_lab):
                    cls = base + "_echo"                # "## Art. 1" then the printed "Art. 1º ..." line
                else:
                    cls = base
                if ismd or d:
                    L(cls, r, off, lb)
            if kind == "annex":
                s0 = _PREF.sub("", t).strip()
                if _ROMAN_HEAD.match(s0) and caps_line(s0) and len(s0) <= 100:
                    L("caps_heading", r, off, lb)
            if text_host and _INLINE.search(t):
                L("designation_inline", r, off, lb)   # an article opens mid-line after a closing quotation
            if text_host and re.match(r"^\s*\d{1,3}\.\s*$", t):
                L("number_alone", r, off, lb)         # a printed number on its own line inside one node
            if text_host and host_num is not None and (re.match(r"^\s*\(?%d\s*[.)\-–]" % (host_num + 1), t)
                                                       or re.search(r"[,;:]\s+%d\s*[.)\-–]\s*\S" % (host_num + 1), t)):
                L("next_number_inside", r, off, lb)   # the next numbered sibling printed inside this one
            if text_host:
                s = _PREF.sub("", t).strip()
                nxt_t = nonblank[i + 1][1].decode("utf-8", "replace") if i + 1 < len(nonblank) else None
                if (_ROMAN_HEAD.match(s) and caps_line(s)) or (caps_line(t) and nxt_t is not None
                                                                 and (designation(nxt_t) or _MD.match(nxt_t))):
                    signer = ("d" in RULINGS and (kind == "signature" or role == "signature") and _ROMAN_HEAD.match(s) and caps_line(s)
                              and signer_initial_line(s.strip("*_ "), nxt_t))
                    L("caps_heading_signer" if signer else "caps_heading", r, off, lb)
                elif _NUM_CAPTION.match(s) and caps_line(s.split(".", 1)[1]):
                    L("caps_heading", r, off, lb)
                if page_line(t) or absorb.folio_line(t):
                    yr = re.match(r"^\s*(19\d\d|20\d\d)\s*$", t)
                    L("furniture_year" if yr else ("furniture_in_table" if table_ok and in_table(nsha, off, lb) else "furniture"),
                      r, off, lb)   # a bare year line is listed, not routed
                elif _running(t, rep):
                    L("furniture_in_table" if table_ok and in_table(nsha, off, lb) else "furniture", r, off, lb)
                if _ENACT.match(t) and kind != "enacting_words":
                    if kind in PROV:
                        L("merged", r, off, lb)
                    elif _OPERATIVE.match(t) and sum(1 for _o, x in nonblank[i + 1:] if x.strip()) >= 2:
                        L("merged", r, off, lb)         # preamble holding the operative part after its formula
                if _ANNEXH.match(t):
                    L("annex_in_body", r, off, lb)
                if (t.strip() in ("---", "***", "___", "* * *") and kind in PROV and (r is last_body or _is_last(r, order, oi))
                        and 1 <= len(nonblank) - i - 1 <= 6):
                    L("closing", r, off, lb)          # a printed rule, then the signer block
                if closing_line(t) and kind in PROV | {"paragraph", "point"}:
                    L("closing" if r is last_body or _is_last(r, order, oi) else "closing_mid", r, off, lb)
        if text_host and host_num is not None:
            fl_ = src_n[first_line_off:(src_n.find(b"\n", first_line_off) + 1 or len(src_n))].decode("utf-8", "replace")
            if re.search(r"[,;:]\s+%d\s*[.)\-–]\s*\S" % (host_num + 1), fl_):
                L("next_number_inside", r, off0, fl_[:80].encode())   # on the node's own first line
        if text_host and own[r["node_key"]]:
            # v3.11 (reading, doc 066 of ACC4): a one-line provision ("Art. 3. ... « ... » Art.4. L'article ...") has
            # all its text on its first line, which the line loop above skips; read the inline article there too
            eol = src_n.find(b"\n", off0)
            eol = len(src_n) if eol < 0 else eol
            for m_ in _INLINE.finditer(src_n[off0:eol].decode("utf-8", "replace")):
                pos = off0 + len(src_n[off0:eol].decode("utf-8", "replace")[:m_.start()].encode())
                if any(s_ == nsha and a_ <= pos < b_ for s_, a_, b_ in own[r["node_key"]]):
                    L("designation_inline", r, pos, src_n[pos:pos + 80])
                    break
        allown = [x.decode("utf-8", "replace") for _o, x in own_lines if x.strip()]
        alltext = "\n".join(allown)
        if text_host and alltext.count("\u00ab") > alltext.count("\u00bb") and oi + 1 < len(order):
            qk = sorted((c for c in kids.get(r["node_key"], ()) if _quoted_child(c)),
                        key=lambda c: min((x[1] for x in c.get("segments") or [] if x and x[0]), default=0))
            qt = "".join(seg_text(c) for c in qk)
            held = ("b" in RULINGS and bool(qk) and alltext.count("\u00ab") + qt.count("\u00ab") == alltext.count("\u00bb") + qt.count("\u00bb")
                    and alltext.rstrip().endswith("\u00ab")                 # the host keeps no quoted text itself
                    and bool(_QUOTE_END.search(seg_text(qk[-1]).rstrip())))   # nothing unquoted after the close
            # a quotation opened here closes in a later node; held (v3.11 b) when it closes inside the quoted children
            L("quote_unclosed_held" if held else "quote_unclosed", r, off0, allown[-1][:80].encode())
        seqv = []
        for x in allown[1:]:
            mm = re.match(r"^\s*(\d{1,3})[.)]\s|^\s*([一二三四五六七八九十]{1,3})、", x)
            if mm:
                seqv.append(int(mm.group(1)) if mm.group(1) else _cjk(mm.group(2)))
        for a_, b_ in zip(seqv, seqv[1:]):
            if 2 <= b_ < a_:
                L("list_restart", r, off0, ("list %s then %s" % (a_, b_)).encode())
                break
        if kind in ("paragraph", "point") and allown:
            pm = re.match(r"^\s*\(?(\d{1,3})[.)]\s", allown[0])
            if pm and (not host_lab or _labnum(host_lab) is None or _labnum(host_lab)[0] != int(pm.group(1))):
                L("label", r, off0, allown[0][:60].encode())
        if text_host and 1 <= len(allown) <= 4 and all(caps_line(x) for x in allown) and oi + 1 < len(order):
            L("heading_as_body", r, off0, allown[0].encode())   # a printed (topic) heading coded as a body node
        alone = [int(m.group(1)) for _o, x in nonblank for m in [re.match(rb"^\s*\(?(\d{1,3})[.)]?\s*$", x)] if m]
        if len(alone) >= 2 and any(b == a + 1 for a, b in zip(alone, alone[1:])) and not kids.get(r["node_key"]):
            L("numbered_run", r, off0, ("numbers alone: %s" % alone[:6]).encode())
        # carry: provision ends with a detached caption line, next node a provision
        if kind in PROV and nonblank:
            nxt = next((x for _, x in order[oi + 1:] if x.get("kind") not in NONTEXT or (x.get("ext") or {}).get("role") == "caption"), None)
            last_off, last_lb = nonblank[-1]
            t = _PREF.sub("", last_lb.decode("utf-8", "replace")).strip().strip("*_")
            prev = nonblank[-2][1].decode("utf-8", "replace").strip() if len(nonblank) >= 2 else ""
            words = t.split()
            if (nxt is not None and nxt.get("kind") in PROV and 1 <= len(words) <= 9 and t[:1].isupper()
                    and not t.endswith((",", ";", ":")) and (not t.endswith(".") or len(words) <= 5)
                    and (not prev or prev.endswith((".", ";", ":", ")")) or caps_line(prev))
                    and not closing_line(t) and not re.match(r"^\(?\d", t)):
                carries.append((r, last_off, last_lb, t))
        # empty body: labelled provision, nothing of its own but its label line, no children with text
        if kind in PROV and r.get("label_raw") and not nonblank and not kids.get(r["node_key"]):
            fl0 = src_n[first_line_off:(src_n.find(b"\n", first_line_off) + 1 or len(src_n))].decode("utf-8", "replace")
            d0 = designation(fl0)
            rest0 = _PREF.sub("", fl0).lstrip("*_ ")
            rest0 = rest0[len(d0[1]):] if d0 and rest0.startswith(d0[1]) else rest0
            if sum(1 for c in rest0 if c.isalpha()) < 3:
                L("empty_body", r, off0, fl0)
        # printed designation on the first line but no label; an annex node that is really an article
        if kind in PROV | {"annex", "division"}:
            fl1 = src_n[first_line_off:(src_n.find(b"\n", first_line_off) + 1 or len(src_n))].decode("utf-8", "replace")
            d1 = designation(fl1)
            nxt1 = [x for x in src_n[first_line_off:first_line_off + 300].decode("utf-8", "replace").split("\n") if x.strip()][1:2]
            numbered = bool(_NUMBERED.search(d1[1])) if d1 else False
            if d1 and not numbered and nxt1 and re.match(r"^[\s#*]*(?:\d{1,4}|[IVXLC]{1,7})(?:er|re|e)?\s*[.)\-–]?\s*$", nxt1[0]):
                numbered = True                    # "A N N E X E" then "1" on its own line
            if d1 and not host_lab and role not in ("next_instrument",):
                L("label_missing", r, off0, fl1)
            if kind == "annex" and d1 and _word(d1[1]) == "art":
                L("annex_kind", r, off0, fl1)
        # label on first line
        if kind in PROV and host_lab:
            fl = src_n[first_line_off:src_n.find(b"\n", first_line_off) if src_n.find(b"\n", first_line_off) >= 0 else len(src_n)]
            if kids.get(r["node_key"]):
                # label may sit on a heading child's line
                for c in kids[r["node_key"]]:
                    fo = first_off(c)
                    if fo and fo[1] <= off0 + 2:
                        pass
            ln = _labnum(host_lab)
            nl2 = src_n.find(b"\n", first_line_off)
            two = src_n[first_line_off:first_line_off + 400].decode("utf-8", "replace")
            two = "\n".join([x for x in two.split("\n") if x.strip()][:2])
            if ln and str(ln[0]) not in fl.decode("utf-8", "replace") and not _roman_in(fl, ln[0]):
                # look at the first own or child line; v3.11 (a): a label read from the publisher's index and
                # matching its row is listed, not routed
                L("label_publisher_index" if "a" in RULINGS and publisher_index_label(root, r, src) else "label", r, off0, fl[:60])

    prev_lab = {}
    for off0, r in order:
        if r.get("kind") in PROV:
            pk = r.get("parent_key")
            if not r.get("label_raw") and prev_lab.get(pk):
                L("unlabelled_after_labelled", r, off0, src[off0:off0 + 60])
            prev_lab[pk] = bool(r.get("label_raw"))
        elif r.get("kind") in ("annex", "preamble"):
            prev_lab[r.get("parent_key")] = False

    # carry: a series (>= 2) of provisions ending in a detached caption, or one caption with no end punctuation
    for r, off, lb, t in carries:
        if len(carries) >= 2 or not t.endswith((".", "!", "?")):
            L("carry", r, off, lb)
        else:
            L("carry_single", r, off, lb)

    # false caption: caption heading followed by a lower-case continuation line
    for oi, (off0, r) in enumerate(order):
        if r.get("kind") == "heading" and (r.get("ext") or {}).get("role") == "caption":
            e = max((s[2] for s in r.get("segments") or [] if s and s[0] == src_sha), default=off0)
            nxt = src[e:e + 200].lstrip(b" \t\r\n")
            cap = src[off0:e].decode("utf-8", "replace").strip()
            nl = nxt.split(b"\n", 1)[0].decode("utf-8", "replace").strip()
            if nl and (nl[:1].islower() or absorb._WRAP_END.search(cap)) and not cap.endswith((".", ":")):
                L("false_caption", r, off0, cap)

    # numbering of sibling provisions (same parent, same designation word; a new instrument or annex restarts)
    printed_nums = Counter()
    for off, t in src_desig:
        m = _LABNUM.search(t)
        if m:
            printed_nums[int(m.group(1))] += 1
    last = {}
    for off0, r in order:
        k = r.get("kind")
        if k == "annex" or (k == "preamble" and (r.get("ext") or {}).get("role") == "next_instrument"):
            last = {}
            continue
        if k not in PROV:
            continue
        lab = r.get("label_raw") or ""
        n = _labtuple(lab)
        if not n:
            continue
        key = (r.get("parent_key"), _word(lab), len(n[0]))
        prev = last.get(key)
        if prev is not None:
            if n == prev:
                L("seq_repeat", r, off0, lab)
            elif n < prev:
                L("seq_back", r, off0, lab)
            elif n[0][:-1] == prev[0][:-1] and n[0][-1] > prev[0][-1] + 1:
                missing = [x for x in range(prev[0][-1] + 1, min(n[0][-1], prev[0][-1] + 50)) if printed_nums.get(x)]
                if missing:
                    L("seq_gap", r, off0, "%s after %s; printed %s" % (lab, prev[0], missing[:5]))
        last[key] = n

    if family in COURTS:
        _court_leads(rows, order, own, kids, B, src, src_sha, L)
    if family in COURTS or family == "scripts":
        _front_matter_in_body(rows, own, B, src, src_sha, L)
    if family == "scripts":
        def in_prov(r):
            seen = 0
            while r is not None and seen < 50:
                if r.get("kind") in ("annex", "schedule"):
                    return False
                if r.get("kind") in PROV:
                    return True
                r = by_key.get(r.get("parent_key"))
                seen += 1
            return False
        for _o, r in order:
            if in_prov(r):
                for sha, a, b in own[r["node_key"]]:
                    for off, lb in _lines(B(sha) or b"", a, b):
                        if _ATTACH.search(lb.decode("utf-8", "replace")):
                            L("attachment_in_body", r, off, lb)   # an attachment's file line held in a provision
                            break

    # absorb (v2 Rule 6 detector), both confidences
    for h in absorb.scan_tree(rows, B, family):
        L("absorb_" + h.conf, by_key.get(h.node_key), h.offset, "%s %s" % (h.cls, h.marker))

    # differential: index provision starts inside one tree node
    if index_starts:
        own_of = []
        for r in rows[1:]:
            for sha, a, b in own[r["node_key"]]:
                if sha == src_sha:
                    own_of.append((a, b, r))
        for loff in index_starts:
            if loff in start_lines or in_front(loff):
                continue
            # accept a node start within the index line or the line before (label line outside index text)
            prevl = src.rfind(b"\n", 0, max(loff - 1, 0)) + 1
            nextl = src.find(b"\n", loff)
            if prevl in start_lines or any(loff <= s < (nextl if nextl >= 0 else len(src)) for s in starts):
                continue
            host = next((r for a, b, r in own_of if a <= loff < b), None)
            if host is None or host.get("kind") in NONTEXT:
                continue
            ln = src[loff:loff + 80]
            if not ln.strip():
                continue
            L("diff_index", host, loff, ln)
    return _doc_id(rows), leads


_INLINE = re.compile(r"[\u00bb\u201d\"]\s+(?:Article\s+|Art\.\s*|Artikel\s+|Artículo\s+|Artigo\s+|Articolo\s+)\d{1,4}(?:er)?\.?\s+[A-ZÀ-Ý]")
# v3.11 (reading, doc 066 of ACC4): "» Art.4. L'article 10 ..." (no space after "Art.") is caught too

# ---- v3.13 (ACC5): court families. Each lead is a reader-confirmed defect class (ast-wave2/classes/*.md) --------
COURTS = {"courts", "courts2", "p6courts", "courts_repo"}
_C_SKIP = {"header", "signature", "note", "furniture", "heading", "table", "image", "formula", "cell", "row", "caption"}
_C_TEXT = {"paragraph", "point", "item", "reasoning", "facts", "operative_part", "decision", "section", "division"}
_C_END = re.compile(r"[.!?؟:;…»\"'”)\]۔。．！？]\s*$")
_C_OPEN = re.compile(r"^(?:\(?\d{1,3}(?:\.\d{1,3})*\s*[.)\-–]|\(?[IVXLC]{1,7}\s*[.)\-–]|[a-z]{1,2}\)\s|[a-z]{1,2}\.\s+(?![a-zà-ÿ])|\(?[ivx]{1,4}\)\s|"
                     r"\([a-z0-9]{1,3}\)|[\-–—•*·]|[«“„\"'(]|[أ-ي]\s*[-–.)]|"
                     r"و?ف?(?:حيث|بما|لما|لذلك|عليه|بناء)|"
                     r"Attendu|Considérant|CONSIDERANT|Par ces motifs|PAR CES MOTIFS|Sur |Vu |#)")
_C_NUMONLY = re.compile(r"^\(?\d{1,3}(?:\.\d{1,3})*\.?\)?$|^[IVXLC]{1,6}\.?$|^[a-z]\)$")
_C_NUMLINE = re.compile(r"^[ \t>]*(?:\d{1,2}(?:\.\d{1,2}){0,3}(?:\.-|\.|-)?[ \t]+(?:[a-z]\)[ \t]+)?[A-ZÀ-ÝČŘŠŽŤĎŇĚÚŮÀ-ɏ]|"
                       r"[IVX]{1,6}\.[ \t]*$)")
_C_PARA_OPEN = re.compile(r"\n[ \t]*(?:Considérant|CONSIDERANT|CONSIDÉRANT|Attendu|ATTENDU|Vu |VU )")
_C_RUNIN = re.compile(r"[.;:!?)]\s+(\d{1,2})((?:\.\d{1,2}){1,3})\.?\s+(?=[A-ZÀ-Ý\d\"'\u201c\u201e(])")
_C_FOLIO = re.compile(r"[.!?؟:;۔]\s+\d{1,3}\s*$")
_C_FOLIO2 = re.compile(r"\s\d{1,3}\s*$")
_C_CAPTION = re.compile(r"^(?:Sur |Et sur |Mais sur )[^\n]{0,300}:\s*$")
_C_CJK_ITEM = re.compile(r"^(?:[（(][一二三四五六七八九十0-9０-９]{1,3}[）)]|[一二三四五六七八九十]{1,3}、)")
_TAGS = re.compile(r"^(?:\s*<[^>\n]{0,300}>)+")
_POINT = re.compile(r"^[\s#*>]*(\d{1,3})\.(?!\d)\s*\S")
_ATTACH = re.compile(r"\.(?:pdf|PDF|docx?|xlsx?|odt|ods)\s*$|^\s*(?:附表|附件|附錄|附录|附圖|附图)")
_YAML_KEY = re.compile(rb"^[A-Za-z_][\w-]{0,40}:")


def _own_text(r, own, B):
    return b"".join((B(s) or b"")[a:b] for s, a, b in own[r["node_key"]])


def _court_leads(rows, order, own, kids, B, src, src_sha, L):
    """Court decisions (courts, courts2, p6courts, courts_repo). Leads, each from a reader-confirmed class:
    court_para_joined       printed paragraphs on their own lines (>= 2 line breaks after . ; :) held in one paragraph
                            (FR considérant/visa lines, CZ whole reasoning: V16)
    court_split_inline      a paragraph node that opens mid-line after another node's text (cut inside a line at a
                            citation stop or an anonymisation ellipsis; a numeral read as a label: V16 FR/CZ)
    court_split_mid         a paragraph node that ends mid-sentence and the next unlabelled paragraph finishes it
                            (NL CRvB, CH, LB, PL: V17, V5, V22, V12)
    court_label_only        a node holding only its printed number, its text in the next node (NL, CH: V17)
    court_numbered_runin    a dotted paragraph number ("3.2", "3.1.3.") run in after a sentence end inside a paragraph
                            of the same number series, or two such numbers in one node (p6courts NL: V34)
    court_numbered_inside   a numbered paragraph line ("2.-", "3.- a)", "4.6 X") or a Roman section line alone ("V.")
                            inside another node's own text (CH, CZ, NL: V16, V17, V34)
    court_caption_in_header a ground caption ("Sur le moyen ... :") held in the header (p6courts FR: V12)
    court_part_order        a reasoning part holding only its caption while the next part is facts, or facts after
                            the reasoning (p6courts FR: V12)
    court_folio_tail        a paragraph ending in a page number (after a sentence end, or before a note) (QA, LB: V4, V22)
    """
    text_nodes = []
    for _o, r in order:
        if r.get("kind") in _C_SKIP:
            continue
        t = _own_text(r, own, B)
        if t.strip():
            text_nodes.append((_o, r, t))
    parent_kind = {r["node_key"]: r.get("kind") for r in rows}
    for i, (off0, r, t) in enumerate(text_nodes):
        kind = r.get("kind")
        u = t.decode("utf-8", "replace")
        s = u.strip()
        if kind in ("paragraph", "point") and (len(re.findall(r"[.;:]\s*\n\s*\S", s)) >= 2 or _C_PARA_OPEN.search(s)):
            L("court_para_joined", r, off0, s[:80].encode())
        if kind in ("paragraph", "point") and not _C_CJK_ITEM.match(s):   # a run-in CJK list item is its own node
            ls = src.rfind(b"\n", 0, off0) + 1
            if src[ls:off0].strip() and off0 > 0:
                prev = text_nodes[i - 1] if i else None
                if prev is not None and prev[1].get("kind") in ("paragraph", "point") and any(a_ < off0 and b_ > ls for s_, a_, b_ in own[prev[1]["node_key"]] if s_ == src_sha):
                    L("court_split_inline", r, off0, src[ls:off0 + 40])
        if kind in ("paragraph", "point") and _C_NUMONLY.match(s) and not kids.get(r["node_key"]):
            L("court_label_only", r, off0, s.encode())
        lines = u.split("\n")
        if kind in _C_TEXT:
            for ln in lines[1:]:
                if _C_NUMLINE.match(ln):
                    L("court_numbered_inside", r, off0, ln[:80].encode())
                    break
        if kind in _C_TEXT:
            lm = re.match(r"^\s*(\d{1,2})(?:\.\d{1,2})*\.?\s*$", r.get("label_raw") or "")
            ri = [m_ for m_ in _C_RUNIN.finditer(u) if m_.start() > 8]
            if (lm and any(m_.group(1) == lm.group(1) for m_ in ri)) or len(ri) >= 2:
                L("court_numbered_runin", r, off0, u[ri[0].start():ri[0].start() + 60].encode())   # NL HR: V34
        if kind in ("paragraph", "point") and _C_FOLIO.search(s):
            L("court_folio_tail", r, off0, s[-40:].encode())
        if i + 1 < len(text_nodes):
            o2, y, ty = text_nodes[i + 1]
            pk_ = parent_kind.get(r.get("parent_key"))
            sy = ty.decode("utf-8", "replace").strip()
            # header and signature lines are printed one per line by design; there only a lower-case continuation of a
            # long line counts (a split Sumário point: V20 PT)
            if (kind == "paragraph" and y.get("kind") == "paragraph" and y.get("parent_key") == r.get("parent_key")
                    and (pk_ not in ("header", "signature") or (sy[:1].islower() and len(s) >= 40))):
                # a label read from a number that continues the sentence ("14 op 15 januari": V17 NL) does not excuse it
                if (s and sy and not _C_END.search(s) and not _C_NUMONLY.match(s)
                        and (not (y.get("label_raw") or "") or re.match(r"^\(?\d{1,3}\)?\s+[a-zà-ÿ]", sy))
                        and not _C_OPEN.match(sy) and not designation(sy.split("\n", 1)[0])):
                    L("court_split_mid", y, o2, (s[-30:] + " | " + sy[:30]).encode())
    # folio before a note (QA watermark): the paragraph ends in a bare number and the next node is a note/furniture
    for oi, (off0, r) in enumerate(order):
        if r.get("kind") in ("paragraph", "point") and oi + 1 < len(order) and order[oi + 1][1].get("kind") in ("note", "furniture"):
            s = _own_text(r, own, B).decode("utf-8", "replace").rstrip()
            if _C_FOLIO2.search(s):
                L("court_folio_tail", r, off0, s[-40:].encode())
    # p6courts FR: the ground caption in the header; a reasoning part of its caption only, then facts
    secs = [(o, r) for o, r in order if r.get("kind") in ("header", "facts", "reasoning", "operative_part")
            and parent_kind.get(r.get("parent_key")) not in ("facts", "reasoning", "operative_part", "header")]
    for j, (o, r) in enumerate(secs):
        if r.get("kind") == "header":
            for c in kids.get(r["node_key"], ()):
                if c.get("kind") in ("heading", "note"):
                    ct = _own_text(c, own, B).decode("utf-8", "replace").strip()
                    if _C_CAPTION.match(ct) and not ct.startswith("Sur le pourvoi") and len(ct) < 300:
                        L("court_caption_in_header", c, o, ct[:80].encode())
        if r.get("kind") == "reasoning" and j + 1 < len(secs) and secs[j + 1][1].get("kind") == "facts":
            ks = kids.get(r["node_key"], ())
            if all(c.get("kind") == "heading" for c in ks) and len(_own_text(r, own, B).strip()) < 200:
                L("court_part_order", r, o, b"reasoning of its caption only, then facts")
        if r.get("kind") == "facts" and any(x.get("kind") == "reasoning" for _x, x in secs[:j]):
            L("court_part_order", r, o, b"facts after the reasoning")


def _front_matter_in_body(rows, own, B, src, src_sha, L):
    """A YAML front matter block (--- ... ---) at the start of the held source owned by a body node (scripts TW: V30)."""
    if not src.startswith(b"---"):
        return
    end = src.find(b"\n---", 3)
    if end < 0 or end > 20000:
        return
    blk = src[3:end]
    if not any(_YAML_KEY.match(x) for x in blk.split(b"\n") if x.strip()):
        return
    for r in rows[1:]:
        if r.get("kind") in NOTBODY or (r.get("ext") or {}).get("role") == "front_matter":
            continue
        for s, a, b in own[r["node_key"]]:
            if s == src_sha and a < end and src[a:min(b, end)].strip():
                L("front_matter_in_body", r, a, src[a:a + 60])
                return


def _cjk(t: str) -> int:
    d = {c: i + 1 for i, c in enumerate("一二三四五六七八九")}
    if t == "十":
        return 10
    if t.startswith("十"):
        return 10 + d.get(t[1:], 0)
    if "十" in t:
        a, _, b = t.partition("十")
        return d.get(a, 0) * 10 + d.get(b, 0)
    return d.get(t, 0)


def _is_last(r, order, oi):
    return not any(x.get("kind") in PROV for _, x in order[oi + 1:])


def _roman_in(fl: bytes, n: int) -> bool:
    vals = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"),
            (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    s, x = "", n
    for v, c in vals:
        while x >= v:
            s += c
            x -= v
    return s in fl.decode("utf-8", "replace")


# ---- lint index differential --------------------------------------------------------------------------
def index_map(units_json, stage):
    """unit -> {file: [line_start,...]} from each unit's lint index provisions.parquet (1-based lines)."""
    import pyarrow.parquet as pq
    out = {}
    for u in json.load(open(units_json))["units"]:
        d = u.get("index")
        if not d:
            continue
        p = os.path.join(stage.rstrip("/") + d, "provisions.parquet") if stage else os.path.join(d, "provisions.parquet")
        if not os.path.exists(p):
            continue
        t = pq.read_table(p, columns=["act_id", "file", "line_start", "seq"]).to_pylist()
        m = defaultdict(list)
        for x in t:
            m[x["file"] or x["act_id"]].append((x["seq"] or 0, x["line_start"]))
        out[u["unit"]] = {k: [ls for _, ls in sorted(v)] for k, v in m.items()}
    return out


def _index_starts(rows, imap, src):
    if not imap:
        return None
    ext = rows[0].get("ext") or {}
    m = imap.get(ext.get("unit") or "")
    if not m:
        return None
    f = ext.get("file") or ""
    ls = m.get(f) or m.get(re.sub(r"\.md$", "", f)) or m.get(ext.get("act") or "")
    if not ls or len(ls) < 2:
        return None
    line_off = [0]
    for i, c in enumerate(src):
        if c == 10:
            line_off.append(i + 1)
    out = []
    for l in ls[1:]:
        if l and 1 <= l <= len(line_off):
            out.append(line_off[l - 1])
    return out


# ---- driver -----------------------------------------------------------------------------------------------
STAGES = []  # stage roots that mirror /data/lint paths (set by --stage); a held source is used only if its sha256 matches


class _Blobs:
    """Store blobs, else the held source named by the build's sources.jsonl, read from a stage and sha-verified."""

    def __init__(self, store):
        self.b = absorb.Blobs(store)
        self.paths = {}
        for cand in (os.path.join(store, "sources.jsonl"), os.path.join(os.path.dirname(store.rstrip("/")), "sources.jsonl"),
                     os.path.join(os.path.dirname(os.path.dirname(store.rstrip("/"))), "sources.jsonl")):
            if os.path.exists(cand):
                for line in open(cand, encoding="utf-8"):
                    x = json.loads(line)
                    if x.get("source_sha256") and x.get("path"):
                        self.paths[x["source_sha256"]] = x["path"]
                break

    def __call__(self, sha):
        v = self.b(sha)
        if v is not None:
            return v
        p = self.paths.get(sha)
        if not p:
            return None
        for root in STAGES + [""]:
            q = (root.rstrip("/") + p) if root else p
            try:
                with open(q, "rb") as f:
                    v = f.read()
            except OSError:
                continue
            if hashlib.sha256(v).hexdigest() == sha:
                return v
        return None


_W_STATE = {}


def _one(args):
    store, rows, family, s2 = args
    blobs = _W_STATE.get(store)
    if blobs is None:
        blobs = _W_STATE[store] = _Blobs(store)
    imap = _W_STATE.get("imap")
    root = rows[0]
    ss = (root.get("segments") or [[None]])[0][0]
    src = (blobs(ss) or b"") if ss else b""
    ist = _index_starts(rows, imap, src) if imap and src[:5] != b"%PDF-" else None
    try:
        did, leads = check_tree(rows, blobs, ist, family)
    except Exception as e:  # a checker failure is itself a lead: never a silent pass
        did, leads = _doc_id(rows), [["checker_error", "", 0, repr(e)[:100]]]
    rec = {"doc": did, "tree_id": root.get("tree_id"), "nodes": len(rows),
           "provisions": sum(1 for r in rows if r.get("kind") in PROV), "store": store,
           "index_diff_basis": None if ist is None else len(ist)}
    if s2 is not False:
        rec["rerun_equal"] = (s2 == _rowsig(rows))
        if not rec["rerun_equal"]:
            leads.append(["rerun", "", 0, "missing" if s2 is None else "differs"])
    rec["classes"] = dict(Counter(l[0] for l in leads))
    rec["route"] = sorted(c for c in rec["classes"] if gating(c))
    rec["leads"] = sorted(leads, key=lambda l: (not gating(l[0]), l[2]))[:200]
    return rec


def _init(imap, stages=(), pubindex=(), rulings=None):
    _W_STATE["imap"] = imap
    if rulings is not None:
        RULINGS.clear()
        RULINGS.update(rulings)
    if stages and not STAGES:
        STAGES.extend(stages)
    if pubindex and not PUBINDEX:
        PUBINDEX.extend(pubindex)


def scan_store(store, family="", rerun=None, imap=None, procs=1):
    sig2 = {}
    if rerun:
        for rows in trees(rerun):
            sig2[_doc_id(rows)] = _rowsig(rows)
    jobs = ((store, rows, family, (sig2.get(_doc_id(rows)) if rerun else False)) for rows in trees(store))
    if procs > 1:
        with ProcessPoolExecutor(procs, initializer=_init, initargs=(imap, tuple(STAGES), tuple(PUBINDEX), tuple(RULINGS))) as ex:
            return list(ex.map(_one, jobs, chunksize=8))
    _init(imap)
    return [_one(j) for j in jobs]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("scan")
    s.add_argument("stores", nargs="+")
    s.add_argument("--rerun", nargs="*", default=None)
    s.add_argument("--out", required=True)
    s.add_argument("--family", default="")
    s.add_argument("--units")
    s.add_argument("--stage", default="")
    s.add_argument("--procs", type=int, default=1)
    s.add_argument("--rulings", default="a", help="v3.11 rulings to enable (default a; b, c, d are held)")
    s.add_argument("--publisher-index", default="",
                   help="GITDIR@COMMIT[,...]: held corpus history at its pin, for labels read from the act README")
    m = sub.add_parser("summary")
    m.add_argument("scan")
    m.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "scan":
        STAGES.extend(x for x in a.stage.split(",") if x)
        PUBINDEX.extend(tuple(x.rsplit("@", 1)) for x in a.publisher_index.split(",") if "@" in x)
        RULINGS.clear()
        RULINGS.update(a.rulings)
        imap = index_map(a.units, STAGES[0] if STAGES else "") if a.units else None
        reruns = a.rerun or [None] * len(a.stores)
        res = []
        for st, rr in zip(a.stores, reruns):
            res.extend(scan_store(st, a.family, rr, imap, a.procs))
        with open(a.out, "w", encoding="utf-8") as f:
            for r in res:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        c = Counter()
        for r in res:
            c.update(r["classes"].keys())
        print(json.dumps({"version": VERSION, "docs": len(res), "routed": sum(1 for r in res if r["route"]),
                          "any_lead": sum(1 for r in res if r["classes"]),
                          "docs_by_class": dict(c.most_common())}))
    elif a.cmd == "summary":
        res = [json.loads(l) for l in open(a.scan, encoding="utf-8")]
        c = Counter()
        for r in res:
            c.update(r["classes"].keys())
        s = {"version": VERSION, "docs": len(res), "flagged": sum(1 for r in res if r["classes"]),
             "docs_by_class": dict(c.most_common())}
        print(json.dumps(s))
        if a.out:
            json.dump(s, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
