"""Version records of the Japanese law repository (pilot P5) from commit metadata.

Input: one row per commit of the held history (main, oldest first) with the fields
sha parents authored committed kind in_force corrects supersedes revision act_path
reason source consolidated files subject (jp-history-meta.tsv, read from git log).
Historical blobs are not held, so rows come from commit metadata only.

Rules (decision P5):
- Every commit is one source record (source_id "git:<sha>"); nothing is overwritten.
- Every dated correction is its own version record: the corrected period
  (valid_from / valid_to, from "Corrects: <law_id> A..B") is kept apart from the
  date it was recorded (recorded_on = commit time). An open range "A.." has
  valid_to None.
- A commit whose time equals its author time and lies before the repository's
  recording run is back-dated (day-law rows): its commit time is not a recording
  date, so recorded_on is None, date_basis "commit_backdated" and the time is kept
  in committed_raw.
- supersedes_record names the record a correction replaces (Supersedes trailer);
  "none" means no earlier record of that period was in the repository.
"""
from __future__ import annotations

import gzip
import re

ORIGIN = "https://github.com/lexifina/japan-law.git"
PIN = "b4469f0c4b0a0aaf4b60d7bb9ce1b40783d3b02d"      # held tip tree (corpora/japan-law)
HISTORY_HEAD = "2bc61c1"                               # main head of the metadata digest
OBSERVED_ON = "2026-12-15T20:00:00Z"                   # approximate staging time (stated as such)
LICENCE = ("statute text: not protected (著作権法第十三条第一号); source e-Gov 法令検索 under "
           "PDL1.0, 出典：e-Gov 法令検索（https://laws.e-gov.go.jp）、PDL1.0; history and "
           "tables CC0 1.0 (repository LICENSE)")
HOLDING = "corpora/japan-law"
MEDIA = "text/markdown"
RECORDING_RUN = "2026-10-01"
COLS = tuple(("sha parents authored committed kind in_force corrects supersedes revision act_path "
        "reason source consolidated files subject").split())
HISTORY_KIND = {"correction": "consolidated_by_publisher", "baseline": "consolidated_by_publisher",
                "day_law": "consolidated_by_publisher", "documentation": None}
_CORR = re.compile(r"^(?P<law>\S+) (?P<a>\d{4}-\d\d-\d\d)\.\.(?P<b>\d{4}-\d\d-\d\d)?$")
_DAY = re.compile(r"^\d{4}-\d\d-\d\d$")
_SHA = re.compile(r"^[0-9a-f]{40}$")


def read_meta(path: str) -> list[dict]:
    op = gzip.open if path.endswith(".gz") else open
    rows = []
    with op(path, "rt", encoding="utf-8") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        assert tuple(head) == COLS, head
        for i, line in enumerate(fh):
            v = line.rstrip("\n").split("\t")
            assert len(v) == len(COLS), (i, len(v))
            r = dict(zip(COLS, v))
            r["files"] = [f for f in r["files"].split("\x1d") if f]
            r["order"] = i
            rows.append(r)
    return rows


def law_of(c: dict) -> str | None:
    """The law ID a commit is about: act_path, else the e-Gov revision ID's first part."""
    if c.get("act_path"):
        return c["act_path"].split()[0]
    rev = c.get("revision") or ""
    return rev.split("_")[0] if "_" in rev else None


def act_address(law_id: str) -> str:
    return f"leg:jp/{law_id}"


def kind_of(c: dict) -> str:
    k = c.get("kind") or ""
    if k:
        return k
    return "day_law" if c.get("revision") else "tooling"


def backdated(c: dict) -> bool:
    return c["committed"] == c["authored"] and c["committed"][:10] < RECORDING_RUN


def corrected_period(c: dict) -> tuple[str | None, str | None, str | None]:
    """(law_id, from, to) of a Corrects trailer; to is None for an open range."""
    m = _CORR.fullmatch(c.get("corrects") or "")
    if not m:
        return None, None, None
    return m["law"], m["a"], m["b"]


def valid_interval(a, b):
    from datetime import date
    try:
        start = date.fromisoformat(a)
        return b is None or start <= date.fromisoformat(b)
    except ValueError:
        return False


