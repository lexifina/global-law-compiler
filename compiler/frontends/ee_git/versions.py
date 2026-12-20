"""Version, expression, event, publication, source and observation rows for the
Estonian git history (pilot P2). Provisional output (key_spec glc-s1-ref-v1).

Four times are kept apart and never derived from each other:
  publication  - the journal date in the Published trailer (publication/event rows);
  record       - the commit time (recorded_on, marked as a repository record);
  effective    - In-force / Version-valid-from trailers (valid_from); empty when
                 the record states none, never filled from a commit date;
  observation  - when the held history was retrieved (observed_on).
"""
from __future__ import annotations

from datetime import date
import json
import os
import re
import subprocess

from . import labels as L

PIN = "cef0007f8c4a292578f9eb76c441e86bb2605f75"   # = corpora/estonia-law HEAD
HISTORY_HEAD = "508346f889e26ef31de1ff5f6e60b2a65c6f0512"  # held clone HEAD at observation
OBSERVED_ON = "2026-12-15T17:19:00Z"               # ast-inputs/STATUS.md: clone done
KEY_SPEC = "glc-s1-ref-v1 (provisional)"
EXCLUDE_OLD = {"tartu", "muutmisaktid.csv"}
TAX = {"atkeas", "kms", "kops", "msms", "phs", "rpks", "sms", "tums"}
_TR = re.compile(r"^([A-Z][A-Za-z-]+): (.*)$")
_RT_NEW = re.compile(r"^(RT (?:I|II|III|IV)?),? ?(\d\d)\.(\d\d)\.(\d{4}), (\d+)$")
_RT_OLD = re.compile(r"^(RT(?: I| II| III| IV)?) (\d{4}), (\d+), (\d+)$")
_DATE = re.compile(r"^\d{4}-\d\d-\d\d$")


def calendar_ok(value) -> bool:
    """A day that exists in the calendar (FLAG-10114). Shape-only matches such as
    2026-02-29 or 31.04.2026 are evidence to quarantine, never a date."""
    if not isinstance(value, str) or not _DATE.fullmatch(value):   # int, None, bytes: not a date, no exception
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def git(history: str, *args: str, timeout: int = 900) -> str:
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    cmd = ["git", "-C", history, "-c", "gc.auto=0", "-c", "maintenance.auto=false", *args]
    return subprocess.run(cmd, env=env, capture_output=True, check=True,
                          timeout=timeout).stdout.decode("utf-8")


def old_paths(history: str, pin: str = PIN) -> dict:
    p = json.loads(git(history, "show", f"{pin}:data/paths.json"))["paths"]
    return {k: v for k, v in p.items() if k not in EXCLUDE_OLD}


def trailers(body: str) -> list[tuple[str, str]]:
    """Key: value lines in message order (a key may repeat: Candidate, Source)."""
    out = []
    for ln in body.split("\n"):
        m = _TR.match(ln.strip())
        if m:
            out.append((m.group(1), m.group(2).strip()))
    return out


def first(tr, key):
    for k, v in tr:
        if k == key:
            return v
    return None


def classify(subject: str, tr) -> str:
    kind = (first(tr, "Kind") or "").lower()
    if kind == "correction" or subject.startswith("Correction"):
        return "correction"
    if kind == "documentation" or subject.startswith("Layout"):
        return "layout"
    if subject.startswith("Terviktekstid"):
        return "registry"
    if kind.startswith("consolidated-version"):
        return "third_party_consolidated"
    if ": algtekst" in subject:
        return "original"
    if "terviktekst seisuga" in subject:
        return "first_consolidated"
    if "ilma muutmism" in subject:
        return "editorial"
    if first(tr, "Candidate"):
        return "same_day_unattributed"
    if "(RT " in subject:
        return "amendment"
    return "other"


def parse_rt(cite: str) -> dict | None:
    """RT I, 13.03.2019, 2 (issue date form) or RT I 2008, 24, 156 (year form)."""
    c = cite.strip()
    m = _RT_NEW.match(c)
    if m:
        if not calendar_ok(f"{m.group(4)}-{m.group(3)}-{m.group(2)}"):
            return None                       # impossible issue date: quarantined
        return {"journal": m.group(1).replace(",", "").strip(), "year": int(m.group(4)),
                "issue": None, "position": m.group(5),
                "date": f"{m.group(4)}-{m.group(3)}-{m.group(2)}"}
    m = _RT_OLD.match(c)
    if m:
        return {"journal": m.group(1).strip(), "year": int(m.group(2)),
                "issue": m.group(3), "position": m.group(4), "date": None}
    return None


