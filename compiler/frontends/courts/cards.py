"""Audit cards for independent readers (Decisions tab, P6: 50 independent audit cards each for Portugal and Switzerland).

python -m compiler.frontends.courts.cards <store> <family> <out_dir> [--n 50] [--seed glc-cards-1] [--courts c1:k1,c2:k2]

Reads only finished shards (manifest.json present) of the build store. The sample is seeded and does not depend on the
shard order: every tree is ranked by sha256(seed + ":" + tree_id) and the lowest k per court are taken.
Each card shows the tree's section boundaries (kind@percent of text, the first characters after the boundary), heading-like
lines no boundary covers, ONE extracted reference in context and ONE trigger hit no reference covers.
Writes <out_dir>/<family>.md (the cards with blank answer fields) and <out_dir>/<family>_key.jsonl (the identity of
every card: court, shard, decision_id, tree_id, ref_id, offsets). The cards are not judged here."""
import argparse, hashlib, importlib, json, os, re

FAMILIES = {"pt": {"pt-tc": 17, "pt-stj": 17, "pt-sta": 16}, "ch": {"ch-bger": 50}}
FAM_MODULE = {"pt": "fam_pt", "ch": "fam_ch"}
HEAD = re.compile(r"^[ \t>*]*(#{1,4} [^\n]{2,60}|(?:[A-ZÀ-ÝÇ][A-ZÀ-ÝÇ \u00a0.º°-]{3,50})|[IVX]{1,4}[ \t]*[.\-–)][ \t]*[A-ZÀ-Ý][^\n]{1,50})[ \t:*]*$", re.M)
SKIP = re.compile(r"^[\W\dIVXLC]+$")
STRUCT = ("paragraph", "decision")


def rank(seed, tree_id):
    return hashlib.sha256(f"{seed}:{tree_id}".encode()).hexdigest()


def shards(court_dir):
    for s in sorted(os.listdir(court_dir)):
        if re.fullmatch(r"s\d+", s) and os.path.exists(os.path.join(court_dir, s, "manifest.json")):
            yield s


def sample(court_dir, k, seed):
    """[(rank, shard, stats row)] for the k lowest-ranked trees of the court; rows with an error or no tree are skipped."""
    best = []
    for s in shards(court_dir):
        with open(os.path.join(court_dir, s, "stats.jsonl"), encoding="utf-8") as f:
            for ln in f:
                r = json.loads(ln)
                if "error" in r or not r.get("tree_id"):
                    continue
                best.append((rank(seed, r["tree_id"]), s, r))
        best.sort(key=lambda x: x[0])
        del best[k:]
    return best


def _rows(path, keep):
    out = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for ln in f:
                r = json.loads(ln)
                if keep(r):
                    out.append(r)
    return out


def one(b):
    return re.sub(r"\s+", " ", b.decode("utf-8", "ignore"))


def tree_parts(shard_dir, tree_id):
    t = os.path.join(shard_dir, "tables")
    nodes = sorted(_rows(os.path.join(t, "node.jsonl"), lambda r: r.get("tree_id") == tree_id), key=lambda r: r["ord"])
    keys = {n["node_key"] for n in nodes}
    refs = _rows(os.path.join(t, "reference.jsonl"), lambda r: r.get("from_key") in keys)
    refs.sort(key=lambda r: (r["span"][1], r["span"][2]))
    dec = _rows(os.path.join(t, "decision.jsonl"), lambda r: r.get("tree_id") == tree_id)
    return nodes, refs, (dec[0] if dec else {})