def build(commits: list[dict], observed_on: str = OBSERVED_ON) -> dict:
    T = {k: [] for k in ("source", "expression", "version", "quarantine")}
    shas = {c["sha"] for c in commits}
    seq = 0
    for c in commits:
        kind = kind_of(c)
        sup = c.get("supersedes") or ""
        sup = sup if _SHA.match(sup) else None
        if sup and sup not in shas:
            T["quarantine"].append({"revision": c["sha"], "reason": "supersedes_not_in_history",
                                    "evidence": sup})
        T["source"].append({"source_id": "git:" + c["sha"], "origin": ORIGIN, "revision": c["sha"],
                            "parents": c["parents"].split() if c["parents"] else [],
                            "licence": LICENCE, "retrieved": observed_on, "pin": PIN,
                            "history_head": HISTORY_HEAD,
                            "replaces": "git:" + sup if sup else None,
                            "replacement_kind": "correction" if sup else None,
                            "record_kind": kind, "egov_revision": c.get("revision") or None,
                            "egov_source": c.get("source") or None,
                            "egov_consolidated": c.get("consolidated") or None,
                            "files_changed": len(c["files"]), "subject": c.get("subject")})
        law = law_of(c)
        if kind in ("documentation", "tooling") or not law:
            continue
        seq += 1
        xid = f"x:jp:{seq:06d}"
        cl, vf, vt = corrected_period(c)
        if kind == "correction":
            if cl is None:
                T["quarantine"].append({"revision": c["sha"], "reason": "correction_without_period",
                                        "evidence": c.get("corrects")})
                continue
            elif not valid_interval(vf, vt):
                T["quarantine"].append({"revision": c["sha"], "reason": "invalid_period",
                                        "evidence": c.get("corrects")})
                continue
            elif cl != law:
                T["quarantine"].append({"revision": c["sha"], "reason": "corrects_other_law",
                                        "evidence": f"{cl} vs {law}"})
                continue
            if vf and c.get("in_force") and c["in_force"] != vf:
                T["quarantine"].append({"revision": c["sha"], "reason": "in_force_not_period_start",
                                        "evidence": f"{c['in_force']} vs {vf}"})
        else:
            vf = c.get("in_force") or None
            if vf and (not _DAY.fullmatch(vf) or not valid_interval(vf, None)):
                T["quarantine"].append({"revision": c["sha"], "reason": "invalid_in_force",
                                        "evidence": vf})
                continue
        bd = backdated(c)
        T["expression"].append({"expression_id": xid, "of": act_address(law), "lang": "ja",
                                "as_at": vf, "revision": c["sha"],
                                "egov_revision": c.get("revision") or None,
                                "variant": "correction" if kind == "correction" else None,
                                "history_kind": HISTORY_KIND.get(kind, "unknown"),
                                "authentic": None})
        T["version"].append({
            "subject": act_address(law), "assertion": "text_in_force",
            "valid_from": vf, "valid_to": vt if kind == "correction" else None,
            "period_raw": c.get("corrects") or None,
            "applies_raw": None, "applies_from": None, "applies_to": None,
            "recorded_on": None if bd else c["committed"],
            "recorded_kind": "repository_commit",
            "committed_raw": c["committed"], "authored_on": c["authored"],
            "observed_on": observed_on,
            "date_basis": "commit_backdated" if bd else "commit_time",
            "evidence": c.get("reason") or c.get("subject"), "basis": "publisher_markup",
            "expression": xid, "revision": c["sha"], "order": c["order"],
            "supersedes_record": "git:" + sup if sup else None,
            "record_kind": kind, "files": c["files"]})
    return T


def reconcile(commits: list[dict], T: dict) -> dict:
    """Counts that must agree: one source per commit, one version per correction."""
    kinds = {}
    for c in commits:
        kinds[kind_of(c)] = kinds.get(kind_of(c), 0) + 1
    vk = {}
    for v in T["version"]:
        vk[v["record_kind"]] = vk.get(v["record_kind"], 0) + 1
    srcs = {s["source_id"] for s in T["source"]}
    corr_recs = {(v["revision"]) for v in T["version"] if v["record_kind"] == "correction"}
    held_rev = {q["revision"] for q in T["quarantine"]
                if q["reason"] in ("correction_without_period", "invalid_period", "corrects_other_law")}
    withheld = {c["sha"] for c in commits if kind_of(c) == "correction" and c["sha"] in held_rev}
    return {"commits": len(commits), "sources": len(T["source"]),
            "sources_unique": len(srcs) == len(T["source"]) == len(commits),
            "kinds": kinds, "versions_by_kind": vk,
            "corrections_withheld": len(withheld),
            "corrections_separate": vk.get("correction", 0) + len(withheld) == kinds.get("correction", 0)
            and vk.get("correction", 0) == len(corr_recs) and not (withheld & corr_recs),
            "corrections_dates_separate": sum(1 for v in T["version"] if v["record_kind"] == "correction"
                                              and v["recorded_on"] and v["valid_from"]
                                              and v["recorded_on"][:10] != v["valid_from"]),
            "quarantine": len(T["quarantine"])}
