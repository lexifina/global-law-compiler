"""Version comparison for the EU pilot (P3 acceptance "A").
For consecutive versions of one act (same work, expressions in date order) it measures
  stable:   share of the newer version's addressed nodes whose (address, text) pair stood in the older one;
  recall:   independent unchanged recall: leaves matched by text alone (text unique in both versions), share
            whose address also agrees;
  explained: share of changed or new leaves that the publisher's evidence explains specifically: a change mark
            NEW against the older version (key: amending act, place, action) whose own span contains the leaf,
            attached to the leaf or to an ancestor; or a NEW mark whose span lies wholly inside the leaf (the
            publisher marks one replaced amount or phrase; counted apart as explained_mark_inside). A mark that
            only partly overlaps the leaf, or one already in the older version, does not explain it.
The address of a node is the path of the labels the act prints (kind:label); unlabelled nodes are carried
forward from the older version by alignment (see tree_view), as the store's resolver carries keys."""
import re
from collections import Counter, defaultdict
from compiler.frontends.fmx.labels import canon
from compiler.frontends.fmx.adapter import calendar_ok

SKIP_TEXT = re.compile(r"^[\s.…]*$")
# node classes as in the baseline measurement (findings section 5.2): provisions (articles); structural
# nodes (labelled kinds and headings); other (blocks, table cells and rows, notes, furniture)
STRUCTURAL = ("division", "provision", "paragraph", "subparagraph", "point", "indent", "annex", "heading")


def klass(kind):
    return "structural" if kind in STRUCTURAL else "other"


def mark_key(m):
    return (m.get("doc"), m.get("loc"), m.get("action"))


def tree_view(ix, tree, prev=None):
    """-> list of node records: addr, kind, leaf, text (content key of the node's own words), span (start, end),
    marks [(key, (start, end))] attached to the node or an ancestor, own (marks attached to the node itself).
    A labelled node's step is kind:label. Without prev an unlabelled node's step is kind:#n (n counts siblings
    of the same kind). With prev (the older version's view) unlabelled siblings are carried forward: under a
    parent whose address stood in prev, they are aligned with prev's unlabelled siblings of the same kind by
    subtree key (order kept); equal runs take the old address, replaced runs are paired in order, and the rest
    get a step kind:+n that no node of prev under that parent has and no sibling here has (so repeated
    insertions across a chain of views never share a step); colliding unlabelled steps raise ValueError."""
    import difflib
    old_kids, old_addrs = {}, {}
    if prev is not None:
        for r in prev:
            old_addrs.setdefault(r["parent"], set()).add(r["addr"])
            if r["unlab"]:
                old_kids.setdefault((r["parent"], r["kind"]), []).append(r)
    out = []
    root = ix.by_key[tree["root_key"]]

    def steps(addr, kids):
        res, groups, nlab = {}, {}, {}
        for c in kids:
            lab = c.get("label_raw")
            st = (canon(lab) if lab else "") or None
            if st:
                # siblings that repeat a label (two annexes headed "ANNEX III") keep distinct
                # addresses in document order: the second is kind:label~2, as the adapter's -1 key
                a = addr + "/" + c["kind"] + ":" + st
                nlab[a] = nlab.get(a, 0) + 1
                res[c["node_key"]] = a if nlab[a] == 1 else a + "~%d" % nlab[a]
            else:
                groups.setdefault(c["kind"], []).append(c)
        # a fresh step kind:+n skips every address the older view used under this parent and every
        # address already given here, so a chain of insertions (a -> ab -> abc) never reuses a step
        taken = set(old_addrs.get(addr, ())) | set(res.values())
        fresh = {}

        def new_step(kind):
            while True:
                fresh[kind] = fresh.get(kind, 0) + 1
                a = addr + "/" + kind + ":+%d" % fresh[kind]
                if a not in taken:
                    taken.add(a)
                    return a

        for kind, cs in groups.items():
            olds = old_kids.get((addr, kind)) if prev is not None else None
            if not olds:
                for k, c in enumerate(cs, 1):
                    res[c["node_key"]] = addr + "/" + kind + ":#%d" % k if prev is None else new_step(kind)
                continue
            sm = difflib.SequenceMatcher(None, [o["sub"] for o in olds], [c.get("subtree_key") for c in cs],
                                         autojunk=False)
            for op, a1, a2, b1, b2 in sm.get_opcodes():
                for k in range(b2 - b1):
                    if op in ("equal", "replace") and a1 + k < a2:
                        res[cs[b1 + k]["node_key"]] = olds[a1 + k]["addr"]
                    else:
                        res[cs[b1 + k]["node_key"]] = new_step(kind)
        unl = [res[c["node_key"]] for cs in groups.values() for c in cs]
        if len(set(unl)) != len(unl):
            raise ValueError("unlabelled sibling steps collide under %r" % addr)
        return res

    def walk(n, a, parent, unlab, inherited):
        mk = list(inherited)
        for m in (n.get("ext") or {}).get("amended_by", ()):
            if m.get("span"):
                mk.append((mark_key(m), tuple(m["span"])))
        ch = ix.children.get(n["node_key"], [])
        seg = (n.get("segments") or [[None, 0, 0]])[0]
        words = ix.own_words(n) if not ch else None
        out.append(dict(addr=a, node=n["node_key"], parent=parent, unlab=unlab, sub=n.get("subtree_key"), kind=n["kind"],
                        root=not n.get("parent_key"), leaf=not ch, text=n["content_key"],
                        blank=bool(words is not None and SKIP_TEXT.match(words)),
                        span=(seg[1], seg[2]), marks=mk, own=mk[len(inherited):]))
        st = steps(a, ch)
        for c in ch:
            walk(c, st[c["node_key"]], a, not c.get("label_raw") or not canon(c["label_raw"]), mk)
    walk(root, "", None, False, [])
    if len({r["addr"] for r in out}) != len(out):
        raise ValueError("view addresses are not unique")
    return out