def published(value: str) -> tuple[str | None, dict | None]:
    """'2019-03-13 (RT I, 13.03.2019, 2)' -> ('2019-03-13', rt dict)."""
    m = re.match(r"^(\d{4}-\d\d-\d\d)?\s*\(?([^()]*)\)?$", value.strip())
    if not m:
        return None, None
    d = m.group(1) if calendar_ok(m.group(1)) else None
    return d, parse_rt(m.group(2))


def is_provision(path: str) -> bool:
    name = path.rsplit("/", 1)[-1]
    return name == "preambul.md" or (name.startswith("para-") and name.endswith(".md"))


def map_path(path: str, olds: dict) -> str | None:
    """Current-layout path for a history path; None when outside scope."""
    top = path.split("/", 1)[0]
    if top in ("seadused", "ps"):
        return path
    if top in olds:
        return olds[top] + path[len(top):]
    return None


def act_of(cur: str) -> str:
    parts = cur.split("/")
    return "ps" if parts[0] == "ps" else parts[1]


def act_address(act: str) -> str:
    return "leg:ee/ps" if act == "ps" else f"leg:ee/seadused/{act}"


def read_log(history: str, pin: str = PIN) -> list[dict]:
    """Commits touching the statute folders, oldest first in recorded order
    (reverse of git log). Commit order is not date order: 284 inversions."""
    olds = old_paths(history, pin)
    out = git(history, "log", "--no-renames", "--name-status", "--reverse",
              "--format=%x1e%H%x1f%P%x1f%aI%x1f%cI%x1f%B%x1f", pin, "--",
              "seadused", "ps", *sorted(olds))
    commits = []
    for i, rec in enumerate(out.split("\x1e")[1:]):
        f = rec.split("\x1f")
        files = []
        for ln in f[5].strip("\n").split("\n"):
            if not ln.strip():
                continue
            st, p = ln.split("\t", 1)
            cur = map_path(p, olds)
            if cur is not None:
                files.append((st[0], p, cur))
        body = f[4].strip("\n")
        commits.append({"order": i, "sha": f[0], "parents": f[1].split(),
                        "authored": f[2], "committed": f[3],
                        "subject": body.split("\n", 1)[0], "body": body,
                        "trailers": trailers(body), "files": files})
    return commits


REPEALED = re.compile(r"^\s*\[Kehtetu[^\]]*\]\s*$")
PLACEHOLDER = re.compile(r"^\s*[–—-]+\s*$")
# Omission and struck-out notes are matched on a normalised line (lower case;
# spaces, dots, commas, no-break spaces removed; 91;/93; remnants read as
# brackets), so the attested variants (Käesolevas, Käeolevast, fused words,
# a trailing "(õ) date") are recognised (FLAG-10118). Raw lines are kept.
_SUP = "¹²³⁴⁵⁶⁷⁸⁹⁰"
_ITEM = rf"(?:\(\d+[{_SUP}]*\)|-?\d+[{_SUP}]*\))"
_RANGE = rf"(?:§-?d?\d+[{_SUP}]*(?:[-–—]+\d+[{_SUP}]*)?)"
_MARK = r"\[?kä(?:e)?s?olevas?t?tekstistväljajäetud\]?(?:\(õ\)[\d:]*)?"
OMIT_N = re.compile(rf"^(?P<item>{_ITEM})?{_RANGE}?{_MARK}$")
STRUCK_N = re.compile(rf"^(?P<item>{_ITEM})?\[väljajäetud(?:[-–—][^\]]*)?\]$")
LABEL_N = re.compile(rf"^[-–—]*(?:§-?d)?\d*[{_SUP}]*(?:[-–—]+\d+[{_SUP}]*)?(?:jagu|peatükk)?$")
OMITTED = OMIT_N
SILENT = ("omitted_by_publisher", "struck_out", "placeholder", "empty")


