"""Provision keys and labels for the Swiss federal collection (one file per provision).

Source layout (corpus switzerland-law): <SR>/<stem>.md, language versions of SR 101 under
<SR>/<lang>/<stem>.md, and <SR>/README.md with a table "| [Art. X](file.md) | heading | ...".
The file name is unique inside its folder, so the key is read from the file name; the label is
read from the README link text, else from the file's first heading. Language is read from the
folder (publisher path), default de. A counted suffix ~N is given only when two files of one
expression still map to one key after the language, quotation and annex scope rules.
"""
from __future__ import annotations
import re
from collections import defaultdict

from .labels import LATIN

KINDS = {"art", "lvl", "part", "chap", "sec", "disp"}
LANG_DIRS = {"de", "fr", "it", "rm", "en"}
ROW = re.compile(r"^\|\s*\[(?P<lab>[^\]]*)\]\((?P<file>[^)]+\.md)\)\s*\|\s*(?P<head>[^|]*)\|")
CH_LATIN = LATIN + "|tredecies"
RANGE = re.compile(r"^Art\.\s*\d+[a-z]*\s+bis\s+\d")
LAT = re.compile(r"^(?:%s)$" % CH_LATIN)
APP = re.compile(r"^(?P<pre>[0-9]+[a-z]*)-art_(?P<n>[0-9a-z_]+)$")
HEAD = re.compile(r"^#\s+(?P<h>.+)$")
HLAB = re.compile(r"^Art\.\s*(?P<lab>\d+[a-z]*(?:\s?(?i:%s)(?=[A-ZÄÖÜ\s]|$)(?!\s*\d))?)" % CH_LATIN)  # "Art. 5 bis 7": a range


def readme_rows(text: str) -> dict:
    """file name -> (link text, heading, row order)."""
    out = {}
    for i, line in enumerate(text.splitlines()):
        m = ROW.match(line)
        if m:
            out.setdefault(m["file"], (m["lab"].strip(), m["head"].strip(), i))
    return out


def _value(toks: list[str], kind: str) -> str:
    """Join the value tokens of one level: digits and Roman numerals keep '.', letters and
    Latin multipliers are glued to the number before them (art-80-d-duodecies -> 80dduodecies)."""
    parts: list[str] = []
    for i, t in enumerate(toks):
        if i == 0:
            t = re.sub(r"^0+(?=\d)", "", t)   # art-001 -> 1; later parts keep their zeros (16.03a)
        if parts and (LAT.match(t) or (len(t) == 1 and t.isalpha())):
            parts[-1] += t
        else:
            parts.append(t)
    return ".".join(parts)


def stem_key(stem: str) -> tuple[str, str | None]:
    """Key from a file stem; second value is the scope ('app' for a second article sequence)."""
    if stem == "praeambel":
        return "preamble", None
    if stem == "text":
        return "text", None
    m = APP.match(stem)
    if m:
        return "art:" + _value(re.split(r"[-_]", m["n"]), "art"), "app"
    toks = stem.split("-")
    if toks[0] not in KINDS:
        return "x:" + stem, None
    levels, cur = [], None
    for t in toks:
        if t in KINDS and (cur is None or cur[1]):
            cur = (t, [])
            levels.append(cur)
        else:
            cur[1].append(t)
    return "/".join("%s:%s" % (k, _value(v, k)) for k, v in levels), None


SLASH_SUF = re.compile(r"\s?(?i:%s)/" % CH_LATIN)


def head_label(first_line: str) -> str | None:
    m = HEAD.match(first_line or "")
    if not m:
        return None
    h = m["h"].strip()
    if RANGE.match(h):
        return h[:80]          # "Art. 5 bis 7": a grouped heading, kept as printed
    hm = HLAB.match(h)
    if hm and (h[hm.end():hm.end() + 1] in ("/",) + tuple("abcdefghijklmnopqrstuvwxyz0123456789")
               or SLASH_SUF.match(h, hm.end())):
        return None            # "Art. 1er bis/2": a form not read here; never a shorter prefix
    return ("Art. " + hm["lab"]) if hm else h[:80]


def norm(lab: str) -> str:
    return re.sub(r"\s+", "", lab.replace("Art.", "")).lower()