def compare(old, new):
    """old, new: tree_view records of two consecutive versions. -> Counter of measures."""
    c = Counter()
    # Each old occurrence can match once per metric, even for repeated printed labels.
    pairs_old = Counter((r["addr"], r["text"]) for r in old if not r["root"])
    leaves_old = Counter((r["addr"], r["text"]) for r in old if r["leaf"] and not r["blank"])
    old_marks = {k for r in old for k, _ in r["own"]}
    for r in new:
        if r["root"]:
            continue
        pair = r["addr"], r["text"]
        same = pairs_old[pair] > 0
        if same:
            pairs_old[pair] -= 1
        for g in ("", ".provision" if r["kind"] == "provision" else None, "." + klass(r["kind"])):
            if g is not None:
                c["nodes" + g] += 1
                c["nodes_same" + g] += same
    # independent recall: leaves matched by text alone
    to = Counter(r["text"] for r in old if r["leaf"] and not r["blank"])
    tn = Counter(r["text"] for r in new if r["leaf"] and not r["blank"])
    ao = {r["text"]: r["addr"] for r in old if r["leaf"] and to[r["text"]] == 1}
    for r in new:
        if r["leaf"] and not r["blank"] and tn[r["text"]] == 1 and r["text"] in ao:
            for g in ("", "." + klass(r["kind"])):
                c["text_matched" + g] += 1
                c["text_matched_addr_same" + g] += ao[r["text"]] == r["addr"]
    # changed or new leaves and their evidence
    for r in new:
        if not r["leaf"] or r["blank"]:
            continue
        pair = r["addr"], r["text"]
        if leaves_old[pair] > 0:
            leaves_old[pair] -= 1
            c["unchanged_leaves"] += 1
            s, e = r["span"]
            c["unchanged_in_new_mark"] += any(k not in old_marks and ms <= s and e <= me
                                              for k, (ms, me) in r["marks"])
            continue
        s, e = r["span"]
        cover = [k for k, (ms, me) in r["marks"] if ms <= s and e <= me]
        # a new mark lying wholly inside this leaf (e.g. one replaced amount) also locates the change here
        inside = [k for k, (ms, me) in r["marks"] if s <= ms and me <= e and ms < me and k not in old_marks]
        if any(k not in old_marks for k in cover):
            why = "explained"
        elif inside:
            why = "explained"
            c["explained_mark_inside" + "." + klass(r["kind"])] += 1
        elif cover:
            why = "covered_old_mark_only"
        elif any(ms < e and s < me for _, (ms, me) in r["marks"]):
            why = "overlap_only"
        else:
            why = "no_mark"
        on_leaf = why == "explained" and any(k not in old_marks and ((ms <= s and e <= me) or (s <= ms and me <= e))
                                             for k, (ms, me) in r["own"])
        for g in ("", "." + klass(r["kind"])):
            c["changed" + g] += 1
            c[why + g] += 1
            c["explained_on_leaf" + g] += on_leaf
    return c


def series(trees):
    """trees: [(expression, tree)] of one work -> consecutive pairs in date order; undated expressions and
    days outside the calendar are left out (counted by the caller)."""
    dated = sorted((e, t) for e, t in trees if calendar_ok(e))
    return list(zip(dated, dated[1:]))


def rates(c):
    f = lambda a, b: round(100.0 * c[a] / c[b], 2) if c[b] else None
    out = {}
    for g in (".provision", ".structural", ".other"):
        out["stable" + g] = f("nodes_same" + g, "nodes" + g)
    for g in (".structural", ".other"):
        out["recall" + g] = f("text_matched_addr_same" + g, "text_matched" + g)
        out["explained" + g] = f("explained" + g, "changed" + g)
        out["explained_mark_inside" + g] = f("explained_mark_inside" + g, "changed" + g)
    return dict(out,stable=f("nodes_same", "nodes"), recall=f("text_matched_addr_same", "text_matched"),
                explained=f("explained", "changed"), explained_on_leaf=f("explained_on_leaf", "changed"),
                unchanged_in_new_mark=f("unchanged_in_new_mark", "unchanged_leaves"))