def _norm(line: str) -> str:
    s = line.strip().lower()
    s = re.sub(r"^(?:&#)?91;", "[", s)
    s = re.sub(r"(?:&#)?93;$", "]", s)
    return re.sub(r"[\s.,\xa0]", "", s)


def _kind(x: str) -> str:
    if REPEALED.match(x):
        return "repeal"
    n = _norm(x)
    m = OMIT_N.match(n) or STRUCK_N.match(n)
    if m:
        return ("omit" if OMIT_N.match(n) else "struck") + ("_item" if m.group("item") else "")
    return "label" if LABEL_N.match(n) else "words"


def marker_lines(rest: str) -> list[str]:
    """The exact raw lines that are publisher notes (omission, struck-out, repeal)."""
    return [x for x in rest.split("\n") if x.strip() and _kind(x) not in ("label", "words")]


def text_state(rest: str) -> str:
    """What the body says about itself. Only the publisher's [Kehtetu] mark is a
    repeal. Omission notes (FLAG-10116, variants FLAG-10118), struck-out notes
    ([Välja jäetud - RT ...]) and a bare dash (FLAG-10117) carry no status. A
    top-level note followed by other words is "mixed_marker": quarantined with
    no status, its lines kept. Operative words before a note, or item-level
    notes among operative items, leave the body as "text"."""
    lines = [x for x in rest.split("\n") if x.strip()]
    if not lines:
        return "empty"
    if all(PLACEHOLDER.match(x) for x in lines):
        return "placeholder"
    kinds = [_kind(x) for x in lines]
    marks = [k for k in kinds if k not in ("label", "words")]
    if not marks:
        return "text"
    if "words" not in kinds:
        if set(marks) == {"repeal"}:
            return "repealed"
        if "repeal" in marks:
            return "mixed_marker"
        return "struck_out" if all(k.startswith("struck") for k in marks) \
            else "omitted_by_publisher"
    first = next(i for i, k in enumerate(kinds) if k not in ("label", "words"))
    if "words" in kinds[:first] or not set(marks) & {"omit", "struck", "repeal"}:
        return "text"
    return "mixed_marker"


def blob_facts(history: str, specs: list[str]) -> dict:
    """First line and repeal marker for each 'sha:path' (one cat-file process)."""
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    p = subprocess.run(["git", "-C", history, "-c", "gc.auto=0", "cat-file", "--batch"],
                       input="\n".join(specs).encode() + b"\n", env=env,
                       capture_output=True, check=True, timeout=1800)
    data, pos, res = p.stdout, 0, {}
    for spec in specs:
        nl = data.index(b"\n", pos)
        head = data[pos:nl].split()
        pos = nl + 1
        if len(head) < 3 or head[1] != b"blob":
            res[spec] = None
            continue
        size = int(head[2])
        txt = data[pos:pos + size].decode("utf-8", "replace")
        pos += size + 1
        lines = txt.split("\n")
        rest = "\n".join(lines[1:]).strip()
        st = text_state(rest)
        res[spec] = {"first": lines[0], "blob": head[0].decode(), "bytes": size,
                     "repealed": st == "repealed", "state": st,
                     "notes": marker_lines(rest)}
    return res


ORIGIN = "https://github.com/lexifina/estonia-law.git"
LICENCE = ("statute text: not protected (Autoriõiguse seadus § 5 p 3); history, "
           "messages, tables: CC0 1.0 (repository LICENSE)")
HISTORY_KIND = {"original": "as_enacted", "first_consolidated": "consolidated_by_publisher",
                "amendment": "consolidated_by_publisher", "editorial": "consolidated_by_publisher",
                "same_day_unattributed": "consolidated_by_publisher",
                "correction": "consolidated_by_publisher",
                "third_party_consolidated": "consolidated_by_third_party"}


def instrument_of(rt: dict) -> str:
    """Opaque-free working id for a cited RT instrument (provisional, not a key)."""
    if rt["date"]:
        return f"rt:{rt['journal'].replace(' ', '_')}/{rt['date']}/{rt['position']}"
    return f"rt:{rt['journal'].replace(' ', '_')}/{rt['year']}/{rt['issue']}/{rt['position']}"


