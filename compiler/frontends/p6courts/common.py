# Copied unchanged from branch glc-f-courts-2 (dbb6e9f8), compiler/frontends/courts2/common.py,
# sha256 29a4eaf311be495fcfca9dd886904538facc5f6330e267ce944a2de444176341. Used here: text_of, units, assemble, build_nodes.
"""Unit splitting, section assembly and table emission for one decision.

A unit is a run of non-blank lines (mode "block") or one non-blank line (mode "line"), held as a
byte span of the text with outer ASCII white space trimmed. A court's classify() gives each unit a
section (header, facts, reasoning, operative_part, opinion or body) and a leaf kind (heading,
note, party, signature or paragraph). Consecutive units of one section form one container; the
decision root spans the whole text. Containers hold no words of their own."""
import hashlib, re, unicodedata

PARSER = "glc-courts2-0.1"
IMPL = "compiler/frontends/courts2"
SECTIONS = ("header", "facts", "reasoning", "operative_part", "opinion", "body")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def text_of(src):
    """The as_received text: NFC of the UTF-8 source with CRLF/CR turned into LF."""
    return unicodedata.normalize("NFC", src.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")).encode()


def units(data, mode="block"):
    """[(start, end, str)] of non-blank units, trimmed of outer ASCII white space."""
    out, cur = [], None
    pos = 0
    for line in data.split(b"\n"):
        s, e = pos, pos + len(line)
        pos = e + 1
        blank = not line.strip()
        if mode == "line" or blank:
            if cur:
                out.append(cur); cur = None
            if blank:
                continue
        lead = len(line) - len(line.lstrip())
        trail = len(line.rstrip())
        if cur is None:
            cur = [s + lead, s + trail]
        else:
            cur[1] = s + trail
    if cur:
        out.append(cur)
    return [(s, e, data[s:e].decode("utf-8")) for s, e in out]


def sp(words):
    """Regex for a heading that may be letter-spaced: 'r i j e š i o j e' or 'riješio je'."""
    parts = []
    for w in words.split():
        parts.append(r"\s*".join(re.escape(c) for c in w))
    return r"\s+".join(parts) if len(parts) > 1 else parts[0]


def caps_line(t, limit=100):
    letters = [c for c in t if c.isalpha()]
    return len(t) <= limit and len(letters) >= 2 and all(c.isupper() for c in letters)


def assemble(n_units, labels):
    """labels: [(section, kind)] per unit -> [(section, [unit indexes])] in file order. A section
    run that repeats a section already closed stays a separate container."""
    runs = []
    for i, (sec, _) in enumerate(labels):
        if runs and runs[-1][0] == sec:
            runs[-1][1].append(i)
        else:
            runs.append((sec, [i]))
    return runs


def sections_from_starts(n, starts):
    """starts: [(unit index, section)] -> section per unit; units before the first start are body.
    Later starts at or before an earlier one are ignored, so sections keep file order."""
    out, cur, last = ["body"] * n, None, -1
    marks = {}
    for i, sec in sorted((i, sec) for i, sec in starts if i is not None):
        if i > last and i < n:
            marks[i] = sec; last = i
    for i in range(n):
        cur = marks.get(i, cur)
        if cur:
            out[i] = cur
    return out


def first(us, pat, lo=0, hi=None, flags=0):
    r = re.compile(pat, flags)
    for i in range(lo, len(us) if hi is None else min(hi, len(us))):
        if r.search(us[i][2]):
            return i
    return None


def last(us, pat, lo=0, flags=0):
    r = re.compile(pat, flags)
    for i in range(len(us) - 1, lo - 1, -1):
        if r.search(us[i][2]):
            return i
    return None


LEAVES_IN_HEADER = {"heading", "note", "party", "signature"}


def build_nodes(keys, tid, text_h, data, us, labels):
    """Node rows for one decision. us = units, labels = [(section, kind)] per unit. Returns
    (nodes, root_key, unit -> node row)."""
    nodes, by_unit = [], {}
    root = keys.node_key(tid, [1])
    nodes.append(dict(tree_id=tid, node_key=root, parent_key=None, ord=1, ord_source="file_order",
                      kind="decision", segments=[[text_h, 0, len(data), None]], basis="rule",
                      state_printed="text", quality="ok"))
    def leaf(i, parent, path, o, kind):
        s, e, _ = us[i]
        n = dict(tree_id=tid, node_key=keys.node_key(tid, path), parent_key=parent, ord=o,
                 ord_source="file_order", kind=kind, segments=[[text_h, s, e, None]], basis="rule",
                 state_printed="text", quality="ok")
        nodes.append(n); by_unit[i] = n
    top = 0
    for sec, idx in assemble(len(us), labels):
        if sec == "body":
            for i in idx:
                top += 1
                k = labels[i][1]
                leaf(i, root, [1, top], top, "paragraph" if k == "party" else k)
            continue
        top += 1
        path = [1, top]
        ck = keys.node_key(tid, path)
        nodes.append(dict(tree_id=tid, node_key=ck, parent_key=root, ord=top, ord_source="file_order",
                          kind=sec, segments=[[text_h, us[idx[0]][0], us[idx[-1]][1], None]], basis="rule",
                          state_printed="text", quality="ok"))
        for o, i in enumerate(idx, 1):
            k = labels[i][1]
            if sec == "header" and k not in LEAVES_IN_HEADER:
                k = "note"
            if sec != "header" and k == "party":
                k = "paragraph"
            leaf(i, ck, path + [o], o, k)
    return nodes, root, by_unit


def emit(out, keys, run, rec, src, rules):
    """Add the rows of one decision to out (table -> rows; out['_blobs']). rec: court_id, key,
    path, holding, licence, authority, retrieved_from, commit, media_type, decision_type, date,
    sha256 (expected source hash or None). Returns (tree_id, stats)."""
    blobs = out.setdefault("_blobs", {})
    add = lambda t, r: out.setdefault(t, []).append(r)
    data = text_of(src)
    sh, th = sha(src), sha(data)
    blobs[sh] = src; blobs[th] = data
    add("source", dict(source_sha256=sh, bytes=len(src)))
    # one acquisition per held file: identical bytes held under two paths stay two acquisitions
    aid = "acq:" + sha((sh + "|" + rec["holding"] + "|" + rec["path"]).encode())[:16]
    acq = dict(acquisition_id=aid, source_sha256=sh, media_type=rec.get("media_type", "text/plain"),
               holding=rec["holding"], path=rec["path"], robots_state=rec.get("robots_state", "not_recorded"),
               licence=rec["licence"], authority=rec["authority"])
    for f in ("retrieved_from", "commit", "release", "retrieved_at"):
        if rec.get(f):
            acq[f] = rec[f]
    add("acquisition", acq)
    add("text", dict(text_sha256=th, acquisition=aid, source_sha256=sh, extractor=PARSER,
                     offset_unit="utf8-bytes", method="as_received"))
    us = units(data, rules.mode(data) if hasattr(rules, "mode") else rules.MODE)
    res = rules.classify(us, data, rec)
    labels = res["labels"]
    did = rec["court_id"] + "/" + rec["key"]
    work, expr = "w:" + did, rec.get("date") or "undated"
    rend = "r:" + sha((work + "|" + expr + "|" + th).encode())[:24]
    add("rendition", dict(rendition_id=rend, work=work, expression=expr, text=th))
    digests = {"text": th, "parser": PARSER}
    tid = keys.tree_id(work, expr, rend, digests)
    nodes, root, by_unit = build_nodes(keys, tid, th, data, us, labels)
    add("tree", dict(tree_id=tid, rendition=rend, root_key=root, origin="built", first_run=run,
                     build_spec={"expression": expr, "digests": digests}))
    out.setdefault("node", []).extend(nodes)
    drow = dict(decision_id=did, court_id=rec["court_id"], decision_type=rec["decision_type"],
                held_form="full_text", tree_id=tid, official_ids=res.get("official_ids", []))
    if rec.get("date"):
        drow["decision_date"] = rec["date"]
    add("decision", drow)
    nparty = 0
    for i, ns, ne, role, rs, re_ in res.get("parties", []):
        n = by_unit.get(i)
        if n is None or n["kind"] != "party":
            continue
        row = dict(node=n["node_key"], name_span=[th, ns, ne], name_raw=data[ns:ne].decode("utf-8"), role=role)
        if rs is not None:
            row["role_raw"] = [th, rs, re_]
        add("party", row); nparty += 1
    ops = [n for n in nodes if n["kind"] == "opinion"]
    for n in ops:
        add("opinion", dict(node=n["node_key"], opinion_type=res.get("opinion_type", "unspecified")))
    kinds = {}
    for n in nodes:
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    st = dict(nodes=len(nodes), provisions=kinds.get("paragraph", 0), stated=0,
              sha_ok=(None if not rec.get("sha256") else rec["sha256"] == sh),
              unparsed=kinds.get("unparsed", 0), references=0, tree_id=tid,
              operative=kinds.get("operative_part", 0), reasoning=kinds.get("reasoning", 0),
              facts=kinds.get("facts", 0), opinions=len(ops), parties=nparty,
              body_only=not any(kinds.get(k) for k in ("facts", "reasoning", "operative_part")))
    return tid, st
