"""The two held multilingual repositories (Belgium, Switzerland) at their pins.

One place for the pins, licences, origins, which files are provisions, which act folder a
file belongs to, and which language its expression carries (Rule 4: BCP 47 tag or "und";
publisher path first, then the collection's language, then the detector; authentic status
only from twins.AUTHENTIC, never guessed).
"""
from __future__ import annotations

import os
import re

from . import lang as G
from . import twins as T

JUR = {
    "BE": dict(
        pin="e8cd25c79c43ecba00a96c817c8ed19cb209c485", observed_on="2026-12-10T17:22:14Z",
        origin="https://github.com/lexifina/belgium-law.git",
        holding="ast-inputs/belgium-law.git", prefix="p:be-", langs=("fr", "nl", "de"),
        licence="official acts not protected by copyright (Code de droit economique art. XI.172 "
                "para. 2); compilation from Justel, released CC0",
        history_env="GLC_BE_HISTORY"),
    "CH": dict(
        pin="2f6f09f6a01d159b7230c77ac86a4a388d627d4d", observed_on="2026-12-11T13:34:39Z",
        origin="https://github.com/lexifina/switzerland-law.git",
        # held on the lint server as a work tree whose HEAD is the pin (no bare staging clone)
        holding="corpora/switzerland-law", prefix="p:ch-", langs=("de", "fr", "it", "rm"),
        licence="enactments not protected by copyright (URG art. 5 para. 1 let. a, SR 231.1); "
                "compilation released CC0",
        history_env="GLC_CH_HISTORY"),
}
BE_SKIP_TOP = {"caselaw", "data", "drafts", "tools", "visualisations", "vulnerabilities"}
CH_SKIP_TOP = {"tools", "data", "visualisations", "vulnerabilities"}
# switzerland-law layout of 17 Dec 2026: landesrecht/<d>/<SR>/ and internationales-recht/<0.d>/<SR>/ (its STRUCTURE.md).
# Paths are read in the layout-free form <SR>/... (the form at pin 2f6f09f6), so act, work and rendering ids do not
# depend on the layout; the repository path is kept for the acquisition record (real_path).
CH_LAYOUT_TOP = {"landesrecht", "internationales-recht"}
_REAL: dict = {}


def logical_path(jur: str, path: str) -> str:
    """CH: landesrecht/8/822.11/art-001.md -> 822.11/art-001.md (any other path unchanged)."""
    if jur == "CH":
        parts = path.split("/")
        if len(parts) >= 4 and parts[0] in CH_LAYOUT_TOP:
            return "/".join(parts[2:])
    return path


def bind_real(jur: str, pairs) -> None:
    """Record layout-free -> repository path for the listing at the pin ((layout-free, repository) pairs)."""
    _REAL[jur] = {lg: rp for lg, rp in pairs if lg != rp}


def real_path(jur: str, path: str) -> str:
    return _REAL.get(jur, {}).get(path, path)
README = {"README.md", "README.en.md"}
# collections whose language is fixed by the publisher's folder (BE articles per file)
BE_COLLECTION = {"constitution": "fr", "code": "fr", "grondwet": "nl", "wetboek": "nl", "verfassung": "de"}
CH_LANG_DIRS = {"fr", "it", "rm"}
BE_TEXT = {"text.md", "texte.md"}


def history(jur: str, default: str) -> str:
    return os.environ.get(JUR[jur]["history_env"], default)


def is_provision(jur: str, path: str) -> bool:
    parts = path.split("/")
    if not path.endswith(".md") or len(parts) < 2 or parts[-1] in README:
        return False
    if jur == "BE":
        return parts[0] not in BE_SKIP_TOP
    return parts[0] not in CH_SKIP_TOP


def kind(jur: str, path: str) -> str:
    """BE: "text" (whole act in one file) or "art" (one article per file); CH: "art"."""
    if jur == "BE" and path.rsplit("/", 1)[-1] in BE_TEXT:
        return "text"
    return "art"