def _dated(tr, key):
    """('one', day, evidence) | ('absent'|'invalid'|'conflicting', None, evidence).
    Every value of a repeated key is read; none is chosen by its position."""
    vals = [v for k, v in tr if k == key]
    if not vals:
        return "absent", None, None
    ev = "; ".join(f"{key}: {v}" for v in vals)
    if not all(calendar_ok(v) for v in vals):
        return "invalid", None, ev
    if len(set(vals)) > 1:
        return "conflicting", None, ev
    return "one", vals[0], f"{key}: {vals[0]}"


def effective(tr) -> tuple[str | None, str, str | None]:
    """(valid_from, date_basis, evidence) for the start of the held text.
    Version-valid-from, when the record carries it, is the only source: an
    invalid or conflicting value leaves the start unknown and never falls back to
    In-force (FLAG-30103). Without it, In-force is read the same way. Never a
    commit date."""
    for key in ("Version-valid-from", "In-force"):
        st, d, ev = _dated(tr, key)
        if st == "one":
            return d, "publisher_metadata", ev
        if st != "absent":
            return None, f"{st}_metadata", ev
    return None, "none", None


def commencement(tr) -> tuple[str | None, str | None]:
    """The act's own entry into force (In-force) when the record also states a
    start of the held text (Version-valid-from) that differs from it or cannot be
    read: the commencement keeps its own support (FLAG-10115, FLAG-30103)."""
    si, v, evi = _dated(tr, "In-force")
    sw, w, _ = _dated(tr, "Version-valid-from")
    if si == "one" and sw != "absent" and (sw != "one" or v != w):
        return v, evi
    return None, None


def date_conflicts(tr) -> list[str]:
    """Keys whose repeated values disagree (all calendar days)."""
    out = []
    for key in sorted({k for k, _ in tr}):
        st, _, ev = _dated(tr, key)
        if st == "conflicting":
            out.append(ev)
    return out


def bad_dates(tr) -> list[str]:
    """Trailer values shaped like a date that are not calendar days."""
    out = []
    for k, v in tr:
        d = (v or "")[:10]
        if re.match(r"^\d{4}-\d\d-\d\d", d) and not calendar_ok(d):
            out.append(f"{k}: {v}")
    return out


def subject_cite(subject: str) -> str | None:
    m = re.search(r"\((RT [^()]*)\)\s*$", subject)
    return m.group(1) if m else None


