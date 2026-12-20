#!/usr/bin/env python3
"""lint_bill: lint a bill's text against the law of its country as held in our public law repository.

    python3 tools/lint_bill.py --country cz --law PATH/czechia-law \
        --bill PATH/czechia-law/navrhy/snemovna/2025/376/t037600.md --out OUT

Writes OUT/report.txt, OUT/report.html and OUT/findings.json. Standard library only (Python 3.8 or later).
See examples/bill-lint/README.md for a worked example and the exact commands.

What it checks
  slips       the bill's own text: the mechanical detectors in pipeline/checks/modules that apply to its language,
              numbering of points, articles, paragraphs and letters, unbalanced quotation marks, penalty
              ranges whose lower bound is not below the upper bound, doubled words, the title of each act
              the bill names against the title we hold, and (with history) the list of amending acts.
  amendment   every amendment instruction the reader understands: the unit it names exists on the date,
              the words it strikes or replaces are there, a new unit does not already exist, renumbering
              covers the units that follow; instructions it does not understand are listed as not read.
  references  every provision the bill cites, resolved against the law as the bill would leave it: the act
              is held, the section, paragraph and letter exist and are in force on the date; references
              elsewhere in the law to units the bill renumbers or repeals and does not update.
  terms       terms the act being amended defines (or names with "dále jen"), redefined or replaced by their
              long form in the bill; multi-word terms the bill uses that other acts define and the amended
              act does not.
  higher law  LEADS only: a clash with higher law is a lead until a court or parliament decides. EU acts the
              bill cites that are not in force or not held; directives the amended act transposes that share
              words with the changed provisions; constitutional court decisions on the changed provisions
              and the constitutional articles they cite; a fixed commencement date already past.
  courts      decisions of the top courts we hold (J1 highest ordinary, J2 constitutional, J3 highest
              specialist, J4 international) that cite the provisions the bill changes.

Severity: error = a fault the texts themselves show; lead = for a person to look at; note = context.
Nothing here decides what the law is. Every finding gives the provision, the words and the official link.
"""
import argparse
import csv
import datetime as dt
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
from concurrent.futures import ProcessPoolExecutor

VERSION = "0.1.0"
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
LEGIS_LEVELS = ("acts", "secondary", "regional", "local")
ALL_LEVELS = ("constitution",) + LEGIS_LEVELS
COURTS = {"J1": "highest ordinary court", "J2": "constitutional court", "J3": "highest specialist court",
          "J4": "international courts"}
SUPPORTED = {"cz": "Czechia"}

# ----------------------------------------------------------------------------------------------- text helpers


def squash(s):
    s = unicodedata.normalize("NFC", s).replace(" ", " ").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def fold(s):
    """The form used to compare words (spacing before punctuation and dash variants folded); never shown."""
    s = re.sub(r"</?sup>", "", s).replace("\\.", ".")      # footnote marks "<sup>15</sup>)" read as "15)"
    s = squash(s).replace("–", "-").replace("—", "-").replace("‑", "-")
    s = re.sub(r"\s+([,.;:)])", r"\1", s)
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", "", s)       # "15 204 Kč" and "15204 Kč" read alike
    return re.sub(r"([(])\s+", r"\1", s)