def act_keys(act: str, files: list[str], readme: str = "", first_lines: dict | None = None,
             pinned: dict | None = None) -> list[dict]:
    """files: paths relative to the act folder (e.g. 'art-001.md', 'fr/art-001.md').

    pinned: optional {stem file name: "app" | "main"} from an earlier expression of the act. A
    stem pinned "app" stays in the second sequence when the main article that justified it is
    gone (repeal); a stem whose evidence now contradicts its pin is quarantined: it keeps the
    pinned scope and is marked r["identity_pending"] = "scope_changed" (no silent re-match)."""
    rows = readme_rows(readme)
    first_lines = first_lines or {}
    out, app = [], []
    for f in files:
        parts = f.split("/")
        lang = parts[0] if len(parts) == 2 and parts[0] in LANG_DIRS else "de"
        stem = parts[-1][:-3]
        key, scope = stem_key(stem)
        lab_src, label = None, None
        if f in rows and rows[f][0]:
            label, lab_src = rows[f][0], "readme"
        hl = head_label(first_lines.get(f, ""))
        if scope == "app" or label is None:
            # second sequences: the heading carries the article's own number (7-art_7.md is Art. 13)
            if hl and hl.startswith("Art. "):
                key = "art:" + norm(hl)
                label, lab_src = hl, "heading"
            elif label is None:
                label, lab_src = hl, ("heading" if hl else None)
        elif hl and hl.startswith("Art. ") and label.startswith("Art. ") and norm(hl) != norm(label) \
                and norm(hl).startswith(norm(label)):
            # source README shortens a Latin multiplier the heading states (126z vs 126z tredecies)
            label, lab_src = hl, "heading"
        if scope == "app":
            app.append(len(out))
        out.append({"act": act, "file": f, "key": key, "label": label, "label_source": lab_src,
                    "lang": lang, "scope": scope, "suffix": None})
    # Scope of a second-sequence file is decided once per file stem for the whole act, from the
    # article numbers of the main sequence in ANY language: a missing translation of the main
    # article must not move the same stem to a different provision in that language.
    by_stem = defaultdict(list)
    for i in app:
        by_stem[out[i]["file"].split("/")[-1]].append(out[i])
    main = {r["key"] for r in out if r["scope"] is None}
    pinned = pinned or {}
    for stem, rs in by_stem.items():
        heads = {r["key"] for r in rs if r["label_source"] == "heading"}
        if len(heads) > 1:
            # language versions disagree on the article's own number: keep the file-name number
            # and the second-sequence scope, and record the ambiguity (no silent match)
            base = stem_key(stem[:-3])[0]
            for r in rs:
                r["key"], r["ambiguous"] = base, sorted(heads)
            key = base
        else:
            key = heads.pop() if heads else rs[0]["key"]
            for r in rs:
                r["key"] = key
        to_app = key in main or len(heads) > 1
        pin = pinned.get(stem)
        if pin in ("app", "main") and pin != ("app" if to_app else "main"):
            # evidence changed since the pinned expression (e.g. main article repealed and its
            # file withdrawn): keep the pinned scope and hold the identity for review
            to_app = pin == "app"
            for r in rs:
                r["identity_pending"] = "scope_changed"
        for r in rs:
            if to_app:
                r["key"] = "app/" + key   # second article sequence (protocol, implementing part)
            else:
                r["scope"] = None         # its own number is free in the main sequence
    # A second-sequence key reached from two different file stems (different parents, e.g. two
    # annexes each with an Art. 1) must not join across languages: qualify it by the stem prefix.
    stems_of = defaultdict(set)
    for i in app:
        stems_of[out[i]["key"]].add(out[i]["file"].split("/")[-1])
    for i in app:
        r = out[i]
        st = r["file"].split("/")[-1]
        if len(stems_of[r["key"]]) > 1:
            pre = APP.match(st[:-3])["pre"]
            r["ambiguous"] = sorted(r.get("ambiguous", []) + sorted(stems_of[r["key"]]))
            r["key"] = r["key"].replace("app/", "app/%s/" % pre, 1) if r["key"].startswith("app/") \
                else "app/%s/%s" % (pre, r["key"])
    groups = defaultdict(list)
    for r in out:
        groups[(r["lang"], r["key"])].append(r)
    used = set(groups)                     # literal keys are reserved before any suffix
    for lk in sorted(groups):
        g = groups[lk]
        if len(g) > 1:
            g.sort(key=lambda r: (rows.get(r["file"], ("", "", 10**9))[2], r["file"]))
            i = 2
            for r in g[1:]:
                while (lk[0], "%s~%d" % (lk[1], i)) in used:
                    i += 1
                r["suffix"] = i
                r["key"] = "%s~%d" % (lk[1], i)
                used.add((lk[0], r["key"]))
    return out