def build(commits: list[dict], facts: dict, observed_on: str = OBSERVED_ON) -> dict:
    """All rows for the given commits. facts maps 'sha:path' -> blob_facts entry."""
    T = {k: [] for k in ("source", "expression", "version", "event", "publication",
                         "attribution", "observation", "removal",
                         "quarantine")}
    pubs, seq, attr_by_sha = {}, 0, {}
    for c in commits:
        tr, kind = c["trailers"], classify(c["subject"], c["trailers"])
        vf, basis, ev = effective(tr)
        corrects = first(tr, "Corrects")
        for bad in bad_dates(tr):
            T["quarantine"].append({"revision": c["sha"], "path": None,
                                    "reason": "invalid_calendar_date", "evidence": bad})
        for bad in date_conflicts(tr):
            T["quarantine"].append({"revision": c["sha"], "path": None,
                                    "reason": "conflicting_dates", "evidence": bad})
        src = f"git:{c['sha']}"
        T["source"].append({"source_id": src, "origin": ORIGIN, "revision": c["sha"],
                            "licence": LICENCE, "retrieved": observed_on, "pin": PIN,
                            "replaces": f"git:{corrects}" if corrects else None,
                            "replacement_kind": "correction" if corrects else None,
                            "record_kind": kind})
        acts = {}
        for st, old, cur in c["files"]:
            if is_provision(cur):
                acts.setdefault(act_of(cur), []).append((st, old, cur))
        cite = subject_cite(c["subject"])
        pd, prt = published(first(tr, "Published") or "")
        prt = prt or (parse_rt(cite) if cite else None)
        inst = instrument_of(prt) if prt else None
        if kind == "layout":
            for a, fl in acts.items():           # moves only: lineage.py handles them
                for st, old, cur in fl:
                    T["observation"].append(_obs(c, a, st, old, cur, None, observed_on,
                                                 kind, None))
            continue
        if inst and kind in ("amendment", "original"):
            # FLAG-30102: every record's publication evidence is kept, merged per
            # instrument after the walk; no record wins by its position.
            P = pubs.setdefault(inst, {"rt": prt, "dates": {}, "ev": {}, "events": {}})
            if pd:
                P["dates"].setdefault(pd, []).append(c["sha"])
            P["ev"].setdefault(first(tr, "Published") or cite, None)
            for key, ek in (("Adopted", "enacted"), ("Proclaimed", "other"),
                            ("Published", "published")):
                for k2, v in tr:
                    d = (v or "")[:10]
                    if k2 == key and v and calendar_ok(d):
                        P["events"].setdefault((ek, d), {}).setdefault(
                            f"{key}: {v}", []).append(c["sha"])
        for a, fl in sorted(acts.items()):
            seq += 1
            xid = f"x:ee:{seq:06d}"
            T["expression"].append({"expression_id": xid, "of": act_address(a), "lang": "et",
                                    "as_at": vf, "revision": c["sha"],
                                    "variant": "correction" if kind == "correction" else None,
                                    "history_kind": HISTORY_KIND.get(kind, "unknown"),
                                    "authentic": None, "tax": a in TAX})
            cf, cev = commencement(tr) if kind == "original" else (None, None)
            T["version"].append(_ver(act_address(a), "in_force", cf or vf, basis,
                                     cev or ev, c, observed_on, xid, corrects, kind))
            if kind == "correction" and corrects:
                T["attribution"].append(_attr_correction(xid, corrects, attr_by_sha))
            else:
                T["attribution"].append(_attr(xid, kind, inst, tr))
            attr_by_sha.setdefault(c["sha"], T["attribution"][-1])
            for st, old, cur in fl:
                fx = facts.get(f"{c['sha']}:{old}") if st != "D" else None
                T["observation"].append(_obs(c, a, st, old, cur, fx, observed_on, kind, xid))
                if st == "D":
                    T["removal"].append({"path": cur, "date": vf, "revision": c["sha"],
                                         "expression": xid})
                    continue
                if not fx:                       # FLAG-10113: no text, no status
                    T["quarantine"].append({"revision": c["sha"], "path": old,
                                            "reason": "missing_blob", "evidence": st})
                    continue
                ts = fx.get("state", "repealed" if fx.get("repealed") else "text")
                if ts == "mixed_marker":         # FLAG-10118: note beside other words
                    T["quarantine"].append({"revision": c["sha"], "path": old,
                                            "reason": "mixed_marker", "blob": fx.get("blob"),
                                            "evidence": "\n".join(fx.get("notes", []))})
                    continue
                if ts in SILENT:
                    continue                     # observation only: no status from it
                key, how = L.label(fx["first"], cur.rsplit("/", 1)[-1], True) if fx \
                    else (None, "unknown")
                subj = f"{act_address(a)}#par:{key}" if key else \
                    f"{act_address(a)}#unread:{cur.rsplit('/', 1)[-1]}"
                T["version"].append(_ver(subj, "repealed" if fx and fx["repealed"]
                                         else "in_force", vf, basis, ev, c, observed_on,
                                         xid, corrects, kind, how))
    _publications(T, pubs)
    return T


def _publications(T, pubs):
    """One publication row per instrument and one event row per (kind, day) with
    every record that states it. A day stated differently by several records is
    contested: each alternative is kept as a claim, none is selected, and a
    quarantine row names the dispute. A day missing in one record and stated in
    another is filled from the record that states it (basis kept)."""
    for inst in sorted(pubs):
        P, rt = pubs[inst], pubs[inst]["rt"]
        ds = sorted(P["dates"])
        if rt["date"]:
            day, st, by = rt["date"], "stated", "issue_citation"
        elif len(ds) == 1:
            day, st, by = ds[0], "stated", "Published"
        elif ds:
            day, st, by = None, "contested", "Published"
            T["quarantine"].append({"revision": None, "path": None, "subject": inst,
                                    "reason": "contested_publication_date",
                                    "evidence": "; ".join(ds)})
        else:
            day, st, by = None, "none", None
        T["publication"].append({"subject": inst, "journal": rt["journal"],
                                 "year": rt["year"], "issue": rt["issue"],
                                 "position": rt["position"], "page_from": None,
                                 "page_to": None, "date": day, "date_status": st,
                                 "date_from": by, "document": None, "kind": "original",
                                 "evidence": " | ".join(e for e in P["ev"] if e),
                                 "attested_by": sorted({x for v in P["dates"].values()
                                                        for x in v})})
        kinds = {}
        for ek, d in P["events"]:
            kinds.setdefault(ek, set()).add(d)
        for ek, d in sorted(P["events"]):
            evs = P["events"][(ek, d)]
            many = len(kinds[ek]) > 1
            T["event"].append({"subject": inst, "kind": ek, "date": d,
                               "precision": "day", "condition_raw": None,
                               "evidence": " | ".join(sorted(evs)),
                               "basis": "publisher_metadata",
                               "status": "contested" if many else "stated",
                               "attested_by": sorted({x for v in evs.values() for x in v})})
        for ek in sorted(k for k, v in kinds.items() if len(v) > 1):
            T["quarantine"].append({"revision": None, "path": None, "subject": inst,
                                    "reason": f"contested_{ek}_date",
                                    "evidence": "; ".join(sorted(kinds[ek]))})