def short(s, n=240):
    s = squash(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman(s):
    if not s or any(c not in ROMAN for c in s):
        return None
    return sum(-ROMAN[c] if i + 1 < len(s) and ROMAN[s[i + 1]] > ROMAN[c] else ROMAN[c] for i, c in enumerate(s))


CZ_LETTERS = "a b c d e f g h i j k l m n o p q r s t u v w x y z".split()   # Czech lists run h), i): no ch)


def label_order(lab):
    """Sort key for a unit label: 103 < 103a < 104; letters in Czech order (h, ch, i)."""
    lab = (lab or "").lower()
    m = re.match(r"^(\d+)([a-z]*)$", lab)
    if m:
        return (int(m[1]), m[2])
    if lab in CZ_LETTERS:
        return (CZ_LETTERS.index(lab), "")
    if re.fullmatch(r"z[a-z]", lab):                          # za), zb) … after z)
        return (len(CZ_LETTERS) + CZ_LETTERS.index(lab[1]), "")
    return (10 ** 6, lab)


def next_label(lab):
    lab = lab.lower()
    if re.fullmatch(r"\d+", lab):
        return str(int(lab) + 1)
    m = re.fullmatch(r"(\d+)([a-y])", lab)
    if m:
        return m[1] + chr(ord(m[2]) + 1)
    if lab in CZ_LETTERS and lab != "z":
        return CZ_LETTERS[CZ_LETTERS.index(lab) + 1]
    if lab == "z":
        return "za"
    if re.fullmatch(r"z[a-y]", lab):
        return "z" + chr(ord(lab[1]) + 1)
    return None


def expand(labels):
    """'4 až 6' -> [4,5,6]; '3, 4 a 5' -> [3,4,5]; 'b) až d)' -> [b,c,d]."""
    s = labels.replace(")", " ").replace(",", " ")
    toks = [t for t in re.split(r"\s+", s) if t and t not in ("a", "nebo", "anebo")]
    out = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t == "až" and out and i + 1 < len(toks):
            a, b = out[-1], toks[i + 1].lower()
            mm = re.fullmatch(r"(\d+)([a-z])", b)
            if mm and a == mm[1]:          # "19 až 19f": 19, 19a … 19f
                out += [a + chr(c) for c in range(ord("a"), ord(mm[2]) + 1)]
                i += 2
                continue
            cur = a
            for _ in range(60):
                cur = next_label(cur)
                if cur is None:
                    break
                out.append(cur)
                if cur == b:
                    break
            if out[-1] != b:
                out.append(b)
            i += 2
            continue
        if re.fullmatch(r"\d+[a-z]?|[a-z]{1,2}", t):
            out.append(t.lower())
        i += 1
    return out


# ----------------------------------------------------------------------------------------------- the act model

HEAD_RE = re.compile(r"^#{2,6}\s+(?:(§)\s*(\d+[a-z]{0,2})|(?:Čl\.|Článek)\s*(\d+[a-z]{0,2}|[IVXLC]+[a-z]?))\.?\s*"
                     r"(?:\*\(účinnost od (\d{4}-\d{2}-\d{2})\)\*)?\s*$")
ANY_HEAD = re.compile(r"^#{1,6}\s")
PEND_RE = re.compile(r"\s*\*\(účinnost od (\d{4}-\d{2}-\d{2})\)\*\s*$")
PARA_RE = re.compile(r"^\((\d+[a-z]?)\)\s*")
LETTER_RE = re.compile(r"^([a-z]{1,2})\)\s+")
POINT_RE = re.compile(r"^\\?(\d+[a-z]?)\\?\.\s+")


class Block:
    __slots__ = ("path", "role", "text", "pending", "by_bill")

    def __init__(self, path, role, text, pending=None, by_bill=False):
        self.path, self.role, self.text, self.pending, self.by_bill = path, role, text, pending, by_bill


class Section:
    def __init__(self, kind, num, line=0, pending=None):
        self.kind, self.num, self.line, self.pending = kind, num, line, pending
        self.heading = ""
        self.blocks = []
        self.by_bill = False

    def label(self):
        return ("§ " if self.kind == "§" else "čl. ") + self.num

    def units(self, path):
        n = len(path)
        return [b for b in self.blocks if b.path[:n] == tuple(path)]

    def exists(self, path):
        return bool(self.units(path)) if path else True

    def text(self, path=(), intro=False):
        if intro:
            bl = [b for b in self.blocks if b.path == tuple(path) and b.role == "intro"]
            return " ".join(b.text for b in bl[:1])
        return " ".join(b.text for b in self.units(path))

    def children(self, path, depth):
        seen = []
        for b in self.blocks:
            if len(b.path) > depth and b.path[:depth] == tuple(path) and b.path[depth] and b.path[depth] not in seen:
                seen.append(b.path[depth])
        return seen

    def pending_dates(self, path):
        return sorted({b.pending for b in self.units(path) if b.pending})


def parse_body(lines, sec, by_bill=False):
    """Paragraphs '(1)', letters 'a)' and points '1.' into blocks; text after a list is the paragraph's tail."""
    para = letter = None
    first = True
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        pm = PEND_RE.search(s)
        pend = pm[1] if pm else None
        s = PEND_RE.sub("", s).strip()
        if first and s.startswith("**") and s.endswith("**"):
            sec.heading = s.strip("*").strip()
            first = False
            continue
        first = False
        m = PARA_RE.match(s)
        if m:
            para, letter = m[1], None
            sec.blocks.append(Block((para,), "intro", squash(s), pend, by_bill))
            continue
        m = LETTER_RE.match(s)
        if m and m[1] not in ("se", "je", "na", "do", "od", "po", "ve", "za", "či"):
            letter = m[1]
            sec.blocks.append(Block((para or "", letter), "intro", squash(s), pend, by_bill))
            continue
        m = POINT_RE.match(s)
        if m and letter is not None:
            sec.blocks.append(Block((para or "", letter, m[1]), "intro", squash(s), pend, by_bill))
            continue
        if letter is not None:
            sec.blocks.append(Block((para,) if para else (), "tail", squash(s), pend, by_bill))
            letter = None
            continue
        sec.blocks.append(Block((para,) if para else (), "intro" if not sec.units((para,) if para else ()) else "tail",
                                squash(s), pend, by_bill))


class Act:
    def __init__(self, path, meta, text):
        self.path, self.meta = path, meta
        self.sections = {}
        self.order = []
        cur = None
        body = []
        for i, line in enumerate(text.splitlines()):
            m = HEAD_RE.match(line)
            if m or ANY_HEAD.match(line):
                if cur is not None:
                    parse_body(body, cur)
                cur, body = None, []
                if m:
                    kind = "§" if m[1] else "čl"
                    num = (m[2] or m[3]).lower()
                    if kind == "čl" and roman(num.upper()):
                        num = str(roman(num.upper()))
                    key = (kind, num)
                    if key in self.sections:  # a repeated label (e.g. in an annex) keeps the first
                        key = (kind, num + "~%d" % i)
                    cur = Section(kind, num, i + 1, m[4])
                    self.sections[key] = cur
                    self.order.append(key)
                continue
            if cur is not None:
                body.append(line)
        if cur is not None:
            parse_body(body, cur)

    def get(self, kind, num):
        return self.sections.get((kind, num.lower()))

    def title(self):
        return self.meta.get("nazev", self.path)


def read_front(path, limit=40):
    meta = {}
    try:
        with open(path, encoding="utf-8") as f:
            first = f.readline()
            if not first.startswith("---"):
                return meta
            for _ in range(limit):
                line = f.readline()
                if not line or line.startswith("---"):
                    break
                m = re.match(r'^([\w-]+):\s*"?(.*?)"?\s*$', line)
                if m:
                    meta[m[1]] = m[2]
    except OSError:
        pass
    return meta


def split_front(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end > 0:
            for line in text[3:end].splitlines():
                m = re.match(r'^([\w-]+):\s*"?(.*?)"?\s*$', line)
                if m:
                    meta[m[1]] = m[2]
            text = text[end + 4:]
    return meta, text


# ----------------------------------------------------------------------------------------------- Czechia: the law

CONSTITUTION_EXTRA = {"sb/1993/2.md"}           # the Charter, published as a resolution, part of the constitutional order
DRUH_LEVEL = {"Ústavní zákon": "constitution", "Zákon": "acts", "Zákonné opatření": "acts", "Dekret": "acts",
              "Nařízení vlády": "secondary", "Vyhláška": "secondary", "Vyhláška vlády": "secondary",
              "Nařízení": "secondary", "Opatření": "secondary", "Rozhodnutí": "secondary", "Předpis": "secondary",
              "Zásady": "secondary", "Úmluva": "international", "Dohoda": "international", "Smlouva": "international"}
# Conventional short names courts and drafters use. Ambiguous abbreviations (e.g. "tr. zák." for both the
# criminal codes of 1961 and 2009) are left out on purpose.
CZ_ABBREV = {"sb/2009/40.md": ["tr. zákoníku", "trestního zákoníku"], "sb/1961/141.md": ["tr. ř.", "trestního řádu"],
             "sb/1963/99.md": ["o. s. ř.", "občanského soudního řádu"], "sb/2002/150.md": ["s. ř. s.", "soudního řádu správního"],
             "sb/2012/89.md": ["o. z.", "občanského zákoníku"], "sb/2006/262.md": ["zák. práce", "zákoníku práce"],
             "sb/2004/500.md": ["správního řádu"], "sb/2013/292.md": ["z. ř. s."], "sb/2009/280.md": ["daňového řádu"],
             "sb/1993/1.md": ["Ústavy"], "sb/1993/2.md": ["Listiny", "Listiny základních práv a svobod"],
             "sb/2000/361.md": ["zákona o silničním provozu"]}
MONTHS = {m: i + 1 for i, m in enumerate("ledna února března dubna května června července srpna září října listopadu prosince".split())}


def cz_level(path, meta):
    if path in CONSTITUTION_EXTRA:
        return "constitution"
    if path.startswith("sbms/") or path.startswith("eu/"):
        return "international"
    if path.startswith("local/"):
        parts = path.split("/")
        return "regional" if len(parts) > 2 and parts[2].endswith("-kraj") else "local"
    druh = meta.get("druh", "")
    if druh == "Sdělení" and re.search(r"(?i)smlouv|úmluv|dohod|protokol", meta.get("nazev", "")):
        return "international"
    return DRUH_LEVEL.get(druh, "other")


def genitive(name):
    """'trestní zákoník' -> 'trestního zákoníku'; 'zákon o silniční dopravě' -> 'zákona o silniční dopravě'."""
    name = name.strip()
    m = re.match(r"^(zákon|zákoník|řád)\s+(o\s.+)$", name, re.I)
    if m:
        return {"zákon": "zákona", "zákoník": "zákoníku", "řád": "řádu"}[m[1].lower()] + " " + m[2]
    words = name.split()
    out = []
    for i, w in enumerate(words):
        if re.search(r"(?:í)$", w) and i < len(words) - 1:
            out.append(w + "ho")
        elif re.search(r"ý$", w) and i < len(words) - 1:
            out.append(w[:-1] + "ého")
        elif w.endswith("ník") or w.endswith("řád") or w.endswith("kodex"):
            out.append(w + "u")
            out.extend(words[i + 1:])
            break
        elif w == "zákon":
            out.append("zákona")
            out.extend(words[i + 1:])
            break
        else:
            return None
    return " ".join(out)


class CzLaw:
    def __init__(self, root, date, levels, international):
        self.root = os.path.abspath(root)
        if not os.path.isdir(os.path.join(self.root, "sb")):
            raise SystemExit("--law %s: no sb/ folder; give a clone of the country's public law repository" % root)
        self.date = date
        self.levels = set(levels)
        self.international = international
        self.cache = {}
        self.meta_cache = {}
        self.corpus = {}
        try:
            with open(os.path.join(self.root, "corpus.json"), encoding="utf-8") as f:
                self.corpus = json.load(f)
        except (OSError, ValueError):
            pass
        self.commit = self.git("rev-parse", "HEAD") or "unknown"
        self.shallow = (self.git("rev-parse", "--is-shallow-repository") or "true") == "true"
        self.alias = {}       # genitive name -> path
        self._defs = None

    def git(self, *args):
        try:
            r = subprocess.run(["git", "-C", self.root] + list(args), capture_output=True, text=True, timeout=600)
            return r.stdout.strip() if r.returncode == 0 else None
        except (OSError, subprocess.SubprocessError):
            return None

    def act_path(self, number, year, coll="Sb."):
        folder = "sbms" if "m. s" in coll else "sb"
        return "%s/%s/%s.md" % (folder, int(year), int(number))

    def meta(self, path):
        if path not in self.meta_cache:
            self.meta_cache[path] = read_front(os.path.join(self.root, path))
        return self.meta_cache[path]

    def held(self, path):
        return os.path.isfile(os.path.join(self.root, path))

    def level(self, path):
        return cz_level(path, self.meta(path))

    def text_on_date(self, path):
        """The text in force on the date. History is read only from a full clone; a shallow clone gives the
        record's latest text, in which fragments not yet in force carry '*(účinnost od ...)*'."""
        full = os.path.join(self.root, path)
        if not self.shallow:
            log = self.git("log", "--format=%H%x09%(trailers:key=In-force,valueonly,separator=)", "main", "--", path)
            best = None
            for line in (log or "").splitlines():
                h, _, day = line.partition("\t")
                day = day.strip()
                if day and day <= self.date and (best is None or day > best[1]):
                    best = (h, day)
            if best:
                t = self.git("show", "%s:%s" % (best[0], path))
                if t is not None:
                    return t, best[1]
        try:
            with open(full, encoding="utf-8") as f:
                return f.read(), None
        except OSError:
            return None, None

    def act(self, path):
        if path not in self.cache:
            t, version = self.text_on_date(path)
            if t is None:
                self.cache[path] = None
            else:
                meta, body = split_front(t)
                a = Act(path, meta, body)
                a.version = version
                self.cache[path] = a
        return self.cache[path]

    def amending_acts(self, path):
        if self.shallow:
            return None
        out = self.git("log", "--format=%an", "main", "--", path)
        return out.splitlines() if out is not None else None

    def url(self, path, version=None):
        m = self.meta(path)
        u = m.get("eli") or m.get("eur-lex") or ""
        if u and version and "e-sbirka.cz/eli/" in u:
            u = u.rstrip("/") + "/" + version
        return u

    def files(self, levels):
        """Every held file of the chosen levels, with its level."""
        roots = ["sb"]
        if self.international and "international" in levels:
            roots += ["sbms"]
        if levels & {"regional", "local"}:
            roots += ["local"]
        for r in roots:
            base = os.path.join(self.root, r)
            for d, _, fs in os.walk(base):
                for f in fs:
                    if f.endswith(".md") and not f.startswith("README"):
                        rel = os.path.relpath(os.path.join(d, f), self.root).replace(os.sep, "/")
                        lv = self.level(rel) if r == "sb" else cz_level(rel, {})
                        if lv in levels:
                            yield rel, lv

    def definitions(self):
        if self._defs is None:
            self._defs = []
            p = os.path.join(self.root, "data", "czechvoc", "definitions.csv")
            if os.path.isfile(p):
                with open(p, encoding="utf-8", newline="") as f:
                    for r in csv.DictReader(f):
                        if (r.get("valid_from") or "0") <= self.date and (not r.get("valid_to") or r["valid_to"] >= self.date):
                            self._defs.append(r)
        return self._defs


# ----------------------------------------------------------------------------------------------- citations

CIT_TOKEN = re.compile(
    r"\s*(?:(?P<sec>§§?)\s*(?P<secn>\d+[a-z]{0,2})\b"
    r"|(?P<cl>[čČ]l\.|článk[uůy]|článek)\s*(?P<cln>\d+[a-z]?)\b"
    r"|(?:odst\.|odstav(?:ce|ci|cích|ců|ec|cem))\s*(?P<odst>\d+[a-z]?)\b"
    r"|(?:písm\.|písmen(?:e|o|a|em|u)?)\s*(?P<pism>[a-z]{1,2})\)"
    r"|(?:bod(?:u|ů|y|ech|ě|em)?)\s*(?P<bod>\d+[a-z]?)\b(?!\s*/)"
    r"|(?P<conj>,|a|nebo|anebo|až|i)(?=\s)"
    r"|(?P<num>\d+[a-z]?)\b(?![./]\d)"
    r"|(?P<let>[a-z]{1,2})\))")


class Cit:
    __slots__ = ("start", "end", "units", "desig", "raw", "kind", "ranges")

    def __init__(self, start, end, units, desig, raw, kind, ranges):
        self.start, self.end, self.units, self.desig, self.raw, self.kind, self.ranges = start, end, units, desig, raw, kind, ranges


def designation_patterns(aliases):
    alt = "|".join(sorted((re.escape(a) for a in aliases), key=len, reverse=True))
    pats = [("self", r"(?:tohoto|téhož)\s+(?:zákona|zákoníku|řádu|nařízení|vyhlášky|ústavního zákona)\b"),
            ("num", r"(?:ústavního\s+)?(?:zákona|zákoníku|vyhlášky|nařízení\s+vlády|nařízení|zákonného\s+opatření\s+Senátu|"
                    r"vyhl\.|zák\.)\s+č\.\s*(\d+)/(\d{4})\s*(Sb\.(?:\s*m\.\s*s\.)?)"),
            ("eu", r"(?:nařízení|směrnice|rozhodnutí)\s+(?:Evropského\s+parlamentu\s+a\s+Rady|Rady|Komise)\s*"
                   r"(?:\((?:EU|ES|EHS|Euratom)\)\s*)?(?:č\.\s*)?(\d{1,4}/\d{2,4}(?:/(?:EU|ES|EHS))?)")]
    if alt:
        pats.append(("alias", r"(" + alt + r")(?![\w])"))
    # any other act named after the units: a law we cannot tell, so the citation is not resolved
    pats.append(("other", r"(?:zákona|zákoníku|řádu|vyhlášky|nařízení|předpisu|směrnice|Listiny|Ústavy|Úmluvy|smlouvy|dohody|protokolu|kodexu|"
                          r"rozhodnutí|statutu|[a-zá-ž]+(?:ého|ího)\s+(?:zákona|zákoníku|řádu|kodexu|předpisu))\b"))
    return [(k, re.compile(r"\s*,?\s*(?:" + p + r")")) for k, p in pats]


def find_citations(text, desig_pats, bare=True):
    """Runs of '§ 5 odst. 2 písm. a) a b)', 'čl. 11 odst. 1', and (bare=True) 'odstavce 1, 2 nebo 3'."""
    out = []
    starts = r"§|[čČ]l\.|článk|článek" + (r"|odst\.|odstav|písm\.|písmen" if bare else "")
    for m in re.finditer(r"(?<![\w])(?:" + starts + r")", text):
        if out and m.start() < out[-1].end:
            continue
        pos = m.start()
        units = []
        ranges = []
        cur = {"sec": None, "odst": None, "pism": None, "bod": None}
        last = None
        kind = None
        pending_range = False
        end = pos
        conj_ok = False
        for _ in range(40):
            t = CIT_TOKEN.match(text, pos)
            if not t or t.end() == pos:
                break
            g = t.groupdict()
            if g["sec"] or g["cln"]:
                if units and not conj_ok and kind is not None:
                    break
                if kind is None:
                    kind = "§" if g["sec"] else "čl"
                elif kind != ("§" if g["sec"] else "čl"):
                    break
                cur = {"sec": (g["secn"] or g["cln"]).lower(), "odst": None, "pism": None, "bod": None}
                last = "sec"
            elif g["odst"]:
                cur = dict(cur, odst=g["odst"], pism=None, bod=None)
                last = "odst"
                kind = kind or "rel"
            elif g["pism"]:
                cur = dict(cur, pism=g["pism"], bod=None)
                last = "pism"
                kind = kind or "rel"
            elif g["bod"]:
                if last is None:
                    break
                cur = dict(cur, bod=g["bod"])
                last = "bod"
            elif g["conj"]:
                if last is None:
                    break
                if g["conj"] == "až":
                    pending_range = True
                conj_ok = True
                pos = t.end()
                continue
            elif g["num"] or g["let"]:
                if not conj_ok or last is None:
                    break
                if g["num"] and last in ("sec", "odst", "bod"):
                    cur = dict(cur, **{last: g["num"]})
                    if last == "sec":
                        cur.update(odst=None, pism=None, bod=None)
                    elif last == "odst":
                        cur.update(pism=None, bod=None)
                elif g["let"] and last == "pism":
                    cur = dict(cur, pism=g["let"])
                else:
                    break
            if pending_range and units:
                ranges.append((len(units) - 1, len(units)))
                pending_range = False
            conj_ok = False
            units.append(dict(cur))
            pos = t.end()
            end = pos
        if not units:
            continue
        desig = None
        for k, rx in desig_pats:
            d = rx.match(text, end)
            if d:
                desig = (k, d.groups(), d.group(0).strip(" ,"))
                end = d.end()
                break
        out.append(Cit(m.start(), end, units, desig, text[m.start():end], kind, ranges))
    return out


# ----------------------------------------------------------------------------------------------- Czechia: the bill

QO, QC = "„", "“"


def split_quotes(s):
    """Skeleton with «n» in place of each outer „…“ quotation, and the quotations (nested quotes kept)."""
    out, quotes, depth, start = [], [], 0, 0
    for i, ch in enumerate(s):
        if ch == QO:
            depth += 1
            if depth == 1:
                start = i
                continue
        elif ch == QC and depth > 0:
            depth -= 1
            if depth == 0:
                quotes.append(s[start + 1:i])
                out.append(" «%d» " % (len(quotes) - 1))
                continue
        if depth == 0:
            out.append(ch)
    if depth > 0:
        quotes.append(s[start + 1:])
        out.append(" «%d» " % (len(quotes) - 1))
    return squash("".join(out)), quotes


class Point:
    def __init__(self, art, num, lines):
        self.art, self.num, self.lines = art, num, lines
        self.raw = "\n".join(lines)
        self.skeleton, self.quotes = split_quotes(self.raw)

    def label(self):
        a = "%s %s" % (self.art.kind, self.art.label)
        return "%s bod %s" % (a, self.num) if self.num else a


class Article:
    def __init__(self, label, part, kind="Čl."):
        self.label, self.part, self.kind = label, part, kind
        self.title = ""
        self.intro = []
        self.points = []
        self.listed = False
        self.target = None      # path of the act it amends
        self.target_raw = ""
        self.body = []


class Bill:
    def __init__(self, path):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        self.path = path
        self.meta, body = split_front(text)
        lines = []
        for ln in body.splitlines():
            s = ln.strip()
            if re.fullmatch(r"\d{1,3}|\\?[-–]\s*\d{1,4}\s*[-–]", s) or s.startswith("*Návrh / draft"):
                continue
            s = re.sub(r"\s*\\?[-–]\s*\d{1,4}\s*[-–]\s*", " ", s).strip() if re.search(r"\\[-–]\s*\d{1,4}\s*[-–]", s) else s
            if re.match(r"(?i)d\s*ů\s*v\s*o\s*d\s*o\s*v\s*á\s+z\s*p\s*r\s*á\s*v\s*a\b", s):
                break
            if re.match(r"(?i)^platné znění\b", s) and len(s) < 80 and lines:
                break
            s = re.sub(r"^\\(?=\d)", "", s)
            # several points on one extracted line: "…“. 8. V § 10 …" or "… zrušuje. 9. V § 12 …"
            parts = re.split(r"(?:(?<=“\.)|(?<=uje\.)|(?<=ují\.))\s+(?=\\?\d{1,3}\.\s+(?:V|Ve|Za|Na\s+konci|Před|Poznámka|Příloha|Dosavadní|§)\s)", s)
            lines.extend(re.sub(r"^\\(?=\d)", "", x) for x in parts)
        self.lines = lines
        self.head = []
        self.articles = []
        self.parse()

    def parse(self):
        part = None
        art = None
        point = None
        depth = 0
        expect_part_title = expect_art_title = False
        for s in self.lines:
            if depth > 0 and point is not None and point.num and art is not None and art.listed:
                m = re.match(r"^(\d+)\.\s+(?:V|Ve|Za|Na\s+konci|Před|Poznámka|Příloha|Dosavadní|§)\s", s)
                prev = point.lines[-1].rstrip() if point.lines else ""
                if m and int(m[1]) == int(point.num) + 1 and (prev.endswith(QC + ".") or prev.endswith(QC) or prev.endswith(".")):
                    depth = 0            # an unbalanced quotation mark in the extracted text: the next point starts here
            if depth == 0:
                m = re.match(r"^(ČÁST|Část)\s+([A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]+)(?:\s+(.+))?$", s)
                if m:
                    part = {"label": "%s %s" % (m[1], m[2]), "title": m[3] or ""}
                    expect_part_title = not m[3]
                    point = None
                    continue
                m = re.match(r"^Čl(?:ánek|\.)\s*([IVXLC]+|\d+)\s*$", s) or re.match(r"^(?P<sec>§)\s*(\d+[a-z]?)(?:\s+[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ(].*)?$", s)
                if m:
                    rest = ""
                    if m.groupdict().get("sec"):
                        art = Article(m[2], part, "§")
                        title = s[m.end(2):].strip()
                        k = re.search(r"\s(?=\(1\)\s)", title)
                        if k or len(title) > 120:
                            title, rest = (title[:k.start()], title[k.start():].strip()) if k else ("", title)
                    else:
                        art = Article(m[1], part)
                        title = ""
                    self.articles.append(art)
                    point = None
                    expect_part_title = False
                    expect_art_title = not title
                    art.title = title
                    if rest:
                        art.intro.append(rest)
                    continue
                if expect_part_title and s and not s.endswith((".", ":")) and len(s) < 160:
                    part["title"] = s
                    expect_part_title = False
                    continue
                if art is not None and expect_art_title and not art.intro and len(s) < 100 and not s.endswith((".", ":")) \
                        and not re.match(r"^(\d+)\.\s", s):
                    art.title = s
                    expect_art_title = False
                    continue
                expect_art_title = False
                m = re.match(r"^(\d+)\.\s+(.*)$", s)
                if m and art is not None and art.listed:
                    point = Point(art, m[1], [m[2]])
                    art.points.append(point)
                    depth = max(0, s.count(QO) - s.count(QC))
                    continue
            if s:
                if point is not None:
                    point.lines.append(s)
                elif art is not None:
                    (art.body if art.listed else art.intro).append(s)
                    if not art.listed and re.search(r"(?:se\s+mění|mění\s+a\s+doplňuje|se\s+doplňuje)\s+takto:\s*$", " ".join(art.intro)):
                        art.listed = True
                else:
                    self.head.append(s)
            depth = max(0, depth + s.count(QO) - s.count(QC))
            if depth and s.endswith(QC + "."):
                depth = 0        # „…“. ends an instruction even when the extracted quotation marks do not pair
        for a in self.articles:
            for p in a.points:
                p.raw = "\n".join(p.lines)
                p.skeleton, p.quotes = split_quotes(p.raw)
            if not a.listed and a.intro:
                p = Point(a, None, a.intro)
                a.single = p
            else:
                a.single = None

    def label(self):
        tisk = self.meta.get("tisk")
        return ("Sněmovní tisk %s" % tisk) if tisk else os.path.basename(self.path)


# ----------------------------------------------------------------------------------------------- instructions

OBJ = r"(?:slov[oa]|text|čísl(?:o|a|ice)|znak[y]?|písmen[oa]|vět[ayu]|zkratk[ayu]|údaj[e]?|částk[ayu]|označení|odkaz[y]?|čárk[ayu]|tečk[ayu])"
OBJI = r"(?:slov(?:em|y)|text(?:em)?|čísl(?:em|y|icí|icemi)|znak(?:em|y)|písmen(?:em|y)|vět(?:ou|ami)|zkratk(?:ou|ami)|údaj(?:em|i)|částk(?:ou|ami)|označením|odkaz(?:em|y)|čárk(?:ou|ami)|tečk(?:ou|ami))"
Q = r"«(\d+)»"
UNITW = r"(?:odstav(?:ec|ce|cem)|písmen(?:o|a|em)|bod(?:y|em)?|§§?|poznámk(?:a|y) pod čarou(?: č\.)?)"
LAB = r"(?:\d+[a-z]{0,2}|[a-z]{1,2}\))"
LABS = LAB + r"(?:\s*(?:,|a|až)\s*" + LAB + r")*"
ORD = {"první": 1, "druhá": 2, "druhou": 2, "třetí": 3, "čtvrtá": 4, "čtvrtou": 4, "pátá": 5, "pátou": 5, "šestá": 6, "šestou": 6, "poslední": -1}
ORDW = "|".join(ORD)
OPS = [
    ("label_text", re.compile(r"[Dd]osavadní\s+text\s+(?:se\s+)?označuje\s+jako\s+(?P<w>odstavec|písmeno|bod)\s*(?P<new>\d+|[a-z]\))")),
    ("sentence", re.compile(r"(?:\bse\s+)?\bvět[au]\s+(?P<n>" + ORDW + r")\s+(?:se\s+)?(?P<v>zrušuje|nahrazuje\s+větou\s+«(\d+)»|zní\s*:?\s*«(\d+)»)")),
    ("sentence", re.compile(r"\bza\s+větu\s+(?P<n>" + ORDW + r")\s+(?:se\s+)?(?P<v>vkládá)\s+(?:nová\s+)?věta\s+«(\d+)»")),
    ("punct", re.compile(r"(?P<old>tečka|čárka|středník)\s+(?:se\s+)?nahrazuj(?:e|í)\s+(?:(?P<pn>čárkou|tečkou|středníkem)|" + OBJI + r"\s+«(\d+)»)")),
    ("replace", re.compile(OBJ + r"\s+" + Q + r"\s+(?:se\s+)?nahrazuj(?:e|í)\s+(?P<pn>čárkou|tečkou|středníkem)")),
    ("prepend", re.compile(r"na\s+začát(?:ek|ku)\s+[^«]{0,50}?\s*(?:se\s+)?vklád(?:á|ají)\s+(?:" + OBJ + r"\s+)?«(\d+)»")),
    ("replace", re.compile(OBJ + r"\s+" + Q + r"\s+(?:se\s+)?nahrazuj(?:e|í)\s+(?:" + OBJI + r"\s+)?" + Q)),
    ("replace", re.compile(r"(?:,|\ba)\s+" + OBJ + r"\s+" + Q + r"\s+" + OBJI + r"\s+" + Q)),
    ("delete", re.compile(OBJ + r"\s+" + Q + r"(?:\s*,?\s*(?:a|,)\s*" + Q + r")?\s+(?:se\s+)?(?:zrušuj(?:e|í)|vypouštěj?í|vypouští)")),
    ("delete", re.compile(r"(?:zrušuj(?:e|í)|vypouští)\s+(?:se\s+)?" + OBJ + r"\s+" + Q)),
    ("after", re.compile(r"\bza\s+" + OBJ + r"\s+" + Q + r"\s+(?:se\s+)?vklád(?:á|ají)\s+(?:nov[áéý]\s+)?(?:" + OBJ + r"\s+)?" + Q)),
    ("before", re.compile(r"\bpřed\s+" + OBJ + r"\s+" + Q + r"\s+(?:se\s+)?vklád(?:á|ají)\s+(?:nov[áéý]\s+)?(?:" + OBJ + r"\s+)?" + Q)),
    ("renumber", re.compile(r"[Dd]osavadní\s+(?P<w>" + UNITW + r")\s*(?P<old>" + LABS + r")\s+se\s+označuj(?:e|í)\s+jako\s+"
                            + UNITW + r"\s*(?P<new>" + LABS + r")")),
    ("unit_insert", re.compile(r"\b(?:[Zz]a|[Pp]řed)\s+(?P<aw>" + UNITW + r")\s*(?P<anchor>" + LAB + r")\s+(?:se\s+)?vklád(?:á|ají)\s+"
                               r"(?:nov(?:ý|á|é|ého)\s+)?(?P<w>" + UNITW + r")\s*(?P<new>" + LABS + r")")),
    ("unit_append", re.compile(r"(?:se\s+)?(?:na\s+konci\s+)?(?:doplňuj(?:e|í)|vklád(?:á|ají))\s+(?:se\s+)?(?:nov(?:ý|á|é)\s+)?(?P<w>(?:odstav(?:ec|ce)|písmen(?:o|a)|bod(?:y)?|§§?))\s*(?P<new>" + LABS + r")(?=\s*[,:]|\s+kter|\s+zn)")),
    ("append", re.compile(r"(?:na\s+konci\s+[^«]{0,60}?\s*)?(?:se\s+)?doplňuj(?:e|í)\s+(?:nov[áéý]\s+)?(?:" + OBJ + r"|vět[ay])\s+" + Q)),
    ("unit_repeal", re.compile(r"\bse\s+(?P<w>" + UNITW + r")\s*(?P<lab>" + LABS + r")\s+(?:včetně\s+nadpisu\s+)?zrušuj(?:e|í)")),
    ("unit_repeal", re.compile(r"(?P<w>" + UNITW + r")\s*(?P<lab>" + LABS + r")?\s+se\s+(?:včetně\s+nadpis[uů]\s+)?zrušuj(?:e|í)")),
    ("unit_replace", re.compile(r"(?:(?P<w>" + UNITW + r")\s*(?P<lab>" + LAB + r")?\s+)?(?:včetně\s+nadpis[uů](?:\s+a\s+poznámk\w+\s+pod\s+čarou[^:]{0,20})?\s+)?zn(?:í|ějí)\s*:?\s*" + Q)),
]

LOC_SEC = re.compile(r"(?:§\s*(?P<sec>\d+[a-z]{0,2})|[čČ]l\.\s*(?P<cl>\d+[a-z]?|[IVXLC]+))"
                     r"(?:\s+(?:odst\.\s*|odstavci\s+|odstavec\s+)(?P<odst>\d+[a-z]?))?"
                     r"(?:\s+(?:písm\.\s*|písmenu\s+|písmeno\s+)(?P<pism>[a-z]{1,2})\))?"
                     r"(?:\s+(?:bodu|bodě|bod)\s+(?P<bod>\d+[a-z]?))?")


def unit_word(w):
    w = w.lower()
    if w.startswith("odstav"):
        return "odst"
    if w.startswith("písmen"):
        return "pism"
    if w.startswith("bod"):
        return "bod"
    if w.startswith("§"):
        return "sec"
    return "foot"


class Op:
    def __init__(self, kind, point, locs, **kw):
        self.kind, self.point, self.locs = kind, point, locs
        self.__dict__.update(kw)


def parse_locations(prefix):
    """'V § 253 odst. 2 písm. c) a v § 274 odst. 2 písm. c)' -> [(kind, sec, path, qualifier)]."""
    locs = []
    qual = None
    if re.search(r"(?i)úvodní\s+části\s+ustanovení", prefix):
        qual = "intro"
    elif re.search(r"(?i)\bnadpis", prefix):
        qual = "heading"
    for m in LOC_SEC.finditer(prefix):
        kind = "§" if m["sec"] else "čl"
        num = (m["sec"] or m["cl"]).lower()
        if kind == "čl" and roman(num.upper()):
            num = str(roman(num.upper()))
        path = tuple(x for x in (m["odst"] or "", m["pism"] or "", m["bod"] or ""))
        while path and not path[-1]:
            path = path[:-1]
        locs.append((kind, num, path, qual))
    m = re.search(r"(?:v\s+)?odstavci\s+(\d+[a-z]?)(?!\s*písm)", prefix)
    if locs and m and not re.search(r"odst\.|odstavci\s+\d", prefix[:m.start()]) and len(locs[-1][2]) == 0:
        k, n, p, q = locs[-1]
        locs[-1] = (k, n, (m[1],), q)
    return locs


PUNCT = {"tečka": ".", "tečkou": ".", "čárka": ",", "čárkou": ",", "středník": ";", "středníkem": ";"}


def sub_location(ctx):
    """'na konci odstavce 2' / 'na konci písmene e)' / 'na začátek písmene c)' / 'v odstavci 3' inside an instruction."""
    m = None
    for m in re.finditer(r"(?:na\s+konci|na\s+začát(?:ek|ku)|v)\s+(?:textu\s+)?(?:(?:úvodní\s+části\s+)?odstavc[ei]\s+(?P<o>\d+[a-z]?)|písmen[eu]\s+(?P<p>[a-z]{1,2})\)|bod[ue]\s+(?P<b>\d+[a-z]?))", ctx):
        pass
    if not m:
        return None
    return {"odst": m["o"], "pism": m["p"], "bod": m["b"]}


def refine(loc, sub):
    kind, num, path, qual = loc
    path = list(path) + [""] * (3 - len(path))
    if sub.get("odst"):
        path = [sub["odst"], "", ""]
    if sub.get("pism"):
        path = [path[0], sub["pism"], ""]
    if sub.get("bod"):
        path = [path[0], path[1], sub["bod"]]
    while path and not path[-1]:
        path.pop()
    return (kind, num, tuple(path), qual)


def sentences(text):
    t = re.sub(r"^(?:\(\d+[a-z]?\)|[a-z]{1,2}\)|\d+\.)\s*", "", squash(text))
    parts = re.split(r"(?<!\bč\.)(?<!odst\.)(?<!písm\.)(?<!\btj\.)(?<!např\.)(?<!resp\.)(?<!\bčl\.)(?<=\.)\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ])", t)
    return [x for x in parts if x.strip()]


def parse_point(point, default_act):
    """The operations one instruction makes, or [] if the reader does not understand it."""
    sk = point.skeleton
    act = default_act
    m = re.search(r"(?:zákona|zákonu|zákoníku|nařízení\s+vlády|vyhlášky|vyhlášce|ústavního\s+zákona)\s+č\.\s*(\d+)/(\d{4})\s*Sb\.", sk)
    pre_end = re.search(r"\s(?:se|zní|znějí)\s|\szn(?:í|ějí):", " " + sk + " ")
    prefix = sk[: pre_end.start()] if pre_end else sk
    if m and m.start() < len(prefix):
        act = ("num", m[1], m[2])
        prefix = prefix[: m.start()]
    if re.search(r"[čČ]l\.\s*[IVXLC]+\s+bod", prefix):
        return []        # an amendment of an amending act's article: not read
    locs = parse_locations(prefix)
    if not locs:
        lm = re.match(r"^(?:Na\s+konci\s+)?(§\s*\d+[a-z]{0,2})", sk)
        if lm:
            locs = parse_locations(lm[1])
    ops = []
    taken = []
    for kind, rx in OPS:
        for m in rx.finditer(sk):
            if any(a < m.end() and m.start() < b for a, b in taken):
                continue
            g = m.groupdict()
            q = [int(x) for x in m.groups() if x is not None and re.fullmatch(r"\d+", x) and "«%s»" % x in m.group(0)]
            sub = sub_location(sk[max(0, m.start() - 70):m.end()])
            olocs = [refine(l, sub) for l in locs] if sub else locs
            if kind == "replace" and g.get("pn"):
                ops.append(Op(kind, point, olocs, old=point.quotes[q[0]], new=PUNCT[g["pn"]], act=act, everywhere=False))
                taken.append((m.start(), m.end()))
                continue
            if kind == "punct":
                new = PUNCT[g["pn"]] if g.get("pn") else (point.quotes[q[-1]] if q else "")
                ops.append(Op(kind, point, olocs, old=PUNCT[g["old"]], new=new, act=act))
                taken.append((m.start(), m.end()))
                continue
            if kind == "prepend":
                ops.append(Op(kind, point, olocs, old="", new=point.quotes[q[-1]], act=act))
                taken.append((m.start(), m.end()))
                continue
            if kind == "sentence":
                v = g["v"]
                ops.append(Op(kind, point, olocs, n=ORD[g["n"]], how=("delete" if v.startswith("zruš") else "after" if v.startswith("vklád") else "replace"),
                              new=point.quotes[q[-1]] if q else "", act=act))
                taken.append((m.start(), m.end()))
                continue
            if kind == "label_text":
                ops.append(Op(kind, point, olocs, unit=unit_word(g["w"]), new=expand(g["new"]), act=act))
                taken.append((m.start(), m.end()))
                continue
            olocs_text = olocs
            if kind in ("replace", "after", "before"):
                if len(q) < 2:
                    continue
                ops.append(Op(kind, point, olocs, old=point.quotes[q[0]], new=point.quotes[q[1]], act=act,
                              everywhere="v celém textu" in sk))
            elif kind == "delete":
                for qi in q:
                    ops.append(Op(kind, point, olocs, old=point.quotes[qi], new="", act=act, everywhere="v celém textu" in sk))
            elif kind == "append":
                ops.append(Op(kind, point, olocs, old="", new=point.quotes[q[-1]], act=act))
            elif kind == "renumber":
                ops.append(Op(kind, point, olocs, unit=unit_word(g["w"]), old=expand(g["old"]), new=expand(g["new"]), act=act))
            elif kind == "unit_insert":
                ops.append(Op(kind, point, olocs, unit=unit_word(g["w"]), anchor_unit=unit_word(g["aw"]),
                              anchor=expand(g["anchor"])[0] if expand(g["anchor"]) else None, new=expand(g["new"]),
                              text=point.quotes[0] if point.quotes else "", act=act,
                              before=bool(re.match(r"[Pp]řed", m.group(0)))))
            elif kind == "unit_append":
                ops.append(Op(kind, point, olocs, unit=unit_word(g["w"]), new=expand(g["new"]),
                              text=point.quotes[0] if point.quotes else "", act=act))
            elif kind == "unit_repeal":
                if "«" in m.group(0):
                    continue
                labs = expand(g["lab"] or "")
                ops.append(Op(kind, point, olocs, unit=unit_word(g["w"]), labels=labs, act=act))
            elif kind == "unit_replace":
                # "…, které zní:" / "který včetně poznámky pod čarou č. 19 zní:" belong to an insertion, not a replacement
                if re.search(r"kter(?:ý|á|é)\b", sk[max(0, m.start() - 60):m.end()]):
                    continue
                w = unit_word(g["w"]) if g.get("w") else None
                if w == "foot":
                    continue
                lab = expand(g["lab"])[0] if g.get("lab") and expand(g["lab"]) else None
                ops.append(Op(kind, point, olocs, unit=w, label=lab, text=point.quotes[q[-1]] if q else "", act=act,
                              heading="nadpis" in m.group(0)))
            taken.append((m.start(), m.end()))
    return ops


# ----------------------------------------------------------------------------------------------- findings

class Findings:
    def __init__(self):
        self.items = []
        self.not_checked = []
        self.notes = []

    def add(self, check, kind, severity, explanation, **kw):
        f = {"check": check, "kind": kind, "severity": severity, "explanation": explanation}
        f.update({k: v for k, v in kw.items() if v not in (None, "", [])})
        f["id"] = hashlib.sha1(json.dumps([check, kind, kw.get("bill_point"), kw.get("provision"), kw.get("quote"),
                                           kw.get("law_quote"), kw.get("other_print"), kw.get("court_level")], ensure_ascii=False).encode()).hexdigest()[:12]
        if not any(x["id"] == f["id"] for x in self.items):
            self.items.append(f)

    def skip(self, what, why):
        self.not_checked.append({"what": what, "why": why})


def new_words(x):
    """The words a change brings in: the whole new unit, or the new words within the unit they stand in."""
    act, text, point, sk, sn, path, span = x
    return text[span[0]:span[1]] if span else text


def path_label(path):
    names = ("odst.", "písm.", "bod")
    out = []
    for i, x in enumerate(path or ()):
        if x:
            out.append("%s %s%s" % (names[i] if i < 3 else "", x, ")" if i == 1 else ""))
    return " ".join(out)


def unwrap(lines):
    """Join the lines a PDF wrapped, keeping unit labels, section labels and short headings on their own lines."""
    out = []
    for s in (x.strip() for x in lines):
        if not s:
            continue
        label = PARA_RE.match(s) or LETTER_RE.match(s) or POINT_RE.match(s) or re.match(r"^(§|Čl\.)\s*\S+\s*$", s)
        if out and not label and not re.match(r"^(§|Čl\.)\s*\S+\s*$", out[-1]) and not (len(out) >= 2 and re.match(r"^(§|Čl\.)\s*\S+\s*$", out[-2]) and not out[-1].endswith((".", ",", ":"))):
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    return out


def prov_label(act_path, sec_kind, sec_num, path, law):
    parts = []
    if sec_num is not None:
        parts.append(("§ " if sec_kind == "§" else "čl. ") + sec_num)
    names = ("odst.", "písm.", "bod")
    for i, x in enumerate(path or ()):
        if x:
            parts.append("%s %s%s" % (names[i] if i < 3 else "", x, ")" if i == 1 else ""))
    meta = law.meta(act_path) if law else {}
    cit = meta.get("citace") or act_path
    return "%s %s" % (" ".join(parts), cit) if parts else cit


# ----------------------------------------------------------------------------------------------- the linter

class Linter:
    def __init__(self, args, law, bill, out):
        self.args, self.law, self.bill, self.f = args, law, bill, out
        self.date = args.date
        self.model = {}            # act path -> {key: Section} as the bill would leave it
        self.renumbered = []       # (act, sec_kind, sec_num, unit, {old: new})
        self.repealed = []         # (act, sec_kind, sec_num, unit, [labels])
        self.changed = []          # (act, sec_kind, sec_num, path, point label)
        self.inserted = []         # (act, text, point, sec_kind, sec_num, path)
        self.read = 0
        self.total = 0
        self.unread = []
        self.bill_url = bill.meta.get("zdroj", "")
        self.timing = {}
        self.court_hits = {}
        self.out_of_scope = 0
        self.renumber_points = {}
        self.results = []          # one row per instruction: what was read and whether it matched
        self.unrecorded = {}       # act -> amending acts the bill lists that are not in our record
        self.removed_words = {}    # act -> words the bill strikes or replaces
        self.pending_changes = {}  # (act, sec_kind, sec_num) -> [pending bills that change it and this bill changes]
        self.pending_all = {}      # (act, sec_kind, sec_num) -> prints of pending bills that change it
        self.unread_acts = set()   # acts with instructions the reader did not understand

    # -- helpers
    def emit(self, check, kind, sev, why, point=None, act=None, sk="§", sn=None, path=(), quote=None, law_quote=None,
             bill_point=None, bill_quote=None, provision=None, official_url=None, **kw):
        if act and check in ("amendment", "references", "terms") and self.law.held(act) and self.law.level(act) not in self.args.levels_set:
            self.out_of_scope += 1
            return
        self.f.add(check, kind, sev, why,
                   bill_point=point.label() if point else bill_point,
                   bill_quote=short(point.raw, 400) if point else bill_quote,
                   bill_url=self.bill_url or None,
                   provision=provision or (prov_label(act, sk, sn, path, self.law) if act else None),
                   quote=quote, law_quote=short(law_quote, 300) if law_quote else None,
                   official_url=official_url or (self.law.url(act) if act else None),
                   act_path=act, section=(("§ " if sk == "§" else "čl. ") + sn) if (act and sn) else None, **kw)

    def resolve_act(self, ref, default):
        if ref is None:
            return default
        if isinstance(ref, tuple) and ref[0] == "num":
            return self.law.act_path(ref[1], ref[2])
        return ref

    def section_model(self, act):
        if act not in self.model:
            a = self.law.act(act)
            if a is None:
                return None
            import copy
            self.model[act] = {"order": list(a.order), "sec": copy.deepcopy(a.sections), "act": a}
        return self.model[act]

    def in_scope(self, act):
        lv = self.law.level(act) if self.law.held(act) else None
        return lv in self.args.levels_set, lv

    # -- the bill's articles
    def run(self):
        t0 = time.time()
        for art in self.bill.articles:
            intro = squash(" ".join(art.intro))
            m = re.search(r"(?:Zákon|Ústavní\s+zákon|Nařízení\s+vlády|Vyhláška|Zákonné\s+opatření\s+Senátu)\s+č\.\s*(\d+)/(\d{4})\s*Sb\.(?:,\s*([^,]+?))?(?:,|\s+se\s+mění)", intro)
            if art.listed and m:
                art.target = self.law.act_path(m[1], m[2])
                art.target_raw = m.group(0)
                self.check_title(art, m)
                self.check_amended_list(art, intro)
            elif not art.listed and art.single is not None:
                ops = parse_point(art.single, None)
                if ops and any(o.act for o in ops) and re.match(r"^(?:V|Ve|Za|Před|Na\s+konci)\s", art.single.skeleton) and "«" in art.single.skeleton:
                    art.points = [art.single]
                    art.single.num = None
                    mm = re.search(r"(?:zákona|zákonu|zákoníku|nařízení\s+vlády|vyhlášky|vyhlášce)\s+č\.\s*(\d+)/(\d{4})\s*Sb\.(?:,\s*([^,]+?))?,", art.single.skeleton)
                    if mm:
                        art.target = self.law.act_path(mm[1], mm[2])
                        self.check_title(art, mm, genitive_form=True)
                        self.check_amended_list(art, art.single.skeleton)
        self.slips()
        self.timing["slips"] = round(time.time() - t0, 2)
        t0 = time.time()
        for art in self.bill.articles:
            if art.target:
                ok, lv = self.in_scope(art.target)
                if not self.law.held(art.target):
                    self.f.skip("%s %s" % (art.kind, art.label), "the act it amends (%s) is not in the record on the date" % art.target)
                    self.emit("references", "actNotHeld", "lead", "The bill amends an act that is not in our record of the law in force (repealed, not yet published or not held).",
                              point=art.points[0] if art.points else None, provision=art.target_raw)
                    continue
                if not ok:
                    self.f.skip("%s %s: amendment, reference and term findings" % (art.kind, art.label),
                                "the act it amends is at level '%s', outside --scope/--levels; its changes still feed the higher-law and court checks" % lv)
                for p in art.points:
                    self.total += 1
                    ops = parse_point(p, None)
                    if not ops:
                        self.unread.append(p)
                        self.unread_acts.add(art.target)
                        self.results.append({"point": p.label(), "act": art.target, "operations": [], "result": "not read"})
                        continue
                    self.read += 1
                    before = len(self.f.items)
                    unread_before = len(self.unread)
                    for op in ops:
                        self.apply(op, self.resolve_act(op.act, art.target))
                    bad = [x["kind"] for x in self.f.items[before:] if x["check"] == "amendment" and x["severity"] == "error"]
                    res = "not read" if len(self.unread) > unread_before else ("mismatch: " + ", ".join(bad) if bad else "matches the text")
                    if not ok and res != "not read":
                        res = "read; not checked against the text (level '%s' is outside the scope)" % lv
                    self.results.append({"point": p.label(), "act": art.target, "operations": [o.kind for o in ops], "result": res})
        self.timing["amendments"] = round(time.time() - t0, 2)
        t0 = time.time()
        if self.args.fast:
            self.f.skip("collisions with other pending bills", "--fast")
        else:
            self.pending_bills()
        self.timing["pending_bills"] = round(time.time() - t0, 2)
        t0 = time.time()
        self.references()
        if self.args.fast:
            self.f.skip("references elsewhere in the law to units the bill renumbers or repeals", "--fast")
        else:
            self.consequential()
        self.timing["references"] = round(time.time() - t0, 2)
        t0 = time.time()
        if self.args.fast:
            self.f.skip("defined terms", "--fast")
        else:
            self.terms()
        self.timing["terms"] = round(time.time() - t0, 2)
        t0 = time.time()
        if self.args.with_international:
            self.international()
        else:
            self.f.skip("international law", "--without-international")
        self.commencement()
        self.timing["higher_law"] = round(time.time() - t0, 2)
        t0 = time.time()
        if self.args.with_courts:
            self.courts()
        else:
            self.f.skip("court decisions", "--without-courts")
        self.timing["courts"] = round(time.time() - t0, 2)
        for p in self.unread:
            self.emit("amendment", "instructionNotRead", "note",
                      "The reader does not understand this instruction, so it was not checked.", point=p)
        self.attribute_to_pending()
        self.collapse_dangling()

    def collapse_dangling(self, limit=8):
        """Many citations in one point that do not resolve in the amended act most likely cite another act whose
        name is not next to them (a new act the bill makes, or one named earlier): one lead instead of many errors."""
        by = {}
        for fd in self.f.items:
            if fd["kind"] == "danglingRef":
                by.setdefault((fd.get("bill_point"), fd.get("act_path")), []).append(fd)
        drop = set()
        for (pl, act), fs in by.items():
            if len(fs) > limit:
                drop |= {id(x) for x in fs}
                first = fs[0]
                self.f.items.append({"check": "references", "kind": "manyUnresolvedCitations", "severity": "lead",
                                     "explanation": "%d citations in this point do not resolve in %s as the bill leaves it, for example %s. So many usually means they cite another act whose name is not next to them (a new act this bill makes, or one named earlier in the sentence); check them by hand." % (
                                         len(fs), self.law.meta(act).get("citace", act) if act else "the act", "; ".join(sorted({x.get("quote", "") for x in fs})[:5])),
                                     "bill_point": pl, "bill_quote": first.get("bill_quote"), "bill_url": first.get("bill_url"),
                                     "provision": self.law.meta(act).get("citace", act) if act else None, "official_url": first.get("official_url"),
                                     "act_path": act, "count": len(fs), "id": hashlib.sha1(("many" + str(pl) + str(act)).encode()).hexdigest()[:12]})
        if drop:
            self.f.items = [x for x in self.f.items if id(x) not in drop]

    # -- slips
    def slips(self):
        arts = self.bill.articles
        # article numbering
        nums = [(roman(a.label) or (int(a.label) if a.label.isdigit() else None)) if a.kind == "Čl." else None for a in arts]
        for i in range(1, len(nums)):
            if nums[i] is not None and nums[i - 1] is not None and nums[i] != nums[i - 1] + 1:
                self.emit("slips", "articleNumbering", "error", "Articles are not numbered in sequence: Čl. %s follows Čl. %s." % (arts[i].label, arts[i - 1].label),
                          bill_point="Čl. %s" % arts[i].label, bill_quote="Čl. %s" % arts[i].label)
        secs = [int(re.match(r"\d+", a.label)[0]) for a in arts if a.kind == "§" and re.match(r"\d+", a.label)]
        for x, y in zip(secs, secs[1:]):
            if y != x + 1 and y != x:
                self.emit("slips", "sectionNumbering", "lead", "The bill's own sections are not numbered in sequence in the text extracted from the official PDF: § %d follows § %d. Check the PDF: a heading the reader missed looks the same." % (y, x),
                          bill_point="§ %d" % y, bill_quote="§ %d" % y)
        ords = "PRVNÍ DRUHÁ TŘETÍ ČTVRTÁ PÁTÁ ŠESTÁ SEDMÁ OSMÁ DEVÁTÁ DESÁTÁ".split()
        parts = []
        for a in arts:
            if a.part and (not parts or parts[-1] is not a.part):
                parts.append(a.part)
        for i, p in enumerate(parts):
            w = p["label"].split()[-1].upper()
            if w in ords and ords.index(w) != i:
                self.emit("slips", "partNumbering", "error", "Parts are not numbered in sequence: %s is part %d of the bill." % (p["label"], i + 1),
                          bill_point=p["label"], bill_quote=p["label"])
        for a in arts:
            for i, p in enumerate(a.points):
                if p.num and str(i + 1) != p.num:
                    self.emit("slips", "pointNumbering", "lead", "Points of %s %s are not numbered in sequence in the text extracted from the official PDF: point %s is the %d. point. Check the PDF: a line lost in extraction looks the same." % (a.kind, a.label, p.num, i + 1), point=p)
                    break
            for p in a.points + ([a.single] if a.single and not a.points else []):
                if p.raw.count(QO) != p.raw.count(QC):
                    self.emit("slips", "unbalancedQuotes", "error", "Opening and closing quotation marks do not pair up (%d „ against %d “)." % (p.raw.count(QO), p.raw.count(QC)), point=p)
                for q in p.quotes:
                    self.inserted_slips(p, q)
        for a in arts:
            texts = [squash(" ".join(a.body))] if a.body else []
            if a.single is not None and not a.points:
                texts.append(a.single.raw)
            for t in texts:
                self.penalties(None, t, "%s %s" % (a.kind, a.label))
                self.doubled(None, t, "%s %s" % (a.kind, a.label))
        self.modules()

    def inserted_slips(self, p, q):
        self.penalties(p, q)
        self.doubled(p, q)
        lines = unwrap(q.splitlines())
        seqs, cur = [], []
        for s in lines:
            if re.match(r"^(§|Čl\.)\s*\d", s):
                seqs.append(cur)
                cur = []
            elif PARA_RE.match(s):
                cur.append(PARA_RE.match(s)[1])
        seqs.append(cur)
        pairs = [(a, b) for sq in seqs for a, b in zip(sq, sq[1:])]
        for a, b in pairs:
            if next_label(a) != b and label_order(b) <= label_order(a):
                self.emit("slips", "paragraphNumbering", "error", "Inserted paragraphs are not numbered in sequence: (%s) follows (%s)." % (b, a), point=p, quote="(%s)" % b)
        groups, cur = [], []
        for s in lines:
            if PARA_RE.match(s) or re.match(r"^(§|Čl\.)\s*\d", s):
                if cur:
                    groups.append(cur)
                cur = []
            m = LETTER_RE.match(s)
            if m:
                cur.append(m[1])
        if cur:
            groups.append(cur)
        for g in groups:
            for a, b in zip(g, g[1:]):
                if next_label(a) != b and b != "a":
                    self.emit("slips", "letterNumbering", "error", "Inserted letters are not in sequence: %s) follows %s)." % (b, a), point=p, quote="%s)" % b)

    NUMW = {"jeden": 1, "jednoho": 1, "dva": 2, "dvě": 2, "tři": 3, "čtyři": 4, "pět": 5, "šest": 6, "sedm": 7, "osm": 8,
            "devět": 9, "deset": 10, "jedenáct": 11, "dvanáct": 12, "patnáct": 15, "dvacet": 20, "dvaceti": 20, "třicet": 30}

    def penalties(self, p, t, where=None):
        rx = re.compile(r"\bna\s+(\w+)\s+(rok|roky|léta|let|měsíc|měsíce|měsíců|dny|dnů|den)\s+až\s+(?:na\s+)?(\w+)\s+(rok|roky|léta|let|měsíc|měsíce|měsíců|dny|dnů|den)\b")
        mult = {"r": 12, "l": 12, "m": 1, "d": 1 / 30}
        for m in rx.finditer(squash(t)):
            a = self.NUMW.get(m[1].lower()) or (int(m[1]) if m[1].isdigit() else None)
            b = self.NUMW.get(m[3].lower()) or (int(m[3]) if m[3].isdigit() else None)
            if a is None or b is None:
                continue
            if a * mult[m[2][0]] >= b * mult[m[4][0]]:
                self.emit("slips", "penaltyRange", "error", "The lower bound of a penalty range is not below its upper bound.",
                          point=p, quote=m.group(0), bill_point=where if p is None else None, bill_quote=short(t) if p is None else None)

    def doubled(self, p, t, where=None):
        for m in re.finditer(r"(?<![\w])(\w{1,12})\s+\1(?![\w])", squash(t)):
            w = m[1].lower()
            if w.isdigit() or w in ("tak",):
                continue
            self.emit("slips", "doubledWord", "error", "A word is repeated.", point=p, quote=m.group(0),
                      bill_point=where if p is None else None, bill_quote=short(t) if p is None else None)

    def modules(self):
        mods = []
        path = os.path.join(REPO, "pipeline", "checks", "modules")
        sys.path.insert(0, path)
        for name in ("text", "logic", "refs", "cross"):
            try:
                mod = __import__(name)
                if not hasattr(mod, "scan") or not hasattr(mod, "CHECKS"):
                    raise ImportError("no scan()")
                mods.append((name, mod))
            except Exception as e:  # missing data files are held separately; say so and go on
                why = ("its data file %s is held separately" % os.path.basename(getattr(e, "filename", "") or "")) if isinstance(e, OSError) else short(str(e), 120)
                self.f.skip("detector module pipeline/checks/modules/%s.py" % name, "not loaded: %s" % why)
        sys.path.pop(0)
        self.module_names = [n for n, _ in mods]
        lang = "cs"
        for art in self.bill.articles:
            chunks = [(p.label(), p.raw) for p in art.points]
            if art.body:
                chunks.append(("%s %s" % (art.kind, art.label), "\n".join(art.body)))
            if art.single is not None and not art.points:
                chunks.append(("%s %s" % (art.kind, art.label), art.single.raw))
            for where, t in chunks:
                if not t.strip():
                    continue
                for name, mod in mods:
                    active = {k for k, c in mod.CHECKS.items() if lang in c.get("langs", []) and re.search(c["gate"], t)}
                    if not active:
                        continue
                    try:
                        for k, s, e, score, why in mod.scan(t, lang, "bill", where, self.bill.label(), cc="cz", title=self.bill.label(), enabled=active):
                            self.emit("slips", "module:%s:%s" % (name, k), "error" if score >= 90 else "lead",
                                      "%s (%s, detector pipeline/checks/modules/%s.py, confidence %s): %s" % (mod.CHECKS[k]["name"], k, name, score, why),
                                      bill_point=where, bill_quote=short(t, 300), quote=t[s:e])
                    except Exception as ex:
                        self.f.skip("pipeline/checks/modules/%s.py on %s" % (name, where), "error: %s" % short(str(ex), 100))

    def check_title(self, art, m, genitive_form=False):
        path = self.law.act_path(m[1], m[2])
        if not self.law.held(path):
            return
        held = self.law.meta(path).get("nazev", "")
        given = (m[3] or "").strip()
        if not given or re.search(r"č\.\s*[\d.…]+/\d{4}", given) or given.startswith(("ve znění", "ve zněn")):
            return
        h = fold(held).lower()
        g = fold(given).lower()
        h_short = re.sub(r"^(?:zákon|ústavní zákon|nařízení vlády|vyhláška)\s+", "", h)
        if g not in h and h_short not in g and not g.startswith(h_short[:20]):
            self.emit("slips", "actTitle", "error",
                      "The bill names act %s/%s Sb. as '%s'; the act we hold with that number is '%s'." % (m[1], m[2], given, held),
                      point=art.points[0] if art.points else None, act=path, sn=None, quote=m.group(0), law_quote=held)

    def check_amended_list(self, art, intro):
        lst = re.search(r"ve\s+znění\s+(.*?)(?:,\s*se\s+mění|,\s*se\s+(?:za|v|na)\b|$)", intro)
        if not lst or not art.target:
            return
        listed = set(re.findall(r"(?:č\.\s*)(\d+|\.\.\.|…)/(\d{4})\s*Sb\.", lst.group(1)))
        rec_year = (self.law.corpus.get("record_to") or self.date)[:4]
        for n, y in listed:      # a placeholder ("…/2026"), or an act of the record's last year we do not hold
            if not n.isdigit() or (y >= rec_year and not self.law.held(self.law.act_path(n, y))):
                self.unrecorded.setdefault(art.target, []).append("%s/%s Sb." % (n, y))
        authors = self.law.amending_acts(art.target)
        if authors is None:
            self.f.skip("%s %s: list of amending acts ('ve znění')" % (art.kind, art.label),
                        "needs the law repository's history; the clone is shallow")
            return
        made = set()
        for a in authors:
            mm = re.search(r"č\.\s*(\d+)/(\d{4})\s*Sb\.", a)
            if mm:
                made.add((mm[1], mm[2]))
        first = self.law.meta(art.target).get("citace", "")
        own = re.match(r"(\d+)/(\d{4})", first)
        made.discard((own[1], own[2]) if own else None)
        missing = sorted(made - listed, key=lambda x: (x[1], int(x[0])))
        extra = sorted({x for x in listed if x[0] != "..."} - made, key=lambda x: (x[1], int(x[0])))
        for n, y in missing:
            self.emit("slips", "amendingActMissing", "lead",
                      "Our record credits a change of this act to %s/%s Sb., which the bill's list of amending acts does not name." % (n, y),
                      point=art.points[0] if art.points else None, act=art.target, sn=None, quote="ve znění …")
        for n, y in extra:
            self.emit("slips", "amendingActUnknown", "lead",
                      "The bill lists %s/%s Sb. as an amending act; our record credits no change of this act to it (changes we credit to the publisher are not named)." % (n, y),
                      point=art.points[0] if art.points else None, act=art.target, sn=None, quote="%s/%s Sb." % (n, y))

    # -- amendments
    def unit_of(self, act, loc, point):
        kind, num, path, qual = loc
        mod = self.section_model(act)
        sec = mod["sec"].get((kind, num)) if mod else None
        return mod, sec

    def apply(self, op, act):
        if not op.locs and op.kind not in ("unit_insert",):
            self.unread.append(op.point)
            return
        mod = self.section_model(act)
        if mod is None:
            return
        if re.match(r"(?i)zákon,\s+kterým\s+se\s+mění", self.law.meta(act).get("nazev", "")) and any(l[0] == "čl" for l in op.locs):
            self.unread.append(op.point)          # an amendment of an amending act's article: not read
            return
        if op.kind in ("replace", "delete", "after", "before", "append"):
            for loc in op.locs:
                self.text_op(op, act, mod, loc)
        elif op.kind in ("punct", "prepend", "sentence"):
            for loc in op.locs:
                self.small_op(op, act, mod, loc)
        elif op.kind == "label_text":
            self.label_text(op, act, mod, op.locs[0])
        elif op.kind == "unit_insert":
            self.unit_insert(op, act, mod)
        elif op.kind == "unit_append":
            self.unit_append(op, act, mod, op.locs[0])
        elif op.kind == "unit_replace":
            self.unit_replace(op, act, mod, op.locs[0])
        elif op.kind == "unit_repeal":
            self.unit_repeal(op, act, mod, op.locs[0] if op.locs else None)
        elif op.kind == "renumber":
            self.renumber(op, act, mod, op.locs[0])

    def missing_unit(self, op, act, kind, num, path, sec):
        if sec is None:
            self.emit("amendment", "targetUnitMissing", "error",
                      "The instruction names %s, which the act does not contain on %s (as left by the bill's earlier points)." % (("§ " if kind == "§" else "čl. ") + num, self.date),
                      point=op.point, act=act, sk=kind, sn=num, path=path)
            return True
        if path and not sec.exists(path):
            have = sec.children((), 0)
            self.emit("amendment", "targetUnitMissing", "error",
                      "The instruction names a unit that %s does not have on %s; it has %s." % (sec.label(), self.date,
                                                                                            ("odstavce " + ", ".join(have)) if have else "no numbered paragraphs"),
                      point=op.point, act=act, sk=kind, sn=num, path=path, law_quote=sec.text())
            return True
        return False

    def text_op(self, op, act, mod, loc):
        kind, num, path, qual = loc
        sec = mod["sec"].get((kind, num))
        self.changed.append((act, kind, num, path, op.point.label()))
        if self.missing_unit(op, act, kind, num, path, sec):
            return
        if op.kind == "append":
            blocks = sec.units(path)
            b = blocks[-1]
            t = b.text
            add = squash(op.new)
            b.text = (t[:-1].rstrip() + " " + add + t[-1]) if t.endswith((".", ",", ";")) and not add.endswith((".", ",", ";")) else t + " " + add
            b.by_bill = True
            self.note_inserted(act, b, add, op.point, kind, num)
            self.pending(op, act, sec, path)
            return
        old = fold(op.old)
        if op.kind in ("replace", "delete"):
            self.removed_words.setdefault(act, []).append(op.old)
        if qual == "heading":
            hay = [("heading", fold(sec.heading))]
        elif qual == "intro":
            hay = [(b, fold(b.text)) for b in sec.blocks if b.path == tuple(path) and b.role == "intro"][:1]
        else:
            hay = [(b, fold(b.text)) for b in sec.units(path)]
        # whole words only ("finanční" is not inside "finančních"); a footnote number may follow a word
        wb = re.compile((r"(?<![^\W\d_])" if old[:1].isalpha() else "") + re.escape(old) + (r"(?![^\W\d_])" if old[-1:].isalpha() else "")) if old else None
        n = sum(len(wb.findall(h)) for _, h in hay) if old else 0
        if n == 0:
            elsewhere = [b for b in sec.blocks if old and old in fold(b.text)]
            where = ""
            if elsewhere:
                where = " The words are in %s of the same section." % ", ".join(sorted({path_label(b.path) or "the section's own text" for b in elsewhere}))
            unit_txt = sec.heading if qual == "heading" else (sec.text(path, intro=True) if qual == "intro" else sec.text(path))
            self.emit("amendment", "targetTextNotFound", "error",
                      "The words the instruction %s ('%s') are not in the unit it names on %s.%s" % (
                          {"replace": "replaces", "delete": "strikes", "after": "inserts after", "before": "inserts before"}[op.kind],
                          squash(op.old), self.date, where),
                      point=op.point, act=act, sk=kind, sn=num, path=path, quote=squash(op.old), law_quote=unit_txt or sec.text(path))
            return
        if n > 1 and not op.everywhere and op.kind in ("after", "before"):
            self.emit("amendment", "targetTextRepeated", "note",
                      "The words occur %d times in the unit; the instruction does not say after which one." % n,
                      point=op.point, act=act, sk=kind, sn=num, path=path, quote=squash(op.old), law_quote=sec.text(path))
        new = fold(op.new)
        for b, h in hay:
            if b == "heading":
                sec.heading = sec.heading.replace(op.old, op.new) if op.old in sec.heading else h.replace(old, new if op.kind == "replace" else "")
                continue
            if wb.search(h):
                if op.kind == "replace":
                    h2 = wb.sub(lambda _m: new, h)
                elif op.kind == "delete":
                    h2 = wb.sub("", h)
                elif op.kind == "after":
                    h2 = wb.sub(lambda _m: old + (" " if not new.startswith((",", ".", ";", " ")) else "") + new, h, count=1)
                else:
                    h2 = wb.sub(lambda _m: new + " " + old, h, count=1)
                b.text = squash(h2)
                b.by_bill = True
                if op.kind != "delete":
                    self.note_inserted(act, b, new, op.point, kind, num)
        self.pending(op, act, sec, path)

    def note_inserted(self, act, b, words, point, kind, num):
        """Record new words with the unit they now stand in, so that a citation they start is read with the
        words that follow it (e.g. '§ 283 odst. 5, 6' + ' trestního zákoníku')."""
        i = b.text.find(squash(words))
        span = (i, i + len(squash(words))) if i >= 0 else None
        self.inserted.append((act, b.text, point, kind, num, b.path, span))

    def small_op(self, op, act, mod, loc):
        """Punctuation at the end of a unit, words at its start, and whole sentences."""
        kind, num, path, qual = loc
        sec = mod["sec"].get((kind, num))
        self.changed.append((act, kind, num, path, op.point.label()))
        if self.missing_unit(op, act, kind, num, path, sec):
            return
        blocks = [b for b in sec.blocks if b.path == tuple(path) and b.role == "intro"] or sec.units(path)
        b = blocks[0] if op.kind != "punct" else sec.units(path)[-1]
        if op.kind == "punct":
            t = re.sub(r"(?:<sup>\d+[a-z]?</sup>|\d{1,3})\)\s*$", "", b.text.rstrip()).rstrip()   # a footnote mark after the stop
            if not t.endswith(op.old):
                self.emit("amendment", "targetTextNotFound", "error",
                          "The instruction replaces the '%s' at the end of the unit, but the unit ends with '%s' on %s." % (op.old, t[-1:], self.date),
                          point=op.point, act=act, sk=kind, sn=num, path=path, quote=op.old, law_quote=b.text)
                return
            b.text = t[:-1] + (op.new if op.new in (".", ",", ";") else " " + squash(op.new).lstrip())
            b.by_bill = True
        elif op.kind == "prepend":
            lab = re.match(r"^(?:\(\d+[a-z]?\)|[a-z]{1,2}\)|\d+\.)\s*", b.text)
            k = lab.end() if lab else 0
            b.text = b.text[:k] + squash(op.new) + " " + b.text[k:]
            b.by_bill = True
            self.note_inserted(act, b, squash(op.new), op.point, kind, num)
        else:
            sents = sentences(b.text)
            n = len(sents) if op.n == -1 else op.n
            if n < 1 or n > len(sents):
                self.emit("amendment", "targetUnitMissing", "error",
                          "The instruction names sentence %s of the unit, which has %d sentence%s on %s." % (op.n if op.n != -1 else "'poslední'", len(sents), "" if len(sents) == 1 else "s", self.date),
                          point=op.point, act=act, sk=kind, sn=num, path=path, law_quote=b.text)
                return
            if op.new:
                b.text = b.text + " " + squash(op.new)
                self.note_inserted(act, b, squash(op.new), op.point, kind, num)
            b.by_bill = True
        self.pending(op, act, sec, path)

    def label_text(self, op, act, mod, loc):
        """'Dosavadní text se označuje jako odstavec 1': the section's undivided text becomes paragraph 1."""
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        if self.missing_unit(op, act, kind, num, (), sec):
            return
        have = sec.children((), 0)
        if op.unit == "odst" and have:
            self.emit("amendment", "unitAlreadyExists", "error", "The instruction numbers the text of %s as odstavec 1, but it is already divided into odstavce %s." % (sec.label(), ", ".join(have)),
                      point=op.point, act=act, sk=kind, sn=num, law_quote=sec.text())
            return
        if op.unit == "odst":
            first = True
            for b in sec.blocks:
                b.path = ("1",) + tuple(b.path[1:]) if b.path else ("1",)
                if first and b.role == "intro":
                    b.text = "(1) " + b.text
                    first = False

    def pending(self, op, act, sec, path):
        ds = [d for d in sec.pending_dates(path) if d > self.date]
        if ds:
            self.emit("amendment", "targetChangesBeforeOrAfter", "lead",
                      "Another act changes this unit with effect from %s; the instruction may be drafted against text that will no longer be there when the bill takes effect." % ", ".join(ds),
                      point=op.point, act=act, sk=sec.kind, sn=sec.num, path=path, law_quote=sec.text(path))

    def new_section(self, text, kind, num):
        lines = unwrap(text.splitlines())
        if lines and re.match(r"^(§|Čl\.)\s*\S+\s*$", lines[0].strip()):
            lines = lines[1:]
        sec = Section(kind, num)
        if lines and not PARA_RE.match(lines[0]) and len(lines[0]) < 120 and not lines[0].rstrip().endswith((".", ",", ":")):
            sec.heading = lines[0].strip()
            lines = lines[1:]
        parse_body(lines, sec, by_bill=True)
        sec.by_bill = True
        return sec

    def unit_insert(self, op, act, mod):
        loc = op.locs[0] if op.locs else None
        if op.unit == "sec":
            anchor = op.anchor
            before_keys = [k for k in mod["sec"] if k[0] == "§"]
            if (("§", anchor) not in mod["sec"]) and anchor:
                self.emit("amendment", "anchorMissing", "error", "The new section is to be inserted %s § %s, which the act does not contain on %s." % ("before" if op.before else "after", anchor, self.date),
                          point=op.point, act=act, sn=anchor)
            for n in op.new:
                if ("§", n) in mod["sec"]:
                    self.emit("amendment", "unitAlreadyExists", "error", "The bill inserts a new § %s, but the act already has a § %s on %s." % (n, n, self.date),
                              point=op.point, act=act, sn=n, law_quote=mod["sec"][("§", n)].text())
                    self.inserted.append((act, op.text, op.point, "§", n, (), None))   # its words are still checked
                    continue
                if anchor and not op.before and label_order(n) <= label_order(anchor):
                    self.emit("slips", "insertOrder", "error", "New § %s is inserted after § %s but sorts before it." % (n, anchor), point=op.point, act=act, sn=n)
                following = [k for k in before_keys if label_order(anchor or "0") < label_order(k[1]) <= label_order(n)]
                if anchor and not op.before and following:
                    self.emit("slips", "insertOrder", "error", "New § %s is inserted after § %s, but § %s lies between them." % (n, anchor, following[0][1]), point=op.point, act=act, sn=n)
                sec = self.new_section(op.text, "§", n) if len(op.new) == 1 else Section("§", n)
                mod["sec"][("§", n)] = sec
                self.changed.append((act, "§", n, (), op.point.label()))
                self.inserted.append((act, op.text, op.point, "§", n, (), None))
            return
        if loc is None:
            self.unread.append(op.point)
            return
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        if self.missing_unit(op, act, kind, num, (), sec):
            return
        depth = {"odst": 0, "pism": 1, "bod": 2}.get(op.unit, 0)
        base = tuple(path[:depth])
        if depth == 1 and not base:
            base = ("",)
        have = sec.children(base, depth)
        if op.anchor and op.anchor not in have:
            self.emit("amendment", "anchorMissing", "error", "The new unit is to be inserted next to %s %s, which %s does not have on %s (it has %s)." % (
                op.anchor_unit, op.anchor, sec.label(), self.date, ", ".join(have) or "none"), point=op.point, act=act, sk=kind, sn=num, path=base)
            return
        renum = [o for o in parse_point(op.point, None) if o.kind == "renumber" and o.unit == op.unit]
        clash = [n for n in op.new if n in have]
        if clash and not renum:
            self.emit("amendment", "unitAlreadyExists", "error", "The bill inserts %s %s, but %s already has it and no instruction renumbers the units that follow." % (
                op.unit, ", ".join(clash), sec.label()), point=op.point, act=act, sk=kind, sn=num, path=base + (clash[0],))
        for r in renum:
            self.renumber(r, act, mod, loc, quiet_point=True)
        anchor_idx = None
        for i, b in enumerate(sec.blocks):
            if len(b.path) > depth and b.path[:depth] == base and b.path[depth] == op.anchor:
                anchor_idx = i
        new_sec = Section(kind, num)
        parse_body(unwrap(op.text.splitlines()), new_sec, by_bill=True)
        if depth == 1:
            for b in new_sec.blocks:
                b.path = base + tuple(x for x in b.path if x)
        ins = new_sec.blocks
        if anchor_idx is None:
            sec.blocks.extend(ins)
        elif op.before:
            first = next(i for i, b in enumerate(sec.blocks) if len(b.path) > depth and b.path[:depth] == base and b.path[depth] == op.anchor)
            sec.blocks[first:first] = ins
        else:
            sec.blocks[anchor_idx + 1:anchor_idx + 1] = ins
        for n in op.new:
            self.changed.append((act, kind, num, base + (n,), op.point.label()))
        self.inserted.append((act, op.text, op.point, kind, num, base, None))

    def unit_append(self, op, act, mod, loc):
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        if self.missing_unit(op, act, kind, num, path, sec):
            return
        depth = {"odst": 0, "pism": 1, "bod": 2}.get(op.unit, 0)
        base = tuple(path[:depth]) if depth else ()
        if depth == 1 and not base:
            base = ("",)
        have = sec.children(base, depth)
        if op.new:
            exp = next_label(have[-1]) if have else ("1" if op.unit in ("odst", "bod") else "a")
            if op.new[0] in have:
                self.emit("amendment", "unitAlreadyExists", "error", "The bill adds %s %s to %s, which already has %s." % (
                    op.unit, ", ".join(op.new), sec.label(), ", ".join(have)), point=op.point, act=act, sk=kind, sn=num, path=base, law_quote=sec.text(base))
            elif exp and op.new[0] != exp:
                self.emit("amendment", "unitGap", "error", "The bill adds %s %s after the last existing one (%s); the next would be %s." % (
                    op.unit, op.new[0], have[-1] if have else "none", exp), point=op.point, act=act, sk=kind, sn=num, path=base)
        new_sec = Section(kind, num)
        parse_body(unwrap(op.text.splitlines()), new_sec, by_bill=True)
        if depth >= 1:
            for b in new_sec.blocks:
                b.path = base + tuple(x for x in b.path if x)
        sec.blocks.extend(new_sec.blocks)
        for n in op.new:
            self.changed.append((act, kind, num, base + (n,), op.point.label()))
        self.inserted.append((act, op.text, op.point, kind, num, base, None))

    def unit_replace(self, op, act, mod, loc):
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        target = path
        if op.unit == "odst" and op.label:
            target = (op.label,)
        elif op.unit == "pism" and op.label:
            target = (path[0] if path else "", op.label)
        elif op.unit == "sec" and op.label:
            target = ()
            kind, num = "§", op.label
            sec = mod["sec"].get((kind, num))
        self.changed.append((act, kind, num, target, op.point.label()))
        if self.missing_unit(op, act, kind, num, target, sec):
            return
        txt = squash(op.text)
        if target:
            want = target[-1]
            lab = re.match(r"^(?:\((\d+[a-z]?)\)|([a-z]{1,2})\)|(\d+[a-z]?)\.)", txt)
            got = lab and (lab[1] or lab[2] or lab[3])
            if lab and got != want:
                self.emit("slips", "replacementLabel", "error", "The new text for unit %s starts with the label %s." % (want, lab.group(0)),
                          point=op.point, act=act, sk=kind, sn=num, path=target, quote=lab.group(0))
            new_sec = Section(kind, num)
            parse_body(unwrap(op.text.splitlines()), new_sec, by_bill=True)
            base = target[:-1]
            for b in new_sec.blocks:
                b.path = base + tuple(x for x in b.path if x) if base else b.path
            idx = [i for i, b in enumerate(sec.blocks) if b.path[:len(target)] == target]
            sec.blocks[idx[0]:idx[-1] + 1] = new_sec.blocks
        else:
            mod["sec"][(kind, num)] = self.new_section(op.text, kind, num)
        self.inserted.append((act, op.text, op.point, kind, num, target[:-1] if target else (), None))

    def unit_repeal(self, op, act, mod, loc):
        if op.unit == "sec":
            for n in op.labels:
                if ("§", n) not in mod["sec"]:
                    self.emit("amendment", "targetUnitMissing", "error", "The bill repeals § %s, which the act does not contain on %s." % (n, self.date), point=op.point, act=act, sn=n)
                    continue
                self.changed.append((act, "§", n, (), op.point.label()))
                self.repealed.append((act, "§", n, "sec", [n]))
                del mod["sec"][("§", n)]
            return
        if loc is None:
            self.unread.append(op.point)
            return
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        depth = {"odst": 0, "pism": 1, "bod": 2}.get(op.unit, 0)
        base = tuple(path[:depth]) if depth else ()
        if depth == 1 and not base:
            base = ("",)
        labels = op.labels or ([path[depth]] if len(path) > depth else [])
        for n in labels:
            if self.missing_unit(op, act, kind, num, base + (n,), sec):
                continue
            self.changed.append((act, kind, num, base + (n,), op.point.label()))
            self.repealed.append((act, kind, num, op.unit, [base + (n,)]))
            sec.blocks = [b for b in sec.blocks if b.path[:len(base) + 1] != base + (n,)]

    def renumber(self, op, act, mod, loc, quiet_point=False):
        if getattr(op, "_done", False):
            return
        kind, num, path, _ = loc
        sec = mod["sec"].get((kind, num))
        if sec is None:
            return
        depth = {"odst": 0, "pism": 1, "bod": 2}.get(op.unit, 0)
        base = tuple(path[:depth]) if depth else ()
        if depth == 1 and not base:
            base = ("",)
        have = sec.children(base, depth)
        key = (act, kind, num, op.unit, tuple(op.old))
        if any(r[:4] + (tuple(r[4].keys()),) == key for r in self.renumbered):
            return
        if len(op.old) != len(op.new):
            self.emit("amendment", "renumberCount", "error", "The renumbering maps %d units onto %d." % (len(op.old), len(op.new)),
                      point=op.point, act=act, sk=kind, sn=num, path=base)
        missing = [x for x in op.old if x not in have]
        if missing:
            self.emit("amendment", "renumberMissing", "error", "The bill renumbers %s %s, but %s does not have %s on %s (it has %s)." % (
                op.unit, ", ".join(op.old), sec.label(), ", ".join(missing), self.date, ", ".join(have)), point=op.point, act=act, sk=kind, sn=num, path=base)
        if op.old:
            after = [x for x in have if label_order(x) > label_order(op.old[-1])]
            if after:
                self.emit("amendment", "renumberIncomplete", "error", "The bill renumbers %s %s, but %s also has %s after them, which keep their numbers and clash." % (
                    op.unit, ", ".join(op.old), sec.label(), ", ".join(after)), point=op.point, act=act, sk=kind, sn=num, path=base)
        mapping = dict(zip(op.old, op.new))
        for b in sec.blocks:
            if len(b.path) > depth and b.path[:depth] == base and b.path[depth] in mapping and not b.by_bill:
                b.path = b.path[:depth] + (mapping[b.path[depth]],) + b.path[depth + 1:]
                if depth == 0 and b.role == "intro":
                    b.text = re.sub(r"^\(\d+[a-z]?\)", "(%s)" % b.path[0], b.text, count=1)
        self.renumbered.append((act, kind, num, op.unit, mapping))
        self.renumber_points[(act, kind, num, op.unit)] = op.point.label()
        for o, n in mapping.items():
            self.changed.append((act, kind, num, base + (o,), op.point.label()))


    # -- other pending bills
    def bill_changes(self, bill):
        """(act, kind, section, point label) for every unit a bill's instructions name, without applying them."""
        out = []
        for art in bill.articles:
            intro = squash(" ".join(art.intro))
            m = re.search(r"(?:Zákon|Ústavní\s+zákon|Nařízení\s+vlády|Vyhláška|Zákonné\s+opatření\s+Senátu)\s+č\.\s*(\d+)/(\d{4})\s*Sb\.", intro)
            target = self.law.act_path(m[1], m[2]) if (art.listed and m) else None
            points = art.points
            if not art.listed and art.single is not None:
                points = [art.single]
            for p in points:
                for op in parse_point(p, None):
                    act = self.resolve_act(op.act, target)
                    if act is None:
                        continue
                    if op.kind == "unit_insert" and op.unit == "sec":
                        for n in op.new:
                            out.append((act, "§", n, p.label()))
                    elif op.kind == "unit_repeal" and op.unit == "sec":
                        for n in op.labels:
                            out.append((act, "§", n, p.label()))
                    elif op.kind == "unit_replace" and op.unit == "sec" and op.label:
                        out.append((act, "§", op.label, p.label()))
                    for k, n, path, q in op.locs:
                        out.append((act, k, n, p.label()))
        return out

    def pending_bills(self):
        """Other bills of the same term that are not law in our record and change a unit this bill changes."""
        csvp = os.path.join(self.law.root, "navrhy", "data", "bills.csv")
        if not os.path.isfile(csvp):
            self.f.skip("collisions with other pending bills", "navrhy/data/bills.csv not in the clone")
            return
        m = re.search(r"navrhy/snemovna/(\d{4})/(\d+)/", os.path.abspath(self.bill.path).replace(os.sep, "/"))
        term = m[1] if m else self.bill.meta.get("obdobi")
        own = m[2] if m else (self.bill.meta.get("tisk", "").split("/")[0] or None)
        if not term:
            self.f.skip("collisions with other pending bills", "the bill's parliamentary term is not known")
            return
        mine = {}
        for c in self.changed:
            mine.setdefault((c[0], c[1], c[2]), []).append(c[4])
        n_bills = n_read = 0
        with open(csvp, encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r.get("term") == term and r.get("print") != own and "návrh" in (r.get("kind") or "").lower()
                    and "zákon" in (r.get("kind") or "").lower()]
        for r in rows:
            became = (r.get("became") or "").strip()
            bm = re.match(r"(\d+)/(\d{4})", became)
            if r.get("state") == "KONEC" and (not bm or self.law.held(self.law.act_path(bm[1], bm[2]))):
                continue        # ended: rejected or withdrawn, or law that our record already holds
            n_bills += 1
            folder = os.path.join(self.law.root, "navrhy", "snemovna", term, r["print"])
            main = os.path.join(folder, "t%04d00.md" % int(r["print"]))
            if not os.path.isfile(main):
                continue
            n_read += 1
            try:
                other = Bill(main)
            except Exception:
                continue
            for act, kind, num, pl in self.bill_changes(other):
                key = (act, kind, num)
                self.pending_all.setdefault(key, set()).add(r["print"])
                if key in mine:
                    self.pending_changes.setdefault(key, []).append((r["print"], r.get("state", ""), r.get("last_step_date", ""), pl,
                                                                     other.meta.get("zdroj") or r.get("psp_url", ""), became))
        for key, rows2 in sorted(self.pending_changes.items()):
            act, kind, num = key
            by = {}
            for x in rows2:
                by.setdefault(x[0], []).append(x)
            for pr, xs in sorted(by.items(), key=lambda kv: int(kv[0])):
                x = xs[0]
                status = ("enacted as %s, not yet in our record" % x[5]) if x[5] else ("pending: %s (last step %s)" % (x[1] or "?", x[2] or "?"))
                self.emit("collisions", "pendingBillSameUnit", "lead",
                          "Print %s/%s (%s) also changes %s (%s). Whichever passes second may be drafted against text the first has changed; check both against each other." % (
                              term, pr, status, ("§ " if kind == "§" else "čl. ") + num, ", ".join(sorted({y[3] for y in xs}))),
                          act=act, sk=kind, sn=num, bill_point=", ".join(sorted(set(mine[key]))), official_url=x[4] or None,
                          other_print="%s/%s" % (term, pr))
        self.f.notes.append("Pending bills: %d bills of term %s are not law in our record; %d of them have a main text we hold and were read." % (n_bills, term, n_read))

    def attribute_to_pending(self):
        """A mismatch on a unit another pending bill changes, or in an act whose amending acts the bill lists but
        our record lacks, may be the bill drafted against text not yet law: it becomes a lead, with the reason."""
        kinds = {"targetTextNotFound", "targetUnitMissing", "renumberMissing", "renumberIncomplete", "unitAlreadyExists", "unitGap",
                 "anchorMissing", "staleReference", "danglingRef"}
        for fd in self.f.items:
            if fd["kind"] not in kinds or fd["severity"] != "error":
                continue
            act = fd.get("cited_act") or fd.get("act_path")
            sec = fd.get("cited_section") or fd.get("section") or ""
            mm = re.match(r"(§|čl\.)\s*(\S+)", sec)
            key = (act, "§" if mm and mm[1] == "§" else "čl", mm[2] if mm else None)
            unrec = ""
            if act in self.unrecorded:
                unrec = "the bill lists amending acts of %s that are not in our record (%s)" % (
                    self.law.meta(act).get("citace", act), ", ".join(sorted(set(self.unrecorded[act]))))
            if key in self.pending_all:
                prs = sorted(self.pending_all[key], key=int)
                fd["severity"] = "lead"
                fd["explanation"] += (" This may not be the bill's fault: other bills not yet law in our record change %s too (print %s)%s."
                                      " The bill may be drafted against the text they would make; check it against them.") % (
                    sec, ", ".join(prs), ("; " + unrec) if unrec else "")
                fd["attributed_to_pending"] = True
            elif fd["kind"] == "danglingRef" and act in self.unread_acts:
                fd["severity"] = "lead"
                fd["explanation"] += " The bill also has instructions on this act that the reader did not understand; one of them may create it."
            elif unrec:      # we cannot tell which units that act changes, so the finding stays an error, with the caveat
                fd["explanation"] += " Caveat: %s; if one of them changes this unit, the bill may be right against a text we do not hold yet." % unrec

    # -- references
    def aliases(self):
        al = {}
        for path, names in CZ_ABBREV.items():
            for n in names:
                al[n] = path
        for art in self.bill.articles:
            if art.target:
                g = genitive(re.sub(r"^(?:Zákon|Ústavní zákon)\s+", "", self.law.meta(art.target).get("nazev", "")).strip()) if self.law.held(art.target) else None
                if g:
                    al[g] = art.target
                m = re.search(r"\(([^()]+)\)\s*$", self.law.meta(art.target).get("nazev", ""))
                if m:
                    g2 = genitive(m[1])
                    if g2:
                        al[g2] = art.target
        return al

    def resolve(self, cit, alias, default_act, ctx):
        """(act path or None, why) for a citation's designation."""
        if cit.desig is None:
            if cit.kind == "rel":
                return ctx
            return default_act
        k, groups, raw = cit.desig
        if k == "self":
            return default_act
        if k == "num":
            return self.law.act_path(groups[0], groups[1], groups[2])
        if k == "alias":
            return alias.get(groups[0])
        if k == "eu":
            return ("eu", groups[0])
        return None          # "other": an act we cannot tell

    def check_unit(self, act, unit, mod_override=True):
        """None if the unit exists on the date (as the bill leaves it); else (kind, why, quote)."""
        if act is None:
            return None
        mod = self.model.get(act) if mod_override else None
        if mod is None:
            a = self.law.act(act)
            if a is None:
                return ("actNotHeld", "the act %s is not in our record of the law in force on %s (repealed, not yet in force, or not held)" % (act, self.date), None)
            secs = a.sections
        else:
            secs = mod["sec"]
        if unit["sec"] is None:
            return None
        kind = unit.get("kind") or "§"
        sec = secs.get((kind, unit["sec"]))
        lab = ("§ " if kind == "§" else "čl. ") + unit["sec"]
        if sec is None:
            if len(secs) < 3:
                return ("unreadable", "the act's text has too few sections we can read to tell", None)
            return ("danglingRef", "%s does not exist in this act on %s%s" % (lab, self.date, " as the bill leaves it" if mod else ""), None)
        if sec.pending and sec.pending > self.date:
            return ("notYetInForce", "%s takes effect only on %s" % (lab, sec.pending), None)
        path = tuple(x for x in (unit["odst"] or "", unit["pism"] or "", unit["bod"] or ""))
        while path and not path[-1]:
            path = path[:-1]
        if path and not path[0] and len(path) > 1 and unit.get("rel"):
            # "písmene a)" inside a paragraph: the paragraph is the one the words stand in; any paragraph with that letter will do
            if any(len(b.path) > 1 and b.path[1] == path[1] for b in sec.blocks):
                return None
        if path and not sec.exists(path):
            have = sec.children((), 0)
            return ("danglingRef", "%s has no such unit on %s%s (it has %s)" % (lab, self.date, " as the bill leaves it" if mod else "",
                                                                                ("odstavce " + ", ".join(have)) if have else "no numbered paragraphs"), sec.text())
        if path:
            ds = [d for d in sec.pending_dates(path) if d > self.date]
            if ds and all(b.pending and b.pending > self.date for b in sec.units(path)):
                return ("notYetInForce", "the unit takes effect only on %s" % ds[0], sec.text(path))
        return None

    def references(self):
        alias = self.aliases()
        self.alias_map = alias
        pats = designation_patterns(list(alias))
        seen = set()
        reported = set()
        for act, text, point, sk, sn, path, span in self.inserted:
            for cit in find_citations(text, pats):
                if span and not (cit.start < span[1] and span[0] < cit.end):
                    continue
                target = self.resolve(cit, alias, act, (act, sk, sn))
                if isinstance(target, tuple) and target and target[0] == "eu":
                    continue
                if cit.kind == "rel":
                    back = text[max(0, cit.start - 200):cit.start]
                    back = re.split(r"[.;]\s+(?=[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ(])|\n", back)[-1]
                    if re.search(r"§|[čČ]l\.|článk", back):
                        continue      # "podle § 36 odst. 1 … písmene b)": the letter may belong to that provision
                for i, u in enumerate(cit.units):
                    if cit.kind == "rel":
                        if not isinstance(target, tuple):
                            continue
                        u = dict(u, sec=sn, kind=sk, rel=True)
                        if not u["odst"] and u["pism"] and len(path) >= 1 and path[0]:
                            u["odst"] = path[0]
                        tgt = act
                    else:
                        u = dict(u, kind=cit.kind)
                        tgt = target
                    if tgt is None:
                        continue
                    lv = self.law.level(tgt) if self.law.held(tgt) else None
                    if lv is not None and lv not in self.args.levels_set:
                        continue
                    key = (point.label(), tgt, u["sec"], u["odst"], u["pism"], u["bod"])
                    if key in seen:
                        continue
                    seen.add(key)
                    bad = self.check_unit(tgt, u)
                    ckey = (point.label(), act, sn, cit.start, cit.raw)
                    if bad and ckey in reported:
                        continue       # one finding per citation: the first unit that fails
                    if bad:
                        reported.add(ckey)
                        kind, why, lq = bad
                        if kind == "unreadable":
                            continue
                        if "does not exist in this act" in why or kind == "actNotHeld":
                            mkey = (point.label(), tgt, u["sec"] if kind != "actNotHeld" else None, "missing")
                            if mkey in seen:
                                continue
                            seen.add(mkey)
                        sev = "error" if kind == "danglingRef" and cit.kind != "rel" else "lead"
                        self.emit("references", kind, sev, "The bill cites %s; %s." % (squash(cit.raw), why), point=point,
                                  act=tgt if self.law.held(tgt) else None, sk=u["kind"], sn=u["sec"], path=tuple(x for x in (u["odst"] or "", u["pism"] or "")) if u["pism"] else ((u["odst"],) if u["odst"] else ()),
                                  quote=squash(cit.raw), law_quote=lq, provision=None if self.law.held(tgt) else squash(cit.raw))
                    else:
                        self.renumber_note(point, tgt, u, cit)
        # acts the bill names in its title, in the text it inserts and in its own provisions (the lists of
        # amending acts after "ve znění" are checked separately)
        parts = self.bill.head + [new_words(x) for x in self.inserted]
        for a in self.bill.articles:
            if not a.target:
                parts += a.intro + a.body
        whole = re.sub(r"ve\s+znění\s+(?:(?:pozdějších\s+předpisů|zákona|zákonů|nálezu|nálezů|zákonného|ústavního)[^:]*?č\.\s*[\d.…]+/\d{4}\s*Sb\.,?\s*(?:a\s+)?)+",
                       " ", "\n".join(parts))
        named = set()
        for m in re.finditer(r"(?:zákon[a-z]*|nařízení\s+vlády|vyhlášk[a-z]*|ústavní[a-z]*\s+zákon[a-z]*)\s+č\.\s*(\d+)/(\d{4})\s*Sb\.", whole):
            path = self.law.act_path(m[1], m[2])
            if path in named:
                continue
            named.add(path)
            if not self.law.held(path):
                self.emit("references", "actNotHeld", "lead",
                          "The bill names %s/%s Sb.; it is not in our record of the law in force on %s (repealed, not yet in force, or not held)." % (m[1], m[2], self.date),
                          bill_point="the bill", bill_quote=short(whole[max(0, m.start() - 80):m.end() + 40]), provision="%s/%s Sb." % (m[1], m[2]), quote=m.group(0))

    def renumber_note(self, point, act, u, cit):
        for ract, kind, num, unit, mapping in self.renumbered:
            if ract != act or u["sec"] != num:
                continue
            lab = {"odst": u["odst"], "pism": u["pism"], "bod": u["bod"]}.get(unit)
            inv = {v: k for k, v in mapping.items()}
            if lab in inv and inv[lab] != lab:
                self.emit("references", "readsNewNumbering", "note",
                          "The bill renumbers this unit; '%s' is read in the new numbering, i.e. the unit that was %s %s before the bill. Check that this is what is meant." % (squash(cit.raw), unit, inv[lab]),
                          point=point, act=act, sk=kind, sn=num, path=(lab,) if unit == "odst" else (), quote=squash(cit.raw))

    def consequential(self):
        """References elsewhere to units the bill renumbers or repeals, that the bill leaves unchanged."""
        affected = []
        for act, kind, num, unit, mapping in self.renumbered:
            for o, n in mapping.items():
                if o != n:
                    affected.append((act, kind, num, unit, o, "renumbered as %s" % n))
        for act, kind, num, unit, labels in self.repealed:
            for lab in labels:
                affected.append((act, kind, num, unit, lab, "repealed"))
        if not affected:
            return
        alias = self.alias_map
        targets = {a[0] for a in affected}
        by_target = {}
        for t in targets:
            names = [k for k, v in alias.items() if v == t]
            m = re.match(r"sb/(\d{4})/(\d+)\.md", t)
            byts = [n.encode("utf-8") for n in names]
            if m:
                byts.append(("%s/%s" % (m[2], m[1])).encode())
            by_target[t] = byts
        pats = designation_patterns(list(alias))
        t0 = time.time()
        files = list(self.law.files(self.args.levels_set | ({"international"} if self.args.with_international else set())))
        scanned = 0
        for rel, lv in files:
            amended = rel in self.model
            full = os.path.join(self.law.root, rel)
            if not amended:
                try:
                    with open(full, "rb") as fh:
                        data = fh.read()
                except OSError:
                    continue
                if not any(b in data for t in targets for b in by_target[t]) and rel not in targets:
                    continue
                text = data.decode("utf-8", "replace")
                act = Act(rel, *split_front(text))
                secs = act.sections
            else:
                secs = self.model[rel]["sec"]
            scanned += 1
            for key, sec in secs.items():
                for b in sec.blocks:
                    if b.by_bill or sec.by_bill:
                        continue
                    if "§" not in b.text and "odstav" not in b.text and "písm" not in b.text:
                        continue
                    for cit in find_citations(b.text, pats):
                        tgt = self.resolve(cit, alias, rel, (rel, sec.kind, sec.num))
                        if isinstance(tgt, tuple):
                            if tgt and tgt[0] == "eu":
                                continue
                            tgt = rel
                        for u in cit.units:
                            uk = cit.kind if cit.kind != "rel" else sec.kind
                            us = u["sec"] if cit.kind != "rel" else sec.num
                            for act, kind, num, unit, lab, what in affected:
                                if tgt != act or us != num or uk != kind:
                                    continue
                                if cit.kind == "rel" and rel != act:
                                    continue
                                val = {"odst": u["odst"], "pism": u["pism"], "bod": u["bod"], "sec": u["sec"]}.get(unit)
                                if unit == "sec":
                                    val = u["sec"]
                                    if lab != val:
                                        continue
                                elif val != (lab if isinstance(lab, str) else lab[-1]):
                                    continue
                                lab_s = lab if isinstance(lab, str) else lab[-1]
                                point = self.renumber_points.get((act, kind, num, unit)) or next((c[4] for c in self.changed if c[0] == act and c[2] == num), "")
                                self.emit("references", "staleReference", "error",
                                          "This provision cites %s %s of %s (%s), which the bill %s (%s) without changing this reference; after the bill it would point to a different unit or to nothing." % (
                                              {"odst": "odstavec", "pism": "písmeno", "bod": "bod", "sec": "§"}[unit], lab_s,
                                              ("§ " if kind == "§" else "čl. ") + num, self.law.meta(act).get("citace", act), what, point),
                                          act=rel, sk=sec.kind, sn=sec.num, path=b.path, quote=squash(cit.raw), law_quote=b.text,
                                          bill_point=point, level=lv, cited_act=act, cited_section=("§ " if kind == "§" else "čl. ") + num)
        self.f.notes.append("Consequential references: %d held files of the chosen levels read, %d contain a citation of an amended act (%.1f s)." % (
            len(files), scanned, time.time() - t0))

    # -- terms
    def terms(self):
        defs = self.law.definitions()
        if not defs:
            self.f.skip("defined terms (CzechVOC)", "data/czechvoc/definitions.csv not in the clone")
        targets = sorted({a for a, *_ in self.inserted})
        for act in targets:
            a = self.law.act(act)
            if a is None:
                continue
            own = [d for d in defs if d.get("act") == act]
            own_terms = {fold(d["term"]).lower(): d for d in own}
            short_forms = []
            for key, sec in a.sections.items():
                for b in sec.blocks:
                    for m in re.finditer(r"\(dále\s+jen\s+" + QO + r"([^" + QC + r"]{2,60})" + QC + r"\)", b.text):
                        before = b.text[:m.start()].rstrip()
                        seg = re.split(r"[,;:(]|\b(?:a|nebo|že|který|která|které)\b", before)[-1].strip()
                        words = seg.split()
                        if 2 <= len(words) <= 6:
                            short_forms.append((seg, m[1], sec, b))
                        own_terms.setdefault(fold(m[1]).lower(), {"term": m[1], "provision": sec.label(), "act": act})
            ins = [(new_words(x), x[2], x[3], x[4], x[5]) for x in self.inserted if x[0] == act]
            full = fold(" ".join(b.text for sec in a.sections.values() for b in sec.blocks) + " " + " ".join(sec.heading for sec in a.sections.values())).lower()
            for t, p, sk, sn, path in ins:
                ft = fold(t)
                for m in re.finditer(r"\(dále\s+jen\s+" + QO + r"([^" + QC + r"]{2,60})" + QC + r"\)", t):
                    k = fold(m[1]).lower()
                    if k in own_terms:
                        d = own_terms[k]
                        self.emit("terms", "termRedefined", "lead", "The bill introduces the short name '%s', which the act already defines or uses in %s." % (m[1], d.get("provision", "")),
                                  point=p, act=act, sk=sk, sn=sn, path=path, quote=m.group(0))
                for m in re.finditer(r"(?:se\s+(?:pro\s+účely\s+[^.]{0,80}?\s+)?rozumí|Pro\s+účely\s+[^.]{0,80}?\s+se\s+rozumí)\s+([^,.;]{3,60})", t):
                    k = fold(m[1]).lower()
                    for term, d in own_terms.items():
                        if len(term) > 5 and term in k:
                            self.emit("terms", "termRedefined", "lead", "The bill defines '%s', which the act already defines in %s." % (d.get("term"), d.get("provision", "")),
                                      point=p, act=act, sk=sk, sn=sn, path=path, quote=m.group(0))
                for long_form, short_name, sec, b in short_forms:
                    lf = fold(long_form)
                    if len(lf) > 12 and lf in ft and ("dále jen " + QO + short_name) not in t:
                        self.emit("terms", "longFormUsed", "lead",
                                  "The bill writes '%s', which the act names '%s' after defining it in %s." % (long_form, short_name, sec.label()),
                                  point=p, act=act, sk=sk, sn=sn, path=path, quote=long_form, law_quote=b.text)
            # multi-word terms defined elsewhere, new to the amended act
            found = {}
            used_cache = {}
            for d in defs:
                term = d.get("term", "")
                if len(term.split()) < 2 or len(term) < 10 or d.get("act") == act:
                    continue
                k = fold(term).lower()
                if k in own_terms:
                    continue
                stems = [w[:-2] if len(w) > 5 else w for w in k.split()]
                rx = r"(?<!\w)" + r"\w{0,3}\s+".join(re.escape(s) for s in stems) + r"\w{0,3}(?!\w)"
                crx = re.compile(rx)
                for t, p, sk, sn, path in ins:
                    m = crx.search(fold(t).lower())
                    if m:
                        if rx not in used_cache:
                            used_cache[rx] = crx.search(full) is not None
                        if used_cache[rx]:   # the amended act already uses the term: the bill follows its usage
                            break
                        lv = self.law.level(d["act"]) if d.get("act") and self.law.held(d["act"]) else None
                        if lv not in self.args.levels_set:
                            continue
                        found.setdefault((k, p.label()), (term, p, sk, sn, path, m.group(0), []))[6].append(d)
                        break
            shown = set()
            for (k, pl), (term, p, sk, sn, path, words, ds) in sorted(found.items()):
                if (fold(term).lower(), pl) in shown:
                    continue
                shown.add((fold(term).lower(), pl))
                where = "; ".join(sorted({"%s (%s)" % (d.get("citation", ""), self.law.meta(d["act"]).get("citace", d["act"])) for d in ds})[:3])
                self.emit("terms", "termDefinedElsewhere", "lead",
                          "The bill uses '%s'. The amended act does not define it; %s define%s it. Check that the bill means the same thing, or define it." % (
                              term, where, "s" if len(ds) == 1 else ""), point=p, act=act, sk=sk, sn=sn, path=path, quote=words)

    # -- higher law: international and commencement
    def international(self):
        alias = getattr(self, "alias_map", {})
        pats = designation_patterns(list(alias))
        texts = [(x[2], new_words(x)) for x in self.inserted] + [(None, "\n".join(a.body)) for a in self.bill.articles if a.body]
        eu_rx = re.compile(r"(nařízení|směrnice|rozhodnutí)\s+(?:Evropského\s+parlamentu\s+a\s+Rady|Rady|Komise)\s*(?:\((EU|ES|EHS|Euratom)\)\s*)?(?:č\.\s*)?(\d{1,4})/(\d{2,4})(?:/(EU|ES|EHS))?")
        trans = []
        tp = os.path.join(self.law.root, "eu", "transposition.csv")
        if os.path.isfile(tp):
            with open(tp, encoding="utf-8", newline="") as f:
                trans = list(csv.DictReader(f))
        else:
            self.f.skip("EU transposition table", "eu/transposition.csv not in the clone")
        in_force = {r["eu_celex"]: r["eu_in_force"] for r in trans}
        for p, t in texts:
            for m in eu_rx.finditer(squash(t)):
                kind = {"nařízení": "narizeni", "směrnice": "smernice", "rozhodnutí": "rozhodnuti"}[m[1]]
                a, b = m[3], m[4]
                if m[2] == "EU" or m[5]:          # "(EU) 2016/679", "2014/24/EU", "96/9/ES": year first
                    year, num = a, b
                elif m[2] in ("ES", "EHS", "Euratom"):   # "(ES) č. 1907/2006": number first
                    year, num = b, a
                else:
                    year, num = (b, a) if len(b) == 4 else (a, b)
                if len(year) == 2:
                    year = ("19" if int(year) > 50 else "20") + year
                path = "eu/%s/%s/%s.md" % (kind, int(year), int(num))
                celex = "3%s%s%04d" % (year, {"narizeni": "R", "smernice": "L", "rozhodnuti": "D"}[kind], int(num))
                state = in_force.get(celex)
                held = self.law.held(path)
                if state == "no":
                    self.emit("higher law", "euActNotInForce", "lead", "The bill cites %s, which the EU transposition record marks as no longer in force." % m.group(0),
                              point=p, provision=m.group(0), quote=m.group(0), official_url="https://eur-lex.europa.eu/legal-content/CS/ALL/?uri=CELEX:%s" % celex,
                              bill_point="the bill" if p is None else None)
                elif not held and state is None:
                    self.emit("higher law", "euActNotHeld", "note", "The bill cites %s; we do not hold it, so whether it is in force was not checked." % m.group(0),
                              point=p, provision=m.group(0), quote=m.group(0), official_url="https://eur-lex.europa.eu/legal-content/CS/ALL/?uri=CELEX:%s" % celex,
                              bill_point="the bill" if p is None else None)
        # directives the amended acts transpose, ranked by words shared with the changed provisions
        stop = set("evropského parlamentu rady směrnice nařízení rozhodnutí komise které kterou kterým kterými ohledně týkající týkajících zrušení změně změnu mění zrušuje stanoví pravidla společné společných členských státech státy státu unie unii určitých některých souvislosti postupy oblasti ochraně ochrany minimální minimálních normách pravomoci přenesené příslušníky příslušníků státních státní osobní osobních případě případech zejména činnosti činnost posílení některé aspekty prováděcí obecné zvláštní podmínkách".split())

        stop_stems = {"příslu", "obsahu", "jednán", "činnos", "trestn", "řízení", "osobní", "státní", "pravid", "podmín", "opatře", "souvis",
                      "případ", "provád", "společ", "evrops", "směrni", "nařízen", "rozhod", "zejmén", "zákona", "ustano", "odstav", "písmen"}

        def stems(s):
            return {w[:6] for w in re.findall(r"[^\W\d_]{6,}", fold(s).lower()) if w not in stop and w[:6] not in stop_stems}
        for act in sorted({c[0] for c in self.changed}):
            rows = [r for r in trans if r.get("sb_path") == act and r.get("eu_in_force") == "yes"]
            if not rows:
                continue
            a = self.law.act(act)
            # the words the bill brings in or takes out, and the headings of the sections it changes
            words = set()
            for x in self.inserted:
                if x[0] == act:
                    words |= stems(re.sub(r"§[^,;.]{0,40}", " ", new_words(x)))
            for c in self.changed:
                sec = a.get(c[1], c[2]) if (a and c[0] == act) else None
                if sec:
                    words |= stems(sec.heading)
            for o in self.removed_words.get(act, []):
                words |= stems(o)
            uniq = {}
            for r in rows:
                uniq.setdefault(r["eu_celex"], r)
            df = {}
            for r in uniq.values():
                for w in stems(r.get("eu_title", "")):
                    df[w] = df.get(w, 0) + 1
            common = {w for w, n in df.items() if n > max(2, len(uniq) // 5)}
            seen = set(uniq)
            ranked = []
            for r in uniq.values():
                shared = (stems(r.get("eu_title", "")) - common) & words
                if len(shared) >= 3:
                    ranked.append((len(shared), r, sorted(shared)))
            ranked.sort(key=lambda x: (-x[0], x[1]["eu_celex"]))
            self.f.notes.append("%s transposes %d EU acts in force (eu/transposition.csv, which links acts, not provisions); %d share three or more distinctive words with the words the bill changes%s." % (
                self.law.meta(act).get("citace", act), len(seen), len(ranked), "" if ranked else ", so no EU lead is given for it"))
            for n, r, shared in ranked[:3]:
                self.emit("higher law", "transposedEuAct", "lead",
                          "The amended act transposes %s (%s), which shares the words %s with the provisions the bill changes. Check the change against it; a clash would be a lead, not an error." % (
                              r["eu_celex"], short(r.get("eu_title", ""), 160), ", ".join(shared)),
                          act=act, sn=None, provision="%s, transposing %s" % (self.law.meta(act).get("citace", act), r["eu_celex"]),
                          official_url=r.get("eur_lex"), quote=short(r.get("eu_title", ""), 200))

    def commencement(self):
        for a in self.bill.articles:
            t = squash(" ".join(a.intro + a.body))
            m = re.search(r"nabývá\s+účinnosti\s+dnem\s+(\d{1,2})\.\s*(\w+)\s+(\d{4})", t)
            if not m or m[2] not in MONTHS:
                continue
            day = "%s-%02d-%02d" % (m[3], MONTHS[m[2]], int(m[1]))
            sent = self.bill.meta.get("rozeslano", "")
            if day <= self.date:
                self.emit("higher law", "commencementPassed", "lead",
                          "The bill takes effect on %s, which is not after %s; enacted later, it would take effect before it is published (Ústava čl. 52) or reach back in time (Listina čl. 40 odst. 6 for criminal law)." % (day, self.date),
                          bill_point="%s %s" % (a.kind, a.label), bill_quote=short(t), provision="%s %s of the bill" % (a.kind, a.label), quote=m.group(0))
            else:
                self.f.notes.append("Commencement: %s %s takes effect on %s (bill sent to members on %s)." % (a.kind, a.label, day, sent or "unknown"))

    # -- courts
    def courts(self):
        levels = [x.strip().upper() for x in self.args.court_levels.split(",") if x.strip()]
        roots = {"J1": ["caselaw/nejvyssi-soud"], "J2": ["caselaw/ustavni-soud"], "J3": ["caselaw/nss"], "J4": []}
        extra = {}
        for e in self.args.courts_extra or []:
            lvl, _, path = e.partition("=")
            extra.setdefault(lvl.upper(), []).append(path)
        targets = {}
        for act, kind, num, path, pl in self.changed:
            if kind == "§":
                targets.setdefault(act, set()).add(num)
        if not targets:
            return
        names = {}
        for act in targets:
            ns = [k for k, v in self.alias_map.items() if v == act]
            m = re.match(r"sb/(\d{4})/(\d+)\.md", act)
            if m:
                ns.append("%s/%s" % (m[2], m[1]))
            names[act] = ns
        jobs = []
        for lvl in levels:
            dirs = [os.path.join(self.law.root, d) for d in roots.get(lvl, [])]
            dirs = [d for d in dirs if os.path.isdir(d)]
            if lvl == "J4" and not extra.get("J4"):
                self.f.skip("J4 international courts", "not in the public law repository; pass --courts-extra J4=PATH")
            elif not dirs and not extra.get(lvl):
                self.f.skip("%s %s" % (lvl, COURTS[lvl]), "folder %s not in the clone (sparse checkout?)" % ", ".join(roots[lvl]))
            for d in dirs:
                jobs.append((lvl, "repo", d))
            for d in extra.get(lvl, []):
                jobs.append((lvl, "flat", d))
        files = []
        meta_only = {}
        for lvl, mode, d in jobs:
            if mode == "repo":
                for dp, _, fs in os.walk(d):
                    if "text.md" in fs:
                        files.append((lvl, os.path.join(dp, "text.md"), os.path.join(dp, "record.json")))
                    elif "record.json" in fs:
                        meta_only[lvl] = meta_only.get(lvl, 0) + 1
            else:
                meta = os.path.join(d, "decisions.csv")
                if not os.path.isfile(meta):
                    self.f.skip("%s extra courts at %s" % (lvl, d), "no decisions.csv")
                    continue
                with open(meta, encoding="utf-8", newline="") as f:
                    for r in csv.DictReader(f):
                        did = r.get("decision_id", "")
                        for cand in (os.path.join(d, "text", did + ".txt"), os.path.join(d, did + ".txt")):
                            if os.path.isfile(cand):
                                files.append((lvl, cand, json.dumps({"date": r.get("date"), "docket": r.get("case_number"), "ecli": r.get("official_identifier"),
                                                                     "source": r.get("official_url"), "court": r.get("court_id")})))
                                break
        per = {}
        for x in files:
            per[x[0]] = per.get(x[0], 0) + 1
        self.f.notes.append("Courts: %d decision texts read (%s)." % (len(files), ", ".join("%s %d" % kv for kv in sorted(per.items())) or "none"))
        for lvl, n in sorted(meta_only.items()):
            self.f.skip("%s %s: %d decisions" % (lvl, COURTS[lvl], n), "the repository holds their metadata only, not their texts, so their citations cannot be read")
        payload = {"targets": {a: sorted(s) for a, s in targets.items()}, "names": names}
        chunks = [files[i::max(1, self.args.jobs)] for i in range(max(1, self.args.jobs))]
        hits = []
        base, base_n = {}, 0
        parts = []
        if self.args.jobs > 1 and len(files) > 2000:
            with ProcessPoolExecutor(self.args.jobs) as ex:
                parts = list(ex.map(scan_decisions, [(c, payload) for c in chunks]))
        else:
            parts = [scan_decisions((files, payload))]
        for h, b, n in parts:
            hits.extend(h)
            base_n += n
            for k, v in b.items():
                base[k] = base.get(k, 0) + v
        agg = {}
        seen_dec = set()
        for lvl, act, sec, rec, words, const in hits:
            docket = re.sub(r"\s+|#\d+$|-\s*\d+$", "", rec.get("docket") or "").lower()
            idents = {(act, sec, lvl, "e", rec.get("ecli"))} if rec.get("ecli") and rec["ecli"].startswith("ECLI") else set()
            if docket:
                idents.add((act, sec, lvl, "d", docket, rec.get("date")))
            if idents & seen_dec:       # the same decision held twice (repository and an extra folder)
                continue
            seen_dec |= idents
            agg.setdefault((act, sec), []).append((lvl, rec, words, const))
        for (act, sec), rows in sorted(agg.items(), key=lambda x: (x[0][0], label_order(x[0][1]))):
            rows.sort(key=lambda r: r[1].get("date") or "", reverse=True)
            by = {}
            for r in rows:
                by.setdefault(r[0], []).append(r)
            point = next((c[4] for c in self.changed if c[0] == act and c[2] == sec), "")
            for lvl, rs in sorted(by.items()):
                newest = rs[:5]
                self.emit("courts", "courtCitations", "note",
                          "%d decision%s of the %s (%s) we hold cite%s this provision, newest %s. The bill changes it (%s)." % (
                              len(rs), "s" if len(rs) > 1 else "", COURTS[lvl], lvl, "" if len(rs) > 1 else "s", rs[0][1].get("date", "?"), point),
                          act=act, sn=sec, bill_point=point, court_level=lvl, decisions=[{"date": r[1].get("date"), "docket": r[1].get("docket"), "ecli": r[1].get("ecli"),
                                                                                         "official_url": r[1].get("source"), "cited_as": r[2]} for r in newest],
                          count=len(rs))
                if lvl == "J2":
                    const = {}
                    for r in rs:
                        for c in r[3]:
                            const[c] = const.get(c, 0) + 1
                    # rank articles by how much more often these decisions cite them than the court's decisions in general,
                    # so that the articles on the court's own powers, cited almost always, do not crowd out the rest
                    lift = []
                    for c, n in const.items():
                        if n < max(3, 0.1 * len(rs)) or not base_n or not base.get(c):
                            continue
                        lift.append(((n / len(rs)) / (base[c] / base_n), n, c))
                    top = [x for x in sorted(lift, reverse=True) if x[0] >= 1.5][:4]
                    self.emit("higher law", "constitutionalReview", "lead",
                              "The constitutional court has decided on this provision in %d decision%s we hold%s. Check the change against %s; a clash is a lead until a court decides." % (
                                  len(rs), "s" if len(rs) > 1 else "",
                                  (", citing more often than in its decisions in general " + ", ".join("%s (%d of them, %.1f times as often)" % (c, n, l) for l, n, c in top)) if top else "",
                                  "those articles" if top else "their reasoning"),
                              act=act, sn=sec, bill_point=point, decisions=[{"date": r[1].get("date"), "docket": r[1].get("docket"), "ecli": r[1].get("ecli"),
                                                                             "official_url": r[1].get("source")} for r in newest])
        self.court_hits = {"%s %s" % (a, s): len(r) for (a, s), r in agg.items()}


CONST_RX = re.compile(r"čl\.\s*(\d+[a-z]?)(?:\s+odst\.\s*\d+)?(?:\s+písm\.\s*[a-z]\))?\s+(Listiny(?:\s+základních\s+práv\s+a\s+svobod)?|Ústavy|Úmluvy(?:\s+o\s+ochraně\s+lidských\s+práv\s+a\s+základních\s+svobod)?|Dodatkového\s+protokolu)")


def scan_decisions(arg):
    files, payload = arg
    targets, names = payload["targets"], payload["names"]
    out = []
    byte_names = {a: [n.encode("utf-8") for n in ns] for a, ns in names.items()}
    alias = {n: a for a, ns in names.items() for n in ns if "/" not in n}
    pats = designation_patterns(list(alias))
    base, base_n = {}, 0
    for lvl, tpath, rpath in files:
        try:
            with open(tpath, "rb") as f:
                data = f.read()
        except OSError:
            continue
        const = None
        if lvl == "J2" and (b"Listiny" in data or b"\xc3\x9astavy" in data or b"mluvy" in data):
            const = sorted({"čl. %s %s" % (m[1], " ".join(m[2].split()[:2]) if m[2].startswith("Dodatk") else m[2].split()[0])
                            for m in CONST_RX.finditer(data.decode("utf-8", "replace"))})
        if lvl == "J2":
            base_n += 1
            for c in const or []:
                base[c] = base.get(c, 0) + 1
        acts = [a for a, bs in byte_names.items() if any(b in data for b in bs)]
        if not acts:
            continue
        text = data.decode("utf-8", "replace")
        if rpath.startswith("{"):
            rec = json.loads(rpath)
        else:
            try:
                with open(rpath, encoding="utf-8") as f:
                    rec = json.load(f)
            except (OSError, ValueError):
                rec = {}
        rec = {"date": rec.get("date"), "docket": rec.get("docket"), "ecli": rec.get("ecli"), "source": rec.get("source")}
        found = {}
        day = rec.get("date") or ""
        for cit in find_citations(text, pats, bare=False):
            if cit.kind != "§" or cit.desig is None:
                continue
            k, g, raw = cit.desig
            if k == "alias":
                act = alias.get(g[0])
            elif k == "num":
                act = next((a for a in acts if a == "sb/%d/%d.md" % (int(g[1]), int(g[0]))), None)
            else:
                act = None
            if act not in targets:
                continue
            ym = re.match(r"sb/(\d{4})/", act)
            if ym and day and day[:4] < ym[1]:     # a decision older than the act cites another law of that name
                continue
            for u in cit.units:
                if u["sec"] in targets[act]:
                    found.setdefault((act, u["sec"]), squash(cit.raw)[:120])
        if found:
            for (act, sec), words in found.items():
                out.append((lvl, act, sec, rec, words, const or []))
    return out, base, base_n


# ----------------------------------------------------------------------------------------------- reports

SEV_ORDER = {"error": 0, "lead": 1, "note": 2}
CHECK_ORDER = ["slips", "amendment", "references", "collisions", "terms", "higher law", "courts"]


def sort_findings(items):
    return sorted(items, key=lambda f: (CHECK_ORDER.index(f["check"]) if f["check"] in CHECK_ORDER else 9, SEV_ORDER[f["severity"]], f.get("bill_point") or "", f["kind"]))


def write_reports(out, data):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "findings.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    L = []
    b, law, o = data["bill"], data["law"], data["options"]
    L.append("Bill lint report")
    L.append("================")
    L.append("Bill:          %s, %s" % (b["label"], b.get("title", "")))
    L.append("Official text: %s (sent to members %s)" % (b.get("official_url") or "-", b.get("distributed") or "-"))
    L.append("Law:           %s at commit %s; record to %s; %s" % (law["repository"], law["commit"][:12], law.get("record_to") or "?",
                                                                    "shallow clone: latest texts, no history checks" if law["shallow"] else "full history"))
    L.append("Date:          the law in force on %s" % o["date"])
    L.append("Scope:         %s (levels: %s); international: %s; courts: %s" % (o["scope"], ", ".join(o["levels"]), "yes" if o["with_international"] else "no",
                                                                            ", ".join(o["court_levels"]) if o["with_courts"] else "no"))
    c = data["coverage"]
    L.append("Read:          %d of %d amendment instructions understood; %d of them match the text we hold; %d articles" % (
        c["instructions_read"], c["instructions"], c.get("instructions_matching", 0), c["articles"]))
    s = data["summary"]
    L.append("Findings:      %d errors, %d leads, %d notes" % (s["error"], s["lead"], s["note"]))
    L.append("")
    L.append("An error is a fault the texts themselves show. A lead is for a person to look at: a clash with higher law is")
    L.append("always a lead until a court or parliament decides. A note is context.")
    cur = None
    for i, fd in enumerate(data["findings"], 1):
        if fd["check"] != cur:
            cur = fd["check"]
            L.append("")
            L.append(cur.upper())
            L.append("-" * len(cur))
        L.append("")
        L.append("[%d] %s  %s" % (i, fd["severity"].upper(), fd["kind"]))
        L.append("    %s" % fd["explanation"])
        if fd.get("bill_point"):
            L.append("    Bill:      %s%s" % (fd["bill_point"], (": " + short(fd["bill_quote"], 300)) if fd.get("bill_quote") else ""))
        if fd.get("provision"):
            L.append("    Provision: %s" % fd["provision"])
        if fd.get("quote"):
            L.append("    Words:     %s" % short(fd["quote"], 300))
        if fd.get("law_quote"):
            L.append("    Law text:  %s" % fd["law_quote"])
        if fd.get("official_url"):
            L.append("    Official:  %s" % fd["official_url"])
        if fd.get("bill_url") and fd.get("bill_point"):
            L.append("    Bill text: %s" % fd["bill_url"])
        for d in fd.get("decisions", []) or []:
            L.append("      - %s %s %s %s%s" % (d.get("date") or "", d.get("docket") or "", d.get("ecli") or "", d.get("official_url") or "",
                                               (" (cited as: %s)" % d["cited_as"]) if d.get("cited_as") else ""))
    if data.get("instructions"):
        L.append("")
        L.append("INSTRUCTIONS")
        L.append("------------")
        for r in data["instructions"]:
            L.append("- %s (%s): %s; %s" % (r["point"], r["act"] or "-", ", ".join(r["operations"]) or "-", r["result"]))
    L.append("")
    L.append("NOT CHECKED")
    L.append("-----------")
    for x in data["not_checked"]:
        L.append("- %s: %s" % (x["what"], x["why"]))
    L.append("")
    L.append("NOTES")
    L.append("-----")
    for x in data["notes"]:
        L.append("- " + x)
    L.append("")
    L.append("Timing (seconds): " + ", ".join("%s %s" % kv for kv in data["timing"].items()))
    L.append("%s %s; text and links from the official publishers; nothing here decides what the law is." % (data["tool"], data["version"]))
    txt = "\n".join(L) + "\n"
    with open(os.path.join(out, "report.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    e = html.escape
    H = ["<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Bill lint: %s</title>" % e(b["label"]),
         "<style>body{font:14px/1.5 system-ui,sans-serif;max-width:980px;margin:2em auto;padding:0 1em;color:#222}"
         "h1{font-size:22px}h2{font-size:16px;margin-top:2em;border-bottom:1px solid #ddd}"
         ".f{border:1px solid #e3e3e3;border-radius:8px;padding:.6em .9em;margin:.7em 0}.sev{font-weight:600;font-size:12px;padding:1px 8px;border-radius:9px}"
         ".error{background:#fde8e8;color:#9b1c1c}.lead{background:#fdf6e3;color:#8a5a00}.note{background:#eef2f7;color:#334}"
         "dt{float:left;width:7em;color:#666}dd{margin-left:7.5em}q{font-style:italic}table{border-collapse:collapse}td{padding:2px 8px 2px 0;vertical-align:top}</style></head><body>",
         "<h1>Bill lint: %s</h1>" % e(b["label"]), "<p>%s</p>" % e(b.get("title", "")), "<table>"]
    for k, v in [("Official text", "<a href='%s'>%s</a> (sent to members %s)" % (e(b.get("official_url") or ""), e(b.get("official_url") or "-"), e(b.get("distributed") or "-"))),
                 ("Law", e("%s at %s; record to %s; %s" % (law["repository"], law["commit"][:12], law.get("record_to") or "?", "shallow clone" if law["shallow"] else "full history"))),
                 ("Date", e(o["date"])), ("Scope", e("%s (%s); international %s; courts %s" % (o["scope"], ", ".join(o["levels"]), "yes" if o["with_international"] else "no",
                                                                                         ", ".join(o["court_levels"]) if o["with_courts"] else "no"))),
                 ("Read", e("%d of %d instructions" % (c["instructions_read"], c["instructions"]))), ("Findings", e("%d errors, %d leads, %d notes" % (s["error"], s["lead"], s["note"])))]:
        H.append("<tr><td>%s</td><td>%s</td></tr>" % (e(k), v))
    H.append("</table><p>A clash with higher law is a <b>lead</b> until a court or parliament decides; an <b>error</b> is a fault the texts themselves show.</p>")
    cur = None
    for i, fd in enumerate(data["findings"], 1):
        if fd["check"] != cur:
            cur = fd["check"]
            H.append("<h2>%s</h2>" % e(cur.capitalize()))
        H.append("<div class='f'><span class='sev %s'>%s</span> <b>%s</b> <span style='color:#888'>[%d]</span><p>%s</p><dl>" % (
            fd["severity"], fd["severity"], e(fd["kind"]), i, e(fd["explanation"])))
        for k, lab in [("bill_point", "Bill"), ("provision", "Provision"), ("quote", "Words"), ("law_quote", "Law text")]:
            if fd.get(k):
                val = e(fd[k]) if k != "bill_point" else e(fd[k]) + ((": <q>%s</q>" % e(short(fd["bill_quote"], 300))) if fd.get("bill_quote") else "")
                H.append("<dt>%s</dt><dd>%s</dd>" % (lab, val))
        if fd.get("official_url"):
            H.append("<dt>Official</dt><dd><a href='%s'>%s</a></dd>" % (e(fd["official_url"]), e(fd["official_url"])))
        if fd.get("decisions"):
            H.append("<dt>Decisions</dt><dd>%s</dd>" % "<br>".join("%s %s <a href='%s'>%s</a>" % (e(d.get("date") or ""), e(d.get("docket") or ""), e(d.get("official_url") or ""), e(d.get("ecli") or "link"))
                                                               for d in fd["decisions"]))
        H.append("</dl></div>")
    if data.get("instructions"):
        H.append("<h2>Instructions</h2><table>%s</table>" % "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            e(r["point"]), e(r["act"] or "-"), e(", ".join(r["operations"]) or "-"), e(r["result"])) for r in data["instructions"]))
    H.append("<h2>Not checked</h2><ul>%s</ul>" % "".join("<li>%s: %s</li>" % (e(x["what"]), e(x["why"])) for x in data["not_checked"]))
    H.append("<h2>Notes</h2><ul>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in data["notes"]))
    H.append("<p style='color:#888'>%s %s. Timing (s): %s</p></body></html>" % (e(data["tool"]), e(data["version"]), e(", ".join("%s %s" % kv for kv in data["timing"].items()))))
    with open(os.path.join(out, "report.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(H))
    return txt


# ----------------------------------------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint a bill's text against the law we hold for its country.")
    ap.add_argument("--country", required=True, help="ISO code; 'cz' has a full reader, others get the language-independent slips only")
    ap.add_argument("--law", required=True, help="path to a clone of the country's public law repository")
    ap.add_argument("--bill", required=True, help="the bill's text (.md or .txt), or a print folder holding it")
    ap.add_argument("--out", required=True, help="folder for report.txt, report.html and findings.json")
    ap.add_argument("--date", default=dt.date.today().isoformat(), help="lint against the law in force on this day (default today)")
    ap.add_argument("--scope", choices=["constitution", "legislation", "all"], default="all")
    ap.add_argument("--levels", default="", help="with --scope legislation: any of acts,secondary,regional,local (default acts,secondary)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--with-international", dest="with_international", action="store_true", default=True)
    g.add_argument("--without-international", dest="with_international", action="store_false")
    g2 = ap.add_mutually_exclusive_group()
    g2.add_argument("--with-courts", dest="with_courts", action="store_true", default=True)
    g2.add_argument("--without-courts", dest="with_courts", action="store_false")
    ap.add_argument("--court-levels", default="J1,J2,J3,J4", help="which top courts: J1 highest ordinary, J2 constitutional, J3 highest specialist, J4 international")
    ap.add_argument("--courts-extra", action="append", help="LEVEL=PATH: more decisions in a folder with decisions.csv and text/<decision_id>.txt")
    ap.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--fast", action="store_true", help="read the bill and check its instructions and citations only: skip the scans of the whole "
                                                           "law (references elsewhere, other pending bills, defined terms)")
    a = ap.parse_args(argv)
    t_all = time.time()
    if a.scope == "constitution":
        levels = ["constitution"]
    elif a.scope == "legislation":
        levels = [x.strip() for x in (a.levels or "acts,secondary").split(",") if x.strip()]
        bad = [x for x in levels if x not in LEGIS_LEVELS]
        if bad:
            ap.error("--levels: %s not one of %s" % (",".join(bad), ",".join(LEGIS_LEVELS)))
    else:
        if a.levels:
            ap.error("--levels goes with --scope legislation")
        levels = list(ALL_LEVELS)
    a.levels_set = set(levels) | ({"international"} if a.with_international else set())
    bill_path = a.bill
    if os.path.isdir(bill_path):
        cands = sorted(f for f in os.listdir(bill_path) if re.fullmatch(r"t\d{4}00\.(md|txt)", f))
        if not cands:
            ap.error("--bill %s: no main print file (t<print>00.md) in the folder" % bill_path)
        bill_path = os.path.join(bill_path, cands[0])
    f = Findings()
    cc = a.country.lower()
    if cc not in SUPPORTED:
        return lint_generic(a, bill_path, f, cc, levels, t_all)
    law = CzLaw(a.law, a.date, a.levels_set, a.with_international)
    bill = Bill(bill_path)
    lt = Linter(a, law, bill, f)
    lt.run()
    if law.shallow:
        f.skip("texts on another date than the record's latest", "shallow clone: the record's latest text is used; fragments not yet in force are read from their '(účinnost od …)' marks")
    rec_to = law.corpus.get("record_to")
    if rec_to and a.date > rec_to:
        f.notes.append("The record ends on %s; law published after that day is not seen." % rec_to)
    items = sort_findings(f.items)
    summary = {k: sum(1 for x in items if x["severity"] == k) for k in ("error", "lead", "note")}
    title = squash(" ".join(bill.head))
    m = re.search(r"(kterým\s+se\s+.*?)(?:Parlament\s+se\s+usnesl|$)", title)
    data = {"tool": "lint_bill", "version": VERSION, "country": cc,
            "bill": {"label": bill.label(), "file": os.path.relpath(bill_path, a.law).replace(os.sep, "/") if os.path.abspath(bill_path).startswith(os.path.abspath(a.law)) else os.path.basename(bill_path),
                     "title": short(m[1] if m else title, 400), "official_url": bill.meta.get("zdroj"), "distributed": bill.meta.get("rozeslano"),
                     "sha256": hashlib.sha256(open(bill_path, "rb").read()).hexdigest()},
            "law": {"repository": os.path.basename(os.path.abspath(a.law)), "commit": law.commit, "shallow": law.shallow, "record_to": rec_to},
            "options": {"date": a.date, "scope": a.scope, "levels": levels, "with_international": a.with_international, "with_courts": a.with_courts,
                        "court_levels": [x.strip().upper() for x in a.court_levels.split(",") if x.strip()]},
            "coverage": {"articles": len(bill.articles), "instructions": lt.total, "instructions_read": lt.read,
                         "not_read": [p.label() for p in lt.unread], "detector_modules": getattr(lt, "module_names", []),
                         "instructions_matching": sum(1 for r in lt.results if r["result"] == "matches the text"),
                         "out_of_scope_findings_dropped": lt.out_of_scope},
            "instructions": lt.results,
            "summary": summary, "findings": items, "not_checked": f.not_checked, "notes": f.notes,
            "timing": dict(lt.timing, total=round(time.time() - t_all, 2))}
    txt = write_reports(a.out, data)
    print("%s: %d of %d instructions read; %d errors, %d leads, %d notes; %.1f s -> %s" % (
        bill.label(), lt.read, lt.total, summary["error"], summary["lead"], summary["note"], time.time() - t_all, a.out))
    return 0


def lint_generic(a, bill_path, f, cc, levels, t_all):
    """Countries without a bill reader: the language-independent detector checks on the bill text only."""
    with open(bill_path, encoding="utf-8") as fh:
        meta, text = split_front(fh.read())
    f.skip("amendment, references, terms, higher law, courts", "no bill reader for country '%s' yet; only the detector modules ran" % cc)
    sys.path.insert(0, os.path.join(REPO, "pipeline", "checks", "modules"))
    lang = meta.get("language") or {"ee": "et", "gb": "en", "ie": "en", "ro": "ro", "pl": "pl", "sk": "sk", "fr": "fr", "de": "de",
                                     "it": "it", "es": "es", "pt": "pt", "nl": "nl", "hr": "hr", "si": "sl"}.get(cc, "en")
    for name in ("text", "logic", "refs", "cross"):
        try:
            mod = __import__(name)
        except Exception as e:
            f.skip("pipeline/checks/modules/%s.py" % name, "not loaded: %s" % short(str(e), 100))
            continue
        active = {k for k, c in mod.CHECKS.items() if lang in c.get("langs", []) and re.search(c["gate"], text)}
        for k, s, e, score, why in mod.scan(text, lang, "bill", "bill", "bill", cc=cc, title="", enabled=active) if active else []:
            f.add("slips", "module:%s:%s" % (name, k), "error" if score >= 90 else "lead", "%s: %s" % (mod.CHECKS[k]["name"], why), quote=text[s:e],
                  bill_quote=short(text[max(0, s - 120):e + 120]))
    items = sort_findings(f.items)
    summary = {k: sum(1 for x in items if x["severity"] == k) for k in ("error", "lead", "note")}
    data = {"tool": "lint_bill", "version": VERSION, "country": cc, "bill": {"label": os.path.basename(bill_path), "official_url": meta.get("zdroj")},
            "law": {"repository": os.path.basename(os.path.abspath(a.law)), "commit": "-", "shallow": True, "record_to": None},
            "options": {"date": a.date, "scope": a.scope, "levels": levels, "with_international": a.with_international, "with_courts": a.with_courts, "court_levels": []},
            "coverage": {"articles": 0, "instructions": 0, "instructions_read": 0, "not_read": []}, "summary": summary, "findings": items,
            "not_checked": f.not_checked, "notes": f.notes, "timing": {"total": round(time.time() - t_all, 2)}}
    write_reports(a.out, data)
    print("%s: no reader for '%s'; %d detector findings -> %s" % (os.path.basename(bill_path), cc, len(items), a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
