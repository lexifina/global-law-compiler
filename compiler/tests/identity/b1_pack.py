"""B1 evidence pack of the identity core (step 0).

Input: the seven byte-identical files seadused/<act>/para-016.md of the held Estonian
repository (14 bytes each). One tree per file: an instrument root over the whole file and one
provision over its first 13 bytes. A tree over one file is a fixture of that file, not a tree
of the act. The build specification digests are hashes of fixed names: a fixture
specification, not a parser. Every key comes from compiler.ids; nothing here reads a clock.

    python -m compiler.tests.identity.b1_pack --corpus <estonia-law> --commit <commit> --out <folder>
"""
import argparse
import json
import os

from compiler.ids import CONTRACT_VERSION, keys as K, manifest, spans
from compiler.ids.canon import IdentityError, sha256_hex
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.lineage import Lineage
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones

TEXT = "# § 16.\n\n–\n".encode("utf-8")
SHA = "6f3459104b73dbe5c825827b1e66e2a356b277f661a539f20d36eed3ac947911"
ACTS = ("ees", "ers", "npals", "nts", "ports", "sovs", "vks")
HOLDING, REVISION = "estonia-law", "cef0007f8c4a292578f9eb76c441e86bb2605f75"
ORIGIN = "https://github.com/lexifina/estonia-law.git"
LICENCE = ("statute text: not protected (Autoriõiguse seadus § 5 p 3); history, messages, tables: CC0 1.0 "
           "(repository LICENSE)")
GENERATION, OBSERVED, STORE = "b1", "2026-12-16T00:00:00Z", "core"
SPEC = {s: sha256_hex(("glc-core-id/b1-fixture/" + s).encode("ascii")) for s in K.BUILD_SPEC_FIELDS}
PROVISION = (0, 13)     # "# § 16." LF LF en dash; the root keeps the last line feed
ENACTED = (10, 13)      # the en dash: every word this provision has at this revision
NODE = {"ord": 1, "ord_source": "file_order", "basis": "file_layout", "state_printed": "text", "quality": "ok"}


def path_of(act):
    return "seadused/%s/para-016.md" % act


def rows(acts=ACTS):
    """Every table row and the five identity stores. The order of `acts` has no effect."""
    acts = sorted(acts)
    if len(set(acts)) != len(acts) or sha256_hex(TEXT) != SHA:
        raise IdentityError("b1_input", "the acts are distinct and the text is the held one")
    reg = Registry()
    cw, lin, tomb = Crosswalk(reg), Lineage(), Tombstones()
    th = K.text_key(TEXT)
    acq = {a: K.acquisition_key(SHA, HOLDING, path_of(a), "commit", REVISION) for a in acts}
    rec = spans.text_record(TEXT, TEXT, "identity@1", sha256_hex(b""), "as_received", acquisition=acq[acts[0]])
    text = {k: rec[k] for k in ("text_sha256", "acquisition", "source_sha256", "extractor", "offset_unit", "method")}
    run = K.run_key(CONTRACT_VERSION, "b1-fixture@1", SPEC["rules"],
                    sha256_hex("\n".join(path_of(a) for a in acts).encode("utf-8")))
    t = {"source": [{"source_sha256": SHA, "bytes": len(TEXT)}], "text": [text], "acquisition": [],
         "rendition": [], "tree": [], "node": [], "provision": [], "crosswalk": []}
    pexpr = K.pexpr_key(K.enacted_text({th: TEXT}, [(th,) + ENACTED]))
    c_root = K.content_key(TEXT[PROVISION[1]:].decode("utf-8"))
    c_prov = K.content_key(TEXT[PROVISION[0]:PROVISION[1]].decode("utf-8"))
    b_prov = K.subtree_key(c_prov, "provision", [])
    b_root = K.subtree_key(c_root, "instrument", [("provision", b_prov)])
    for a in acts:
        w = reg.mint("work", "first_seen", GENERATION)
        x = reg.mint("expression", "first_seen", GENERATION)
        m = K.rendition_key(x, "marked_text", [(th, "identity@1")])
        tree = K.tree_key(w, x, m, SPEC)
        root, prov = K.node_key(tree, []), K.node_key(tree, [1])
        out = resolve(reg, cw, lin, tomb, GENERATION, w, x, m, [occurrence(prov, "para:16", pexpr, "§ 16.")],
                      observed_at=OBSERVED)
        t["acquisition"].append({
            "acquisition_id": acq[a], "source_sha256": SHA, "media_type": "text/markdown", "holding": HOLDING,
            "path": path_of(a), "commit": REVISION, "retrieved_from": ORIGIN, "robots_state": "not_recorded",
            "licence": LICENCE, "authority": "third_party"})
        t["rendition"].append({"rendition_id": m, "expression": x, "work": w, "format": "marked_text",
                               "components": [th], "recipe": ["identity@1"]})
        t["tree"].append({"tree_id": tree, "rendition": m, "build_spec": dict(SPEC), "root_key": root,
                          "origin": "built", "first_run": run, "work": w, "expression": x})
        t["node"].append(dict(NODE, tree_id=tree, node_key=root, parent_key=None, kind="instrument",
                              segments=[[th, 0, len(TEXT), None]], content_key=c_root, subtree_key=b_root))
        t["node"].append(dict(NODE, tree_id=tree, node_key=prov, parent_key=root, kind="provision",
                              label_raw="§ 16.", label_source="text", segments=[[th, PROVISION[0], PROVISION[1], None]],
                              content_key=c_prov, subtree_key=b_prov))
        t["provision"].append({"provision_key": out[0]["provision_key"], "pexpr": pexpr, "work": w, "expression": x,
                               "rendition": m, "tree_id": tree, "node_key": prov, "address": "para:16",
                               "label": "§ 16."})
        t["crosswalk"] += out
    stores = {"registry": reg.snapshot(), "aliases": cw.alias_snapshot(), "occurrences": cw.snapshot(),
              "lineage": lin.snapshot(), "tombstones": tomb.snapshot()}
    return t, stores, manifest.build(GENERATION, stores)