def _ver(subject, assertion, vf, basis, ev, c, observed_on, xid, corrects, kind, how=None):
    return {"subject": subject, "assertion": assertion, "valid_from": vf, "valid_to": None,
            "applies_raw": None, "applies_from": None, "applies_to": None,
            "recorded_on": c["committed"], "recorded_kind": "repository_commit",
            "authored_on": c["authored"], "observed_on": observed_on,
            "date_basis": basis, "evidence": ev, "basis": "publisher_markup",
            "expression": xid, "revision": c["sha"], "order": c["order"],
            "supersedes_record": corrects, "record_kind": kind, "label_source": how}


def _attr(xid, kind, inst, tr):
    """Which act made this text. Editorial changes credit no act; same-day
    candidates leave the act unknown and keep every candidate."""
    cands = [v for k, v in tr if k == "Candidate"]
    if kind == "editorial":
        return {"expression": xid, "status": "no_act", "act": None, "candidates": [],
                "evidence": "muudatus ilma muutmismärketa", "inherits_from": None}
    if kind == "same_day_unattributed" or len(cands) > 1:
        return {"expression": xid, "status": "unknown", "act": None, "candidates": cands,
                "evidence": "Candidate", "inherits_from": None}
    if inst:
        return {"expression": xid, "status": "stated", "act": inst, "candidates": [],
                "evidence": "Published/subject", "inherits_from": None}
    return {"expression": xid, "status": "unknown", "act": None, "candidates": cands,
            "evidence": None, "inherits_from": None}


def _attr_correction(xid, corrects, attr_by_sha):
    """A correction re-records an earlier commit: it takes that record's
    attribution unchanged (status, act, candidates) and names it. A corrected
    record outside the read range leaves the act unknown."""
    full = [k for k in attr_by_sha if k.startswith(corrects)]
    base = attr_by_sha.get(full[0]) if len(full) == 1 else None
    if base is None:
        return {"expression": xid, "status": "unknown", "act": None, "candidates": [],
                "evidence": f"Corrects: {corrects} (not in range)", "inherits_from": None}
    return {"expression": xid, "status": base["status"], "act": base["act"],
            "candidates": list(base["candidates"]), "evidence": f"Corrects: {corrects}",
            "inherits_from": full[0]}


def _obs(c, act, st, old, cur, fx, observed_on, kind, xid):
    """One row per (path, commit): the dated change as the repository records it."""
    return {"act": act, "path": cur, "history_path": old, "change": st,
            "revision": c["sha"], "order": c["order"], "recorded_on": c["committed"],
            "observed_on": observed_on, "record_kind": kind, "expression": xid,
            "blob": fx["blob"] if fx else None,
            "first_line": fx["first"] if fx else None,
            "text_state": (fx.get("state") or ("repealed" if fx.get("repealed") else "text"))
            if fx else None, "notes": fx.get("notes", []) if fx else [],
            "tax": act in TAX}


def run(history: str, pin: str = PIN) -> tuple[list[dict], dict]:
    commits = read_log(history, pin)
    specs = [f"{c['sha']}:{old}" for c in commits for st, old, cur in c["files"]
             if st != "D" and is_provision(cur)]
    facts = blob_facts(history, specs)
    return commits, build(commits, facts)
