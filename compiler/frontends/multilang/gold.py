"""Independent language gold: files whose language the publisher states (folder or edition).

BE: constitution/ (fr, Justel), grondwet/ (nl), verfassung/ (de, Chamber text), code/penal (fr),
wetboek/strafwetboek (nl). CH SR 101: <sr>/ art files (de), 101/fr, 101/it, 101/rm.
The sample is the first N files by sha256 of the path (fixed, reproducible); the publisher
label is the gold, the detector is scored against it."""
from __future__ import annotations

import hashlib
import os

BE = "/data/lint/corpora/belgium-law"
CH = "/data/lint/corpora/switzerland-law"
if os.path.isdir(CH + "/landesrecht/1/101"):  # layout of 17 Dec 2026 (landesrecht/<d>/<SR>/)
    CH += "/landesrecht/1"
GOLD_DIRS = {
    ("BE", "fr"): [BE + "/constitution", BE + "/code/penal"],
    ("BE", "nl"): [BE + "/grondwet", BE + "/wetboek/strafwetboek"],
    ("BE", "de"): [BE + "/verfassung"],
    ("CH", "de"): [CH + "/101"],
    ("CH", "fr"): [CH + "/101/fr"],
    ("CH", "it"): [CH + "/101/it"],
    ("CH", "rm"): [CH + "/101/rm"],
}
LANGS = {"BE": ["fr", "nl", "de"], "CH": ["de", "fr", "it", "rm"]}


def files(dirs):
    out = []
    for d in dirs:
        for n in sorted(os.listdir(d)):
            if n.startswith("art-") and n.endswith(".md"):
                out.append(os.path.join(d, n))
    return out


def body(path):
    """Text without the markdown heading line (the label is not language evidence)."""
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    if s.startswith("# "):
        s = s.split("\n", 1)[1] if "\n" in s else ""
    return s


def sample(cc, lg, n=200):
    fs = files(GOLD_DIRS[(cc, lg)])
    fs.sort(key=lambda p: hashlib.sha256(p.encode()).hexdigest())
    return fs[:n]


def act_dir(path):
    return os.path.dirname(path)


def expression_lang(path, langs):
    """Detector over the concatenated text of the act's files (the folder stands for the act)."""
    from . import lang as L
    d = act_dir(path)
    txt = "\n".join(body(os.path.join(d, n)) for n in sorted(os.listdir(d))
                     if n.startswith("art-") and n.endswith(".md"))
    return L.detect(txt, langs)[0]
