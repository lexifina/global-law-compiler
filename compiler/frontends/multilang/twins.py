"""Twin provisions across authentic language versions (P9, rule 4).

A twin is asserted only on a supported anchor: the act pair is a held publisher pair declared in
PAIRS (one edition per language of the same instrument, read from the publisher's folders), and
the provision carries the same publisher file name (the file name is the provision label) in both
editions. One-to-many is allowed (one French article, a Dutch and a German twin). A provision held
in one language only gets no twin. An act pair not in PAIRS is never matched (state unverified,
off). Length and number checks are reported per twin and never create or remove a twin.
Separate texts are kept: a twin row points at both files, it never merges them.
"""
from __future__ import annotations

import hashlib
import os
import re

# Held publisher pairs: (jurisdiction, instrument, {lang: folder relative to the corpus root}).
# Authentic status per language: evidence read from the held text (see AUTHENTIC); else unknown.
PAIRS = [
    ("BE", "constitution", {"fr": "constitution", "nl": "grondwet", "de": "verfassung"}),
    ("BE", "code-penal", {"fr": "code/penal", "nl": "wetboek/strafwetboek"}),
    ("BE", "cic-l2t2", {"fr": "code/instruction-criminelle/livre-2-titre-2",
                        "nl": "wetboek/strafvordering/boek-2-titel-2"}),
    ("BE", "cic-l2t3", {"fr": "code/instruction-criminelle/livre-2-titre-3",
                        "nl": "wetboek/strafvordering/boek-2-titel-3"}),
    ("BE", "cic-l2t56", {"fr": "code/instruction-criminelle/livre-2-titres-5-6",
                         "nl": "wetboek/strafvordering/boek-2-titels-5-6"}),
    ("CH", "101", {"de": "101", "fr": "101/fr", "it": "101/it", "rm": "101/rm"}),
]

# expression.authentic per (jurisdiction, instrument, lang), with the text that states it.
AUTHENTIC = {
    ("BE", "constitution", "fr"): ("authentic", "constitution/art-189.md: Le texte de la Constitution est établi en français, en néerlandais et en allemand."),
    ("BE", "constitution", "nl"): ("authentic", "grondwet/art-189.md (same article, Dutch text)"),
    ("BE", "constitution", "de"): ("authentic", "verfassung/art-189.md: Der Text der Verfassung ist in Deutsch, in Französisch und in Niederländisch festgelegt."),
    ("CH", "101", "de"): ("authentic", "SR 170.512 art-014.md al. 1: Bei Erlassen sind die drei Fassungen in gleicher Weise verbindlich"),
    ("CH", "101", "fr"): ("authentic", "SR 170.512 art. 14 al. 1 (three official languages equally binding)"),
    ("CH", "101", "it"): ("authentic", "SR 170.512 art. 14 al. 1 (three official languages equally binding)"),
}


def authentic(jur: str, inst: str, lang: str) -> str:
    """authentic / official_translation / unofficial_translation / unknown; never guessed."""
    return AUTHENTIC.get((jur, inst, lang), ("unknown", ""))[0]


NUM = re.compile(r"\d+")


def _provision_file(folder: str, name: str) -> bool:
    return (name.endswith(".md") and name != "README.md"
            and os.path.isfile(os.path.join(folder, name)))


def _prov_files(folder: str) -> list[str]:
    try:
        names = os.listdir(folder)
    except FileNotFoundError:
        return []
    return sorted(n for n in names if _provision_file(folder, n))


def _body(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    if s.startswith("# "):
        s = s.split("\n", 1)[1] if "\n" in s else ""
    return s


def checks(text_a: str, text_b: str) -> dict:
    la, lb = len(text_a), len(text_b)
    ratio = (lb / la) if la else (0.0 if lb else 1.0)
    na, nb = set(NUM.findall(text_a)), set(NUM.findall(text_b))
    return {"len_a": la, "len_b": lb, "length_ratio": round(ratio, 3),
            "length_ratio_out": not (0.5 <= ratio <= 2.0),
            "numbers_equal": na == nb}


def sha(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def pair_twins(root: str, jur: str, inst: str, folders: dict, a: str, b: str,
               with_checks: bool = True) -> list[dict]:
    """Twin rows between languages a and b of one declared pair (file-name anchor)."""
    fa, fb = os.path.join(root, folders[a]), os.path.join(root, folders[b])
    na, nb = _prov_files(fa), set(_prov_files(fb))
    rows = []
    for n in na:
        if n not in nb:
            continue
        r = {"jur": jur, "inst": inst, "a_lang": a, "a_file": folders[a] + "/" + n,
             "b_lang": b, "b_file": folders[b] + "/" + n, "state": "verified",
             "basis": "publisher_file_name"}
        if with_checks:
            r["checks"] = checks(_body(os.path.join(fa, n)), _body(os.path.join(fb, n)))
        rows.append(r)
    return rows


def all_twins(root: str, jur: str, with_checks: bool = True) -> list[dict]:
    out = []
    for j, inst, folders in PAIRS:
        if j != jur:
            continue
        langs = list(folders)
        for i, a in enumerate(langs):
            for b in langs[i + 1:]:
                out.extend(pair_twins(root, j, inst, folders, a, b, with_checks))
    return out


def lookup(jur: str, folder_a: str, folder_b: str):
    """Declared pair for two folders, or None (then any match is unverified and off)."""
    for j, inst, folders in PAIRS:
        if j == jur and folder_a in folders.values() and folder_b in folders.values():
            return inst
    return None


def predict(root: str, jur: str, a_file: str, b_file: str) -> str:
    """'verified' or 'none' or 'unverified' for one candidate pair of files (relative paths)."""
    da, fa = a_file.rsplit("/", 1)
    db, fb = b_file.rsplit("/", 1)
    if lookup(jur, da, db) is None:
        return "unverified"
    if da == db or fa != fb:
        return "none"
    if not (_provision_file(os.path.join(root, da), fa)
            and _provision_file(os.path.join(root, db), fb)):
        return "none"
    return "verified"