def card(i, court, shard_dir, row, trig):
    nodes, refs, dec = tree_parts(shard_dir, row["tree_id"])
    sha = row["source_sha256"]
    # node and reference spans are offsets into the text, which is not the source when that has CRLF, markup or non-NFC
    th = next((x["segments"][0][0] for x in nodes if x.get("segments")), sha)
    b = open(os.path.join(shard_dir, "blobs", th), "rb").read()
    n = max(len(b), 1)
    kind = {x["node_key"]: x["kind"] for x in nodes}
    paras = {}
    for x in nodes:
        if x["kind"] == "paragraph":
            paras[x["parent_key"]] = paras.get(x["parent_key"], 0) + 1
    segs, starts = [], []
    for x in nodes:
        if x["kind"] in STRUCT or not x.get("segments"):
            continue
        s = x["segments"][0][1]
        starts.append(s)
        segs.append(f"{x['kind']}@{100 * s // n}% «{one(b[s:s + 40])}» ({paras.get(x['node_key'], 0)} par.)")
    text = b.decode("utf-8", "replace")
    bp = _bytepos(text)
    miss = []
    for m in HEAD.finditer(text):
        s = bp(m.start())
        h = m.group(0).strip()
        if SKIP.match(h) or any(abs(s - q) < 80 for q in starts):
            continue
        miss.append(f"{100 * s // n}% «{one(h.encode())[:40]}»")
    commit = json.load(open(os.path.join(shard_dir, "manifest.json"))).get("commit")
    key = dict(card=i, court=court, shard=os.path.basename(shard_dir), commit=commit, decision_id=dec.get("decision_id"),
               tree_id=row["tree_id"], source_sha256=sha, bytes=len(b))
    lines = [f"### Card {i}: {court} {dec.get('decision_id', row['id'])} ({dec.get('decision_date', '?')}, "
             f"{row.get('held_form')}, {len(b)} bytes, {len(nodes)} nodes, {len(refs)} references)", "",
             "**Structure** (section boundaries, first characters after each):", ""]
    lines += [f"- {s}" for s in segs] or ["- (no section boundary)"]
    if miss:
        lines += ["", "Heading-like lines no boundary covers: " + "; ".join(miss[:6]) + (f" (+{len(miss) - 6})" if len(miss) > 6 else "")]
    lines += ["", "S1. Is every boundary at the right place and of the right kind? (yes / no: which)",
              "S2. Is a section missing (for example one of the lines listed above)? (no / yes: which)", ""]
    if refs:
        r = refs[(i * 7919 + 3) % len(refs)]
        s, e = r["span"][1], r["span"][2]
        key.update(ref_id=r["ref_id"], ref_span=[s, e], ref_type=r["ext"].get("type"))
        lines += [f"**Reference** ({r['ext'].get('type')}, cited_as {r.get('cited_as')}): …{one(b[max(0, s - 60):s])}⟦{one(b[s:e])}⟧{one(b[e:e + 40])}…", "",
                  "C1. Is the marked span exactly one citation, neither cut short nor too long? (yes / no: the right span)",
                  "C2. Is its type (case / leg) right? (yes / no)", ""]
    else:
        lines += ["**Reference**: none extracted.", ""]
    cov = [(r["span"][1] - 12, r["span"][2] + 6) for r in refs]
    un = []
    bp = _bytepos(text)
    for m in trig.finditer(text):
        s = bp(m.start())
        if not any(a <= s <= z for a, z in cov):
            un.append(s)
    if un:
        s = un[(i * 104729 + 7) % len(un)]
        key.update(trigger_at=s)
        lines += [f"**Uncovered trigger** ({len(un)} in this text): …{one(b[max(0, s - 50):s])}⟪{one(b[s:s + 70])}⟫…", "",
                  "C3. Does a citation start here that the tree missed? (no / yes: the citation)", ""]
    else:
        lines += ["**Uncovered trigger**: none.", ""]
    lines += ["Reader: ____ Answers: S1 __ S2 __ C1 __ C2 __ C3 __", "", "---", ""]
    return "\n".join(lines), key


def _bytepos(text):
    """Character offset -> utf-8 byte offset, computed incrementally for increasing offsets."""
    state = [0, 0]

    def f(c):
        if c < state[0]:
            state[0] = state[1] = 0
        state[1] += len(text[state[0]:c].encode("utf-8"))
        state[0] = c
        return state[1]
    return f


def build(store, family, out_dir, n=50, seed="glc-cards-1", courts=None):
    fam = importlib.import_module("compiler.frontends.courts.families." + FAM_MODULE[family])
    plan = courts or FAMILIES[family]
    total = sum(plan.values())
    if total != n:  # scale the per-court quota to n, keep the order
        plan = dict(zip(plan, [max(1, round(v * n / total)) for v in plan.values()]))
        plan[list(plan)[-1]] += n - sum(plan.values())
    cards, keys, i = [], [], 0
    for court, k in plan.items():
        cdir = os.path.join(store, court)
        if not os.path.isdir(cdir):
            raise SystemExit(f"{court}: no folder in {store}")
        for _, s, row in sample(cdir, k, seed):
            i += 1
            c, key = card(i, court, os.path.join(cdir, s), row, fam.TRIG)
            cards.append(c); keys.append(key)
    os.makedirs(out_dir, exist_ok=True)
    head = [f"# Audit cards, family {family}: {len(cards)} cards", "",
            f"Seed {seed}; per court {json.dumps(plan)}; store {store}.",
            "Read each card against the decision text (the source file named by source_sha256 in the key file).",
            "Answer every question; write the right span or kind when the answer is no. Do not consult other readers.", "", "---", ""]
    tmp = os.path.join(out_dir, f".{family}.md.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(head) + "\n".join(cards))
    os.replace(tmp, os.path.join(out_dir, f"{family}.md"))
    tmp = os.path.join(out_dir, f".{family}_key.jsonl.tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        for k in keys:
            f.write(json.dumps(k, ensure_ascii=False, sort_keys=True) + "\n")
    os.replace(tmp, os.path.join(out_dir, f"{family}_key.jsonl"))
    return keys


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("store"); ap.add_argument("family", choices=sorted(FAMILIES)); ap.add_argument("out_dir")
    ap.add_argument("--n", type=int, default=50); ap.add_argument("--seed", default="glc-cards-1")
    ap.add_argument("--courts", help="court:k,court:k (default: the family plan)")
    a = ap.parse_args(argv)
    courts = None
    if a.courts:
        courts = {c: int(k) for c, k in (x.split(":") for x in a.courts.split(","))}
    keys = build(a.store, a.family, a.out_dir, a.n, a.seed, courts)
    print(len(keys), "cards", sum("ref_id" in k for k in keys), "with a reference", sum("trigger_at" in k for k in keys), "with an uncovered trigger")


if __name__ == "__main__":
    main()
