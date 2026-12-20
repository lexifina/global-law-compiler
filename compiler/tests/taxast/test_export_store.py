"""export_store: a tiny build-store shard in tmp_path -> taxast/1 file + listing (README section 8)."""
import hashlib
import json
import os

from compiler.frontends.taxast import export_store, handoff, importer

TEXT = ("Regulation 1\nArticle 1\nScope\nThis applies (a) here; (b) there.\n"
        "Annex\nRate\t10\nBand\t20.5\n").encode()
TH = hashlib.sha256(TEXT).hexdigest()
SRC = "ab" * 32


def rng(s, nth=0):
    a = -1
    for _ in range(nth + 1):
        a = TEXT.index(s.encode(), a + 1)
    return [[TH, a, a + len(s.encode()), None]]


def node(key, parent, ord_, kind, seg, label=None):
    return {"node_key": key, "parent_key": parent, "ord": ord_, "kind": kind, "label_raw": label,
            "segments": seg, "tree_id": "t:x"}


def shard(tmp_path):
    sh = tmp_path / "s00"
    (sh / "tables").mkdir(parents=True)
    (sh / "blobs").mkdir()
    (sh / "blobs" / TH).write_bytes(TEXT)
    rows = [node("n:r", None, 1, "instrument", [[TH, 0, len(TEXT), None]]),
            node("n:h", "n:r", 1, "heading", rng("Regulation 1")),
            node("n:p", "n:r", 2, "provision", rng("Article 1\nScope\nThis applies (a) here; (b) there."),
                 "Article 1"),
            node("n:ph", "n:p", 1, "heading", rng("Scope")),
            node("n:a", "n:p", 2, "point", rng("(a) here;"), "(a)"),
            node("n:b", "n:p", 3, "point", rng("(b) there."), "(b)"),
            node("n:x", "n:r", 3, "annex", rng("Annex\nRate\t10\nBand\t20.5\n"), "Annex"),
            node("n:t", "n:x", 1, "table", rng("Rate\t10\nBand\t20.5\n")),
            node("n:r1", "n:t", 1, "row", rng("Rate\t10")),
            node("n:c1", "n:r1", 1, "cell", rng("Rate")),
            node("n:c2", "n:r1", 2, "cell", rng("10")),
            node("n:r2", "n:t", 2, "row", rng("Band\t20.5")),
            node("n:c3", "n:r2", 1, "cell", rng("Band")),
            node("n:c4", "n:r2", 2, "cell", rng("20.5"))]
    tabs = {"rendition": [{"expression": "2026-01-01", "rendition_id": "r:1", "text": TH, "work": "w:x"}],
            "tree": [{"build_spec": {"digests": {"parser": "p-1"}}, "expression": "2026-01-01",
                      "rendition": "r:1", "root_key": "n:r", "tree_id": "t:x"}],
            "node": rows,
            "text": [{"acquisition": "acq:1", "source_sha256": SRC, "text_sha256": TH}],
            "source": [{"bytes": 99, "source_sha256": SRC}],
            "acquisition": [{"acquisition_id": "acq:1", "holding": "/h/x.zip", "licence": "L",
                             "path": "x.zip!a.xml", "retrieved_at": "2026-12-01T00:00:00Z",
                             "retrieved_from": "https://example.invalid/x"}]}
    for name, rs in tabs.items():
        with open(sh / "tables" / (name + ".jsonl"), "w") as f:
            for r in rs:
                f.write(json.dumps(r) + "\n")
    return sh


def test_export_store_shard(tmp_path):
    sh = shard(tmp_path)
    out = tmp_path / "out"
    sel = [{"rendition": "r:1", "cc": "XX", "act": "R1", "style": "eu", "lang": "en"}]
    rep = export_store.run(str(sh), sel, str(out))
    assert len(rep) == 1
    r = rep[0]
    assert r["file"] == "taxast/XX/R1@2026-01-01.json"
    assert r["integrity_faults"] == 0
    assert r["accounting"]["unaccounted"] == 0 and r["accounting"]["row_cell"] == 6
    assert r["content"]["equal"] and r["content"]["root_only_chars"] == 0
    raw = (out / r["file"]).read_bytes()
    doc = json.loads(raw)
    assert list(doc) == ["format", "cc", "act", "title", "lang", "source", "versions", "nodes",
                         "stats", "provenance"]
    assert doc["title"] == "Regulation 1"
    assert doc["source"] == {"file": "x.zip!a.xml", "sha256": SRC, "bytes": 99, "parser": "glc-core/p-1",
                             "url": "https://example.invalid/x"}
    assert doc["versions"] == [{"version_id": "2026-01-01", "in_force_from": "2026-01-01",
                                "in_force_to": None, "amending_act": None}]
    assert doc["provenance"]["licence"] == "L" and doc["provenance"]["acquisition_id"] == "acq:1"
    ids = [n["id"] for n in doc["nodes"]]
    assert ids == ["XX/R1/art.1", "XX/R1/art.1/a", "XX/R1/art.1/b", "XX/R1/annex", "XX/R1/annex/1"]
    t = doc["nodes"][-1]
    assert t["kind"] == "table" and list(t)[12:] == ["cols", "rows", "num_rows", "core"]
    assert t["rows"] == [["Rate", "10"], ["Band", "20.5"]]
    assert t["num_rows"] == [[None, 10.0], [None, 20.5]]
    assert t["text"] == "Rate | 10; Band | 20.5" and t["text_sha1"] == importer.sha1_rule(t["text"])
    assert doc["nodes"][0]["title"] == "Scope"
    importer.integrity(doc)
    back = handoff.read(str(out / "ast_trees.jsonl"))
    assert back == [{"act_address": "XX/R1", "lang": "en", "date": "2026-01-01", "tree_key": "t:x",
                     "origin": "built", "store_place": "taxast/XX/R1@2026-01-01.json"}]


def test_file_name():
    assert export_store.file_name("uksi/2025/969", "made") == "uksi-2025-969@made.json"
