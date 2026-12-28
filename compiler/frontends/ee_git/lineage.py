"""Lineage rows for the Estonian git history (pilot P2, table 10).

A row links a provision at one date to the provision at the next, with a
relation from the closed list (same, text_changed, renumbered_from, moved_from,
split_from, merged_into, new, gone, unknown), the two dates, the source of the
link and a confidence. Sources here are text comparison of two held versions
(content key equality, line coverage) and the repository layout record. The
held history carries no publisher renumbering marks, so none is claimed.

Rules:
  - a body that states no status (omission note, struck-out note, dash, empty,
    mixed note) is no content evidence: a label change between such bodies is
    "unknown" with a candidate relation, low confidence, never re-attached;
  - commit dates are records only: from_date and to_date are the effective
    dates of the two versions (None when the record states none);
  - a file-name change with the same printed label is "same" (the address is the
    label, not the path).
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess

from . import labels as L
from . import versions as V

RELATIONS = ("same", "text_changed", "renumbered_from", "moved_from", "split_from",
             "merged_into", "new", "gone", "unknown")
# Bodies that are no evidence of identity: they state no status, or carry only
# the publisher's repeal mark, which is the same words in every repealed section.
NO_CONTENT = set(V.SILENT) | {"mixed_marker", "repealed"}
SHORT = 120              # a body under this many characters is weak evidence
SPLIT_SHARE = 0.8        # old lines covered by the new parts together
PART_SHARE = 0.2         # each part takes at least this share of the old lines


def _nl(x: str) -> str:
    return re.sub(r"\s+", " ", x.strip())


_SPL = re.compile(r"(?<=[.;:])\s+|\n+")
_PREFIX = re.compile(r"^\(\d+\w*\)\s*|^\d+\)\s*")
_NOTE = re.compile(r"\[RT I[^\]]*\]")
# a line inside a body that reads as a section heading (number, dot, words)
_EMB = re.compile(r"^[^\w\s]{0,4}\s*(?:§\s*)?(\d+)([" + L.SUPCLS + r"]*)\.\s+\w", re.M)
# sentence forms shared by many sections (penalty clauses, open lead-ins)
_SHARED = re.compile(r"karistatakse rahatrahviga|–$")
SENT_MIN = 30


def _sentences(rest: str) -> dict:
    """Sentence keys of a body with their lengths: item and subsection numbers
    and publication notes removed, sentences under SENT_MIN characters, notes
    and shared clause forms left out."""
    out = {}
    for x in _SPL.split(rest):
        x = _NOTE.sub("", _PREFIX.sub("", x.strip())).strip()
        x = _nl(x)
        if len(x) >= SENT_MIN and not x.startswith("[") and not _SHARED.search(x):
            out[hashlib.sha1(x.encode()).hexdigest()[:12]] = len(x)
    return out


def content(text: str) -> dict:
    """Heading, content key of the body (heading excluded), line keys, sentence
    keys and the section numbers printed as headings inside the body."""
    lines = text.split("\n")
    rest = "\n".join(lines[1:]).strip()
    body = [_nl(x) for x in rest.split("\n") if x.strip()]
    h = lambda s: hashlib.sha1(s.encode()).hexdigest()[:12]
    emb = frozenset(m.group(1) + ("_" + "".join(L.SUP[c] for c in m.group(2))
                                  if m.group(2) else "") for m in _EMB.finditer(rest))
    return {"first": lines[0], "state": V.text_state(rest),
            "body_key": h("\n".join(body)), "lines": tuple(h(x) for x in body),
            "chars": sum(len(x) for x in body), "sents": _sentences(rest), "emb": emb}


def cat(history: str, specs: list[str]) -> dict:
    """(blob id, bytes) of each 'revision:path' (one cat-file process); None when unreadable."""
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
        res[spec] = head[0].decode(), data[pos:pos + size]
        pos += size + 1
    return res


def content_facts(history: str, specs: list[str]) -> dict:
    """content() for each 'sha:path'; None when unreadable."""
    return {spec: got and dict(content(got[1].decode("utf-8", "replace")), blob=got[0])
            for spec, got in cat(history, specs).items()}


def _key(fx: dict, path: str):
    k, _ = L.label(fx["first"], path.rsplit("/", 1)[-1], False)   # heading only
    return k


def _span(k):
    """Numeric span of a key for overlap tests: '51..53' -> (51, 53); '38_1' -> (38, 38)."""
    if k is None or k == L.PREAMBLE:
        return None
    a, _, b = k.partition("..")
    f = lambda s: int(s.split("_")[0])
    return (f(a), f(b) if b else f(a))


def _overlap(k1, k2) -> bool:
    s, t = _span(k1), _span(k2)
    return bool(s and t and s[0] <= t[1] and t[0] <= s[1])


def _candidate(k1, k2) -> str | None:
    """Shape of a label change between bodies with no content evidence."""
    if k1 is None or k2 is None:
        return None
    if L.PREAMBLE in (k1, k2):
        return "unknown"
    r1, r2 = ".." in k1, ".." in k2
    if _overlap(k1, k2):
        if r1 and not r2:
            return "split_from"
        if r2 and not r1:
            return "merged_into"
        if r1 and r2:
            return "split_from" if _span(k2)[1] - _span(k2)[0] < _span(k1)[1] - _span(k1)[0] \
                else "merged_into"
    return "renumbered_from"


def _row(act, old, new, rel, src, conf, frm, to, c, cand=None, note=None):
    return {"act": act, "from_path": old[0] if old else None,
            "from_key": old[1] if old else None, "to_path": new[0] if new else None,
            "to_key": new[1] if new else None, "relation": rel, "candidate": cand,
            "from_date": frm, "to_date": to, "source": src, "confidence": conf,
            "revision": c["sha"], "order": c["order"], "recorded_on": c["committed"],
            "planted": False, "note": note, "bytes_equal": None}


def _bytes(r, fa, fb):
    """Byte identity of the two blobs, kept apart from the normalised comparison
    behind same/text_changed; None when either blob is not held."""
    a, b = (fa or {}).get("blob"), (fb or {}).get("blob")
    r["bytes_equal"] = (a == b) if a and b else None
    return r


def _same_text(fx, fx2) -> bool:
    """Equal heading line and equal body content key."""
    return (fx["body_key"], fx["first"]) == (fx2["body_key"], fx2["first"])


def _has_text(fx) -> bool:
    return bool(fx) and fx["state"] not in NO_CONTENT and bool(fx["lines"])


def _cover(old_fx, parts) -> tuple[float, list[float]]:
    """Share of the old body lines found in all parts, and in each part."""
    o = set(old_fx["lines"])
    if not o:
        return 0.0, []
    each = [len(o & set(p["lines"])) / len(o) for p in parts]
    allp = set().union(*(set(p["lines"]) for p in parts)) if parts else set()
    return len(o & allp) / len(o), each


def pair_commit(act, gone, born, c, last_date, to_date):
    """Link deleted (path, key, fx) to added (path, key, fx) inside one commit."""
    rows, used_g, used_b = [], set(), set()
    # 0. one current path deleted and added (layout moves map both to it)
    where = {b[0]: j for j, b in enumerate(born)}
    for i, (p, k, fx) in enumerate(gone):
        j = where.get(p)
        if j is None or j in used_b:
            continue
        q, k2, fx2 = born[j]
        if fx is None or k is None or k != k2:
            rel, conf = "unknown", "low"
        else:
            rel = "same" if (fx["body_key"], fx["first"]) == (fx2["body_key"], fx2["first"]) \
                else "text_changed"
            conf = "high"
        rows.append(_row(act, (p, k), (q, k2), rel, "text_comparison", conf,
                         last_date.get(p), to_date, c, cand=_candidate(k, k2) if
                         rel == "unknown" and k != k2 else None, note="same current path"))
        used_g.add(i); used_b.add(j)
    # 1. equal content key with readable text: same address or a move
    by_body = {}
    for j, (p, k, fx) in enumerate(born):
        if _has_text(fx):
            by_body.setdefault(fx["body_key"], []).append(j)
    g_body = {}
    for i, (p, k, fx) in enumerate(gone):
        if i not in used_g and _has_text(fx):
            g_body.setdefault(fx["body_key"], []).append(i)
    for i, (p, k, fx) in enumerate(gone):
        if i in used_g or not _has_text(fx):      # a consumed deletion is not reused
            continue
        js = [j for j in by_body.get(fx["body_key"], []) if j not in used_b]
        gs = [x for x in g_body[fx["body_key"]] if x not in used_g]
        if js and len(gs) + len(js) > 2:
            # equal text on several paths: no unique match either way, so every
            # pairing is quarantined as unknown and nothing falls through to merge
            for x in gs:
                for j in js:
                    rows.append(_row(act, gone[x][:2], born[j][:2], "unknown",
                                     "text_comparison", "low", last_date.get(gone[x][0]),
                                     to_date, c, cand=_candidate(gone[x][1], born[j][1]),
                                     note="ambiguous: equal text on several paths"))
                used_g.add(x)
            used_b.update(js)
            continue
        if len(js) != 1:
            continue
        j = js[0]; q, k2, fx2 = born[j]
        if k is not None and k == k2:
            rel = "same" if _same_text(fx, fx2) else "text_changed"
            note = "file name changed, label unchanged"
        elif k is None or k2 is None:
            rel, note = "unknown", "label unreadable on one side"
        else:
            rel, note = "renumbered_from", None
        conf = "low" if rel == "unknown" else "medium" if fx["chars"] < SHORT else "high"
        rows.append(_row(act, (p, k), (q, k2), rel, "text_comparison", conf,
                         last_date.get(p), to_date, c, note=note))
        used_g.add(i); used_b.add(j)
    # 2. line coverage: one old body spread over several new ones, or the reverse
    for i, (p, k, fx) in enumerate(gone):
        if i in used_g or not _has_text(fx):
            continue
        cand = [j for j, b in enumerate(born) if j not in used_b and _has_text(b[2])]
        tot, each = _cover(fx, [born[j][2] for j in cand])
        parts = [j for j, e in zip(cand, each) if e >= PART_SHARE]
        if len(parts) >= 2 and _cover(fx, [born[j][2] for j in parts])[0] >= SPLIT_SHARE:
            for j in parts:
                rows.append(_row(act, (p, k), born[j][:2], "split_from", "text_comparison",
                                 "medium", last_date.get(p), to_date, c))
                used_b.add(j)
            used_g.add(i)
    for j, (q, k2, fx2) in enumerate(born):
        if j in used_b or not _has_text(fx2):
            continue
        cand = [i for i, g in enumerate(gone) if i not in used_g and _has_text(g[2])]
        parts = []
        for i in cand:
            o = set(gone[i][2]["lines"])
            if o and len(o & set(fx2["lines"])) / len(o) >= SPLIT_SHARE:
                parts.append(i)
        if len(parts) >= 2:
            for i in parts:
                rows.append(_row(act, gone[i][:2], (q, k2), "merged_into", "text_comparison",
                                 "medium", last_date.get(gone[i][0]), to_date, c))
                used_g.add(i)
            used_b.add(j)
    # 3. no content evidence: a label change between silent bodies is unknown
    rest_g = [i for i in range(len(gone)) if i not in used_g]
    rest_b = [j for j in range(len(born)) if j not in used_b]
    if len(rest_g) == 1 and len(rest_b) == 1:
        (p, k, fx), (q, k2, fx2) = gone[rest_g[0]], born[rest_b[0]]
        if fx and fx2 and k is not None and k == k2:
            rows.append(_row(act, (p, k), (q, k2), "same" if _same_text(fx, fx2)
                             else "text_changed", "text_comparison", "medium",
                             last_date.get(p), to_date, c,
                             note="file name changed, printed label unchanged"))
            used_g.add(rest_g[0]); used_b.add(rest_b[0])
        elif not (_has_text(fx) and _has_text(fx2)):
            rows.append(_row(act, (p, k), (q, k2), "unknown", "text_comparison", "low",
                             last_date.get(p), to_date, c, cand=_candidate(k, k2),
                             note="no content evidence: body states no status"))
            used_g.add(rest_g[0]); used_b.add(rest_b[0])
    # 3b. leftovers whose label spans overlap, at least one body without content:
    #     each pair is unknown with the shape of the label change as candidate;
    #     nothing is re-attached. A preamble pairs only when both bodies are silent.
    rest_g = [i for i in range(len(gone)) if i not in used_g]
    rest_b = [j for j in range(len(born)) if j not in used_b]
    # equal printed label on exactly one leftover each side: the file name changed
    for i in rest_g:
        k = gone[i][1]
        if k is None or not gone[i][2]:
            continue
        mg = [x for x in rest_g if gone[x][1] == k]
        mb = [j for j in rest_b if born[j][1] == k and born[j][2]]
        if len(mg) == 1 and len(mb) == 1 and mb[0] not in used_b:
            (p, _, fx), (q, _, fx2) = gone[i], born[mb[0]]
            rows.append(_row(act, (p, k), (q, k), "same" if _same_text(fx, fx2)
                             else "text_changed", "text_comparison", "medium",
                             last_date.get(p), to_date, c,
                             note="file name changed, printed label unchanged"))
            used_g.add(i); used_b.add(mb[0])
    rest_g = [i for i in rest_g if i not in used_g]
    rest_b = [j for j in rest_b if j not in used_b]
    pairs = []
    for i in rest_g:
        for j in rest_b:
            (_, k, fx), (_, k2, fx2) = gone[i], born[j]
            if not fx or not fx2 or (_has_text(fx) and _has_text(fx2)):
                continue
            if _overlap(k, k2):
                pairs.append((i, j, _candidate(k, k2)))
            elif L.PREAMBLE in (k, k2) and None not in (k, k2) and \
                    not _has_text(fx) and not _has_text(fx2) and \
                    (len(rest_g) == 1 or len(rest_b) == 1):
                pairs.append((i, j, "unknown"))
    for i, j, cand in pairs:
        (p, k, _), (q, k2, _) = gone[i], born[j]
        rows.append(_row(act, (p, k), (q, k2), "unknown", "text_comparison", "low",
                         last_date.get(p), to_date, c, cand=cand,
                         note="no content evidence: a body states no status"))
        used_g.add(i); used_b.add(j)
    for i in range(len(gone)):
        if i not in used_g:
            p, k, fx = gone[i]
            rows.append(_row(act, (p, k), None, "gone", "repository_record", "high",
                             last_date.get(p), to_date, c))
    for j in range(len(born)):
        if j not in used_b:
            rows.append(_row(act, None, born[j][:2], "new", "repository_record", "high",
                             None, to_date, c))
    return rows


CARRY_MIN = 80           # carried characters needed for a split or merge claim
SHARED_IN = 3            # a sentence in this many sections of the act is shared wording
CARRY_LONGEST = 60       # one carried sentence must be at least this long


def _live(fx) -> bool:
    return _has_text(fx) and fx["state"] == "text"


def carry(act, srcs, dsts, linked, act_bodies, c, to_date):
    """Split and merge rows from sentences that leave one section and appear in
    another in the same record. srcs: (path, key, before, after or None, date);
    dsts: (path, key, before or None, after). A claim needs CARRY_MIN carried
    characters after shared wording (SHARED_IN or more sections of the act) is
    left out; no claim when a section heading of either number is printed inside
    any of the four bodies (two sections run together in one file), when the
    same carried sentences reach two sections, or for a pair already linked.
    A source that reaches two or more sections gives split_from, and so does a
    live source that keeps some of its own sentences; a live source rewritten in
    place that reaches one section is a shift and gives no row, and so do live
    sources that each reach only one section that two or more of them reach. A repealed or
    removed source gives merged_into when two or more such sources reach one
    section, or when it reaches a section that existed and keeps some of its
    own earlier sentences; a single repealed source into a new section, or into
    an existing section whose own text is replaced, gives no row (a shift).
    One carried sentence must be CARRY_LONGEST characters or more. The preamble takes part in
    no claim."""
    bodies = []
    def count(h):
        if not bodies:
            bodies.extend(fx for fx in act_bodies() if fx)
        return sum(1 for fx in bodies if h in fx.get("sents", ()))
    found = {}
    for sp, sk, sb, sa, sd in srcs:
        if not sb or sk in (None, L.PREAMBLE):
            continue
        removed = set(sb["sents"]) - set((sa or {}).get("sents", ()))
        if not removed:
            continue
        for dp, dk, db, da in dsts:
            if dp == sp or dk in (None, L.PREAMBLE) or (sp, dp) in linked \
                    or not _has_text(da):
                continue
            m = (removed & set(da["sents"])) - set((db or {}).get("sents", ()))
            m = {h for h in m if count(h) < SHARED_IN}
            if sum(sb["sents"][h] for h in m) < CARRY_MIN \
                    or max((sb["sents"][h] for h in m), default=0) < CARRY_LONGEST:
                continue
            nums = {sk, dk}
            if any(nums & fx["emb"] for fx in (sb, sa, db, da) if fx):
                continue
            kept = len(set(sb["sents"]) & set((sa or {}).get("sents", ())))
            found[(sp, dp)] = (frozenset(m), sk, dk, sa, db, sd, kept)
    sets = {}
    for (sp, dp), v in found.items():
        sets.setdefault((sp, v[0]), []).append(dp)
    found = {k: v for k, v in found.items() if len(sets[(k[0], v[0])]) == 1}
    fanout, fanin, livein = {}, {}, {}
    for sp, dp in found:
        fanout[sp] = fanout.get(sp, 0) + 1
        if not _live(found[(sp, dp)][3]):
            fanin[dp] = fanin.get(dp, 0) + 1
        else:
            livein[dp] = livein.get(dp, 0) + 1
    da_of = {dp: da for dp, dk, db, da in dsts}
    rows = []
    for (sp, dp), (m, sk, dk, sa, db, sd, kept) in sorted(found.items()):
        if fanout[sp] == 1 and _live(sa) and livein[dp] >= 2:
            continue                     # parts of two live sections into one: ambiguous
        if fanout[sp] >= 2 or (_live(sa) and kept):
            rel = "split_from"
        elif _live(sa):                  # rewritten in place, one target: a shift
            continue
        elif fanin[dp] >= 2 or (db is not None
                                and set(db["sents"]) & set(da_of[dp]["sents"])):
            rel = "merged_into"
        else:
            continue
        rows.append(_row(act, (sp, sk), (dp, dk), rel, "text_comparison", "medium",
                         sd, to_date, c, note=f"{len(m)} sentences carried"))
    return rows


def build(commits: list[dict], cfacts: dict, planted: bool = False) -> list[dict]:
    """Lineage rows for every touched provision path, in recorded order.
    cfacts maps 'sha:path' -> content() for added and modified files, and
    'parent:path' entries are not needed: the previous state is carried."""
    rows, state, last_date = [], {}, {}
    for c in commits:
        kind = V.classify(c["subject"], c["trailers"])
        vf = V.effective(c["trailers"])[0]
        acts = {}
        for st, old, cur in c["files"]:
            if V.is_provision(cur):
                acts.setdefault(V.act_of(cur), []).append((st, old, cur))
        for a, fl in sorted(acts.items()):
            gone, born = [], []
            srcs, dsts = [], []
            # deletions first: a layout move lists the new path's addition before
            # the old path's deletion, and both map to one current path
            for st, old, cur in sorted(fl, key=lambda f: f[0] != "D"):
                fx = cfacts.get(f"{c["sha"]}:{old}") if st != "D" else None
                if st == "D":
                    prev = state.pop(cur, None)
                    gone.append((cur, prev and _key(prev, cur), prev))
                    if prev:
                        srcs.append((cur, _key(prev, cur), prev, None, last_date.get(cur)))
                    continue
                if fx is None:                   # unreadable blob: no lineage claim
                    # the earlier state no longer describes this path: clear it, so
                    # the next modification is compared with nothing (unknown)
                    held, since = state.pop(cur, None), last_date.pop(cur, None)
                    rows.append(_row(a, None, (cur, None), "unknown", "repository_record",
                                     "low", since if held else None, vf, c,
                                     note="blob not readable"))
                    continue
                prev = state.get(cur)
                if st == "M" and prev is not None:
                    k1, k2 = _key(prev, cur), _key(fx, cur)
                    same_body = prev["body_key"] == fx["body_key"]
                    if k1 == k2 and k1 is not None:
                        rel, src, conf, cand = ("same" if same_body and prev["first"] ==
                                                fx["first"] else "text_changed",
                                                "text_comparison", "high", None)
                    elif same_body and _has_text(fx) and None not in (k1, k2):
                        rel, src, conf, cand = "renumbered_from", "text_comparison", \
                            "medium" if fx["chars"] < SHORT else "high", None
                    else:
                        rel, src, conf, cand = "unknown", "text_comparison", "low", \
                            _candidate(k1, k2)
                    rows.append(_bytes(_row(a, (cur, k1), (cur, k2), rel, src, conf,
                                            last_date.get(cur), vf, c, cand=cand,
                                            note="layout record" if kind == "layout" else None),
                                       prev, fx))
                    srcs.append((cur, k1, prev, fx, last_date.get(cur)))
                    dsts.append((cur, k2, prev, fx))
                    state[cur] = fx
                    last_date[cur] = vf
                elif st == "M":                  # earlier state not held: no claim
                    rows.append(_row(a, None, (cur, _key(fx, cur)), "unknown",
                                     "repository_record", "low", None, vf, c,
                                     note="earlier state not held"))
                    state[cur] = fx
                    last_date[cur] = vf
                else:
                    born.append((cur, _key(fx, cur), fx))
                    dsts.append((cur, _key(fx, cur), None, fx))
                    state[cur] = fx
            linked, paired = set(), []
            if gone or born:
                gb = {p: fx for p, _, fx in gone}
                bb = {p: fx for p, _, fx in born}
                for r in pair_commit(a, gone, born, c, last_date, vf):
                    if r["from_path"] and r["to_path"]:
                        _bytes(r, gb.get(r["from_path"]), bb.get(r["to_path"]))
                    if kind == "layout" and r["relation"] in ("same", "renumbered_from"):
                        r["note"] = (r["note"] or "") + "; layout record"
                    rows.append(r)
                    if r["from_path"] and r["to_path"]:
                        linked.add((r["from_path"], r["to_path"]))
                        paired.append((r["from_path"], r["to_path"], r["relation"],
                                       (r["note"] or "").startswith("ambiguous")))
                # a layout record that moves a byte-identical blob is provenance
                # only: the moved text keeps its predecessor's effective date, so
                # the move does not advance legal succession (FLAG-10134). Equal
                # after normalisation but different bytes is not treated as equal.
                # Blob equality counts only along a pairing of this commit: a
                # recurring blob (a contents page, a bare heading) on an unrelated
                # deleted path must not pass its date to an added path.
                gblob, gdate, pred = {}, {}, {}
                if kind == "layout":
                    for q, _, prior in gone:
                        if prior and prior.get("blob"):
                            gblob[q], gdate[q] = prior["blob"], last_date.get(q)
                    for q, t, rel, amb in paired:
                        if rel in ("same", "renumbered_from") or amb:
                            pred.setdefault(t, []).append((q, amb))
                for p, k, fx in born:
                    b = fx.get("blob")
                    # a pairing with text evidence carries the predecessor date; an
                    # ambiguous one (equal text on several paths) leaves no date; any
                    # other unknown pairing is no evidence of succession
                    d = {None if amb else gdate[q] for q, amb in pred.get(p, ())
                         if b and gblob.get(q) == b} or None
                    if d is None:
                        last_date[p] = vf
                    elif len(d) == 1 and None not in d:
                        last_date[p] = next(iter(d))
                    else:                        # predecessors disagree: no date
                        last_date.pop(p, None)
                    if d is not None:
                        for r in rows:
                            if r["revision"] == c["sha"] and r["to_path"] == p:
                                r["note"] = ((r["note"] + "; ") if r["note"] else "") + \
                                    "byte-identical layout move: predecessor date kept"
            if kind != "layout" and srcs and dsts:
                rows.extend(carry(a, srcs, dsts, linked, lambda: [
                    fx for p, fx in state.items() if V.act_of(p) == a], c, vf))
    chronology(rows)
    if planted:                          # synthetic input: scored apart from held cases
        for r in rows:
            r["planted"] = True
    return rows


def chronology(rows: list[dict]) -> list[dict]:
    """Recorded order is not effective succession. A link whose successor takes
    effect before its predecessor is not asserted: it becomes unknown pending
    chronology, the asserted relation is kept as candidate, and both dates and
    the recorded order stay as recorded (no date is swapped)."""
    for r in rows:
        f, t = r["from_date"], r["to_date"]
        if f and t and f > t and r["relation"] not in ("unknown", "new", "gone"):
            r["candidate"] = r["relation"]
            r["relation"], r["confidence"] = "unknown", "low"
            r["note"] = ((r["note"] + "; ") if r["note"] else "") + \
                "effective date earlier than the predecessor's: succession pending chronology"
    return rows


def run(history: str, commits: list[dict]) -> list[dict]:
    specs = [f"{c["sha"]}:{old}" for c in commits for st, old, cur in c["files"]
             if st != "D" and V.is_provision(cur)]
    return build(commits, content_facts(history, specs))


def summary(rows: list[dict]) -> dict:
    from collections import Counter
    return {"rows": len(rows), "relation": dict(Counter(r["relation"] for r in rows)),
            "candidate": dict(Counter(r["candidate"] for r in rows if r["candidate"])),
            "source": dict(Counter(r["source"] for r in rows))}