IDENTITY_PIN = "97e42aad3cd9de74dd704ed90738f0651e7b2425"      # keys/1: see KEYS_PIN.md
HARNESS_PIN = "8056a4af4e7707168aa5c2b249959d2743453568"


def line(row):
    return json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(",", ":")) + "\n"


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".part", "wb") as f:
        f.write(data if type(data) is bytes else data.encode("utf-8"))
    os.replace(path + ".part", path)


def write(out, commit, corpus=None, stated=None, acts=ACTS, identity=IDENTITY_PIN, harness=HARNESS_PIN):
    """Write the store, the source map and (last) bundle.json under `out`. `corpus` is the
    absolute folder of the held repository; `stated` maps an act to the number of rows of its
    README that link to the file (left out when not read)."""
    tables, stores, man = rows(acts)
    stated = dict(stated or {})
    tables["stated_count"] = [
        {"tree_id": p["tree_id"], "kind": "provision", "count": stated[a], "basis": "readme_row:seadused/%s/README.md" % a}
        for a, p in zip(sorted(acts), tables["provision"]) if a in stated]
    core = os.path.join(out, STORE)
    put(os.path.join(core, "blobs", SHA), TEXT)
    for name, table in sorted(tables.items()):
        put(os.path.join(core, "tables", name + ".jsonl"), "".join(line(r) for r in table))
    for name, blob in sorted(stores.items()):
        put(os.path.join(core, "identity", name + ".bin"), blob)
    put(os.path.join(core, "identity", "manifest.json"), line(man))
    put(os.path.join(core, "manifest.json"), line({
        "branch": "glc-core-id", "commit": commit, "run": tables["tree"][0]["first_run"], "identity": identity,
        "keys": "keys/1", "generation": GENERATION, "identity_manifest": man["manifest_id"], "releasable": False}))
    smap = []
    for a, p in zip(sorted(acts), tables["provision"]):
        r = {"id": path_of(a), "shard": STORE, "tree_id": p["tree_id"], "source_sha256": SHA,
             "path": os.path.join(corpus or "", path_of(a))}
        if a in stated:
            r.update(stated_provisions=stated[a], count_kind="provision")
        smap.append(r)
    put(os.path.join(out, "sources.jsonl"), "".join(line(r) for r in smap))
    ids = [r["id"] for r in smap]
    bundle = {
        "branch": "glc-core-id", "commit": commit, "harness": harness, "identity": identity, "eligible": ids,
        "seed": "glc-core-id/B1/1", "sample": ids, "store": [STORE], "source_map": "sources.jsonl",
        "stage": "B1", "keys": "keys/1", "generation": GENERATION, "identity_manifest": man["manifest_id"],
        "rows": {k: len(v) for k, v in sorted(tables.items())},
        "input": {"holding": HOLDING, "revision": REVISION, "files": ids, "bytes": len(TEXT), "sha256": SHA},
        "notes": [
            "a tree over one file is a fixture of that file, not a tree of the act",
            "build_spec digests are hashes of fixed names (a fixture specification, not a parser)",
            "the stored root row has ord 1; the key path of the core starts below the root: root = node_key(tree, [])",
            "one text row can name one acquisition: it names the first by path; the other six are in the acquisition table",
            "robots_state is not_recorded: no retrieval record of the holding was read for this pack",
            "stated counts are the rows of each act's README that link to the file"],
    }
    put(os.path.join(out, "bundle.json"), json.dumps(bundle, sort_keys=True, ensure_ascii=False, indent=1) + "\n")
    return bundle


def read_corpus(corpus, acts=ACTS):
    """Check the held files against the text of this pack; read each act's README rows."""
    stated = {}
    for a in acts:
        with open(os.path.join(corpus, path_of(a)), "rb") as f:
            if f.read() != TEXT:
                raise IdentityError("b1_input", "the held file differs: " + path_of(a))
        with open(os.path.join(corpus, "seadused", a, "README.md"), encoding="utf-8") as f:
            n = sum(1 for ln in f if "](para-016.md)" in ln)
        if n:
            stated[a] = n
    return stated


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True); ap.add_argument("--commit", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    corpus = os.path.abspath(a.corpus)
    b = write(a.out, a.commit, corpus, read_corpus(corpus))
    print(json.dumps({"out": a.out, "rows": b["rows"], "identity_manifest": b["identity_manifest"]}))


if __name__ == "__main__":
    main()