def act_of(jur: str, path: str, readme_dirs=frozenset()) -> str:
    """Act folder (repository path). BE text: its own folder. BE article file: nearest
    ancestor folder holding a README.md (code/ancien-civil/art-0001-0499/art-001.md ->
    code/ancien-civil), else its folder. CH: the SR folder (language subfolder removed)."""
    parts = path.split("/")[:-1]
    if jur == "CH":
        if len(parts) >= 2 and parts[-1] in CH_LANG_DIRS:
            parts = parts[:-1]
        return "/".join(parts)
    if kind(jur, path) == "text":
        return "/".join(parts)
    for n in range(len(parts), 0, -1):
        d = "/".join(parts[:n])
        if d in readme_dirs:
            return d
    return "/".join(parts)


def act_address(jur: str, act: str) -> str:
    return "w:%s:%s" % (jur.lower(), act)


_ANCHORS: dict = {}


def bind_listing(jur: str, paths) -> None:
    """Record, per declared pair (twins.PAIRS) whose language folders are whole acts, the file
    names present in every language folder at the pin. work_of uses it."""
    files: dict = {}
    for p in paths:
        d, _, n = p.rpartition("/")
        files.setdefault(d, set()).add(n)
    out = {}
    for j, inst, folders in T.PAIRS:
        if j != jur:
            continue
        sets = [{n for n in files.get(f, ()) if n.endswith(".md") and n not in README}
                for f in folders.values()]
        out[inst] = (set(folders.values()), set.intersection(*sets) if sets else set())
    _ANCHORS[jur] = out


def work_of(jur: str, act: str, path: str) -> tuple[str, str | None]:
    """(work, pending). One work for the language editions of a declared instrument only where
    the file is directly in a language folder that is the act itself and its file-name anchor
    is present in every language folder of the pair (all three for the BE constitution);
    otherwise the act folder's own work, with pending "no_common_anchor" when the file lies in
    a declared folder but an anchor is missing. CH: the SR folder is already common."""
    if jur != "BE":
        return act_address(jur, act), None
    d, _, n = path.rpartition("/")
    for inst, (dirs, common) in _ANCHORS.get(jur, {}).items():
        if d in dirs and d == act:
            if n in common:
                return "w:%s:%s" % (jur.lower(), inst), None
            return act_address(jur, act), "no_common_anchor"
    return act_address(jur, act), None


def instrument(jur: str, act: str) -> str:
    """Name used by twins.AUTHENTIC: BE top collection for the constitution's three
    collections, CH SR number."""
    if jur == "BE":
        top = act.split("/")[0]
        return "constitution" if top in ("constitution", "grondwet", "verfassung") else act
    return act


def expr_lang(jur: str, path: str, body: str) -> dict:
    """Expression language with its basis (lang.label)."""
    parts = path.split("/")
    langs = JUR[jur]["langs"]
    if jur == "CH":
        pub = parts[-2] if len(parts) >= 3 and parts[-2] in CH_LANG_DIRS else None
        return G.label(body, langs, publisher=pub, collection=None if pub else "de")
    col = BE_COLLECTION.get(parts[0]) if kind(jur, path) == "art" else None
    return G.label(body, langs, collection=col)


def expression(jur: str, lg: str) -> str:
    return "x:%s:pin:%s:%s" % (jur.lower(), JUR[jur]["pin"][:12], lg)


def authentic(jur: str, act: str, lg: str) -> str:
    return T.authentic(jur, instrument(jur, act), lg)


REPEALED = re.compile(r"^\(?\s*(?:Abrog[ée]e?s?|Opgeheven|Aufgehoben|Abrogat[oaie]|Abrogà|Abolì)"
                      r"\s*\)?\s*\.?\s*$", re.I)


def text_state(body: str) -> str:
    """"empty", "repealed" (the body is only a repeal marker) or "text"."""
    b = "\n".join(x for x in body.split("\n") if x.strip()).strip()
    if not b:
        return "empty"
    if REPEALED.match(b):
        return "repealed"
    return "text"


def default_guard(path, data=None):
    """Every provision file is emitted. Tax acts are not routed to the tax profile in this
    pilot (no held mapping of BE/CH tax acts to the tax effort's trees): noted in the manifest."""
    return "emit", None
