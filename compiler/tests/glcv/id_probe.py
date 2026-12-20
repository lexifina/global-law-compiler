"""Independent probe of the identity core's key functions: the same keys in two processes with
different hash seeds, the expression key kept when a new build cuts the same enacted words into
other spans at other offsets (and changed when a word changes), occurrence keys changing with
the build, and malformed input refused. Synthetic data only; every assertion is made here.
Usage: python id_probe.py <clone root>. Each value is [right, examined]."""
import sys, json, hashlib, random, subprocess, os

WORDS = "the a of shall may not person court duty łódź straße 法 第 條 ἄρθρον".split()

def rows(clone, shift, recut, build, alter):
    sys.path.insert(0, clone)
    from compiler.ids import keys, canon
    rnd = random.Random(20261215); cut = random.Random(7); out = []
    for i in range(200):
        body = "\n".join(" ".join(rnd.choice(WORDS) for _ in range(rnd.randint(3, 12)))
                         for _ in range(rnd.randint(1, 4))) + (" altered" if alter else "")
        head = ("x" * shift + "\n" if shift else "") + "Label %d\n" % i
        tb = (head + body + "\nfurniture\n").encode(); a = len(head.encode()); b = a + len(body.encode())
        th, texts = text_of(keys, tb)
        spans = [(th, a, b)]
        if recut:
            at = sorted({a + len(body[:k].encode()) for k in cut.sample(range(1, len(body)), 3)})
            edges = [a] + at + [b]
            spans = [(th, a, a)] + [(th, x, y) for x, y in zip(edges, edges[1:])] + [(th, b, b)]
        tree = canon.hashed_key("tree", [build, str(i)]); ck = keys.content_key(body)
        kid = keys.subtree_key(keys.content_key("child " + body), "paragraph", [])
        out.append(dict(i=i, text=keys.text_key(tb), content=ck, node=keys.node_key(tree, [1, i + 1]),
                        subtree=keys.subtree_key(ck, "provision", [("paragraph", kid)]),
                        pexpr=keys.pexpr_key(keys.enacted_text(texts, spans))))
    return out

def text_of(keys, tb):
    for th in (hashlib.sha256(tb).hexdigest(), keys.text_key(tb)):
        try:
            keys.enacted_text({th: tb}, [(th, 0, 1)]); return th, {th: tb}
        except Exception: pass
    raise SystemExit("no accepted form of the text hash")

def planted(clone):
    sys.path.insert(0, clone)
    from compiler.ids import keys, canon
    tree = canon.hashed_key("tree", ["t"]); ck = keys.content_key("a b"); sk = keys.subtree_key(ck, "provision", [])
    tb = "abc é def".encode(); th, tx = text_of(keys, tb); n = len(tb); e = keys.enacted_text
    kinds = dict(
        node_bad_tree=lambda: keys.node_key("tree:zz", [1]), node_tree_of_other_kind=lambda: keys.node_key(ck, [1]),
        node_ord_zero=lambda: keys.node_key(tree, [0]), node_ord_negative=lambda: keys.node_key(tree, [-1]),
        node_ord_bool=lambda: keys.node_key(tree, [True]), node_ord_text=lambda: keys.node_key(tree, ["1"]),
        node_ord_float=lambda: keys.node_key(tree, [1.0]),
        subtree_bad_content=lambda: keys.subtree_key("x", "provision", []),
        subtree_content_of_other_kind=lambda: keys.subtree_key(sk, "provision", []),
        subtree_empty_kind=lambda: keys.subtree_key(ck, "", []),
        subtree_not_read_text=lambda: keys.subtree_key(ck, "provision", [], not_read="yes"),
        subtree_child_three_parts=lambda: keys.subtree_key(ck, "provision", [("p", sk, 1)]),
        subtree_child_empty_kind=lambda: keys.subtree_key(ck, "provision", [("", sk)]),
        subtree_child_wrong_key_kind=lambda: keys.subtree_key(ck, "provision", [("p", ck)]),
        span_two_parts=lambda: e(tx, [(th, 0)]), span_unregistered_text=lambda: e(tx, [("0" * 64, 0, 1)]),
        span_start_after_end=lambda: e(tx, [(th, 5, 2)]), span_past_end=lambda: e(tx, [(th, 0, n + 5)]),
        span_cuts_character=lambda: e(tx, [(th, 0, 5)]), span_offset_text=lambda: e(tx, [(th, "0", 3)]),
        span_negative_start=lambda: e(tx, [(th, -1, 3)]), span_offset_bool=lambda: e(tx, [(th, True, 3)]))
    got = {}
    for name, f in kinds.items():
        try: f(); got[name] = "accepted"
        except Exception as x: got[name] = type(x).__name__
    return got

def main(clone):
    me = os.path.abspath(__file__); outs = []
    for seed in ("1", "987654"):
        p = subprocess.run([sys.executable, "-B", me, clone, "--rows"], capture_output=True,
                           env=dict(os.environ, PYTHONHASHSEED=seed))
        outs.append(p.stdout if p.returncode == 0 else b"")
    a, b = (o.splitlines() for o in outs)
    out = {"two_processes_same_keys": [sum(x == y for x, y in zip(a, b)) if len(a) == len(b) else 0, max(len(a), len(b), 1)],
           "two_processes_output_sha256": [hashlib.sha256(o).hexdigest() for o in outs]}
    base = rows(clone, 0, False, "b1", False); new = rows(clone, 37, True, "b2", False); alt = rows(clone, 0, False, "b1", True)
    n = len(base); eq = lambda k, other: sum(x[k] == y[k] for x, y in zip(base, other))
    out["text_changed_by_the_new_extraction"] = [n - eq("text", new), n]
    out["expression_key_kept_on_recut_spans_and_shifted_offsets"] = [eq("pexpr", new), n]
    out["content_and_subtree_keys_kept"] = [min(eq("content", new), eq("subtree", new)), n]
    out["occurrence_key_changes_with_the_build"] = [n - eq("node", new), n]
    out["expression_key_changes_when_a_word_changes"] = [n - eq("pexpr", alt), n]
    got = planted(clone)
    out["malformed_input_refused_as_identity_error"] = [sum(v == "IdentityError" for v in got.values()), len(got)]
    out["malformed_input_not_refused"] = {k: v for k, v in got.items() if v != "IdentityError"}
    return out

if __name__ == "__main__":
    if sys.argv[2:] == ["--rows"]:
        for r in rows(sys.argv[1], 0, False, "b1", False): print(json.dumps(r, sort_keys=True))
    else: print(json.dumps(main(sys.argv[1]), indent=1))
