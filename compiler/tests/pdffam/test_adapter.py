"""Adapter, shard and replay tests on synthetic PDFs (pdffam)."""
import json, os, shutil, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
for p in (ROOT, os.path.join(ROOT, "compiler", "tests"), HERE):
    sys.path.insert(0, p)
from glcv.checks import run_all
from compiler.frontends.pdffam import adapter, run as R
from compiler.frontends.pdffam import extract as X
from pdffam.test_extract import make_pdf

DOC = [["LAW No. 5 OF 2020", "On roads", "Preamble text here.", "CHAPTER I", "General", "Article 1",
        "This law applies.", "Article 2", "Words defined.", "3"],
       ["LAW No. 5 OF 2020", "Article 3", "More words.", "CHAPTER II", "Final", "Article 4", "In force.", "4"],
       None,
       ["LAW No. 5 OF 2020", "Article 5", "Last.", "5"]]


def rec(data, path="a/b.pdf", root="/hold/xx", act="acts/law-5.md", h=None):
    return dict(unit="n:xx-test", root=root, path=path, sha256=h or adapter.sha(data), act=act,
                meta={"title": "Law 5"}, licence="test-licence", retrieved_from="https://example.invalid/law5.pdf",
                retrieved_at="2026-12-01T00:00:00Z", stated_sha_ok=None)


def bundle_of(pairs):
    """pairs: [(bytes, record)] -> (Bundle, stats) through run.build with an in-memory reader."""
    by = {(r["root"], r["path"]): d for d, r in pairs}
    groups = list(R.group([r for _, r in pairs]).items())
    return R.build("n:xx-test", groups, "dev", read=lambda r: by[(r["root"], r["path"])])


def failed(b):
    res, _ = run_all(b)
    return [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]


def test_chapters_articles_furniture_all_checks():
    pdf = make_pdf(DOC)
    b, st = bundle_of([(pdf, rec(pdf))])
    assert failed(b) == []
    nodes = b.rows("node")
    assert [n.get("label_raw") for n in nodes if n["kind"] == "provision"] == ["Article %d" % i for i in range(1, 6)]
    assert sum(1 for n in nodes if n["kind"] == "division") == 2
    assert sum(1 for n in nodes if n["kind"] == "furniture") >= 3          # page numbers and running heads
    assert st[0]["provisions"] == 5 and st[0]["sha_ok"] and st[0]["errors"] == [] and st[0]["tree_id"]
    assert [r["at"]["page"] for r in b.rows("notread")] == [3]               # textless page listed, not guessed
    assert all("pages" in n["ext"] and n["ext"]["pages"][0] for n in nodes)


def test_span_over_two_pages():
    pdf = make_pdf([["Article 1", "First part of the text."], ["continued on the next page.", "Article 2", "End."]])
    b, _ = bundle_of([(pdf, rec(pdf))])
    a1 = [n for n in b.rows("node") if n.get("label_raw") == "Article 1"][0]
    assert a1["ext"]["pages"] == [1, 2]
    assert failed(b) == []


def test_shallow_document():
    pdf = make_pdf([["Some notice of the ministry.", "It has no numbered parts at all."]])
    b, st = bundle_of([(pdf, rec(pdf))])
    assert st[0]["provisions"] == 0 and st[0]["tree_id"]
    assert failed(b) == []


def test_all_textless_document():
    pdf = make_pdf([None, None])
    b, st = bundle_of([(pdf, rec(pdf))])
    assert st[0]["tree_id"] is None and st[0]["shallow"]
    assert [r["at"]["page"] for r in b.rows("notread")] == [1, 2]
    assert b.rows("text") == [] and len(b.rows("source")) == 1
    assert failed(b) == []


def test_empty_final_page():
    pdf = make_pdf([["Article 1", "Text."], None])
    x = X.extract(pdf)
    assert x["pages"] == 2 and x["textless"] == [2] and [p for p, _, _ in x["page_map"]] == [1]


def test_separator_bytes():
    pdf = make_pdf([["Article 1", "One."], ["Article 2", "Two."]])
    x = X.extract(pdf)
    assert b"\f" not in x["text"] and b"\r" not in x["text"]
    pm = x["page_map"]
    assert pm[0][1] == 0 and pm[0][2] == pm[1][1] and pm[-1][2] == len(x["text"])
    assert all(x["text"][a:z].endswith(b"\n") for _, a, z in pm)


def test_reverse_order_two_paths():
    pdf = make_pdf(DOC)
    r1, r2 = rec(pdf, path="a/one.pdf"), rec(pdf, path="z/two.pdf", act=None)
    b1, _ = bundle_of([(pdf, r1), (pdf, r2)])
    b2, _ = bundle_of([(pdf, r2), (pdf, r1)])
    assert len(b1.rows("source")) == 1 and len(b1.rows("acquisition")) == 2 and len(b1.rows("tree")) == 1
    assert b1.digest() == b2.digest()
    assert failed(b1) == []


def test_multibyte_spans():
    pages = ["Գլուխ 1\nԸնդհանուր դրույթներ\nՀոդված 1\nԱյս օրենքը կարգավորում է։\n",
             "Հոդված 2\nԴրույթ երկրորդ։\n", "ޖަދުވަލު 1\nމާއްދާ\n"]
    text, pm, pos = b"", [], 0
    for i, p in enumerate(pages, 1):
        t = p.encode("utf-8"); pm.append([i, pos, pos + len(t)]); text += t; pos += len(t)
    root, st = adapter.build(text, pm)
    stack = [root]
    while stack:
        n = stack.pop(); stack += n.children
        sp = n.span()
        if sp:
            text[sp[0]:sp[1]].decode("utf-8")                                   # whole characters only
    labs = []
    def w(n):
        if n.kind == "provision": labs.append(n.label)
        for c in n.children: w(c)
    w(root)
    assert labs == ["Հոդված 1", "Հոդված 2"]


def test_replacement_char_is_suspect():
    assert X.page_quality("Article \ufffd\ufffd\ufffd x") == "suspect"
    assert X.page_quality("Article one applies.") == "text"


def test_shard_write_validator_and_replay_separate():
    pdf, pdf2 = make_pdf(DOC), make_pdf([["Article 1", "Other law."], None])
    d = tempfile.mkdtemp(prefix="pdffam-test-")
    try:
        b, st = bundle_of([(pdf, rec(pdf)), (pdf2, rec(pdf2, path="c/d.pdf", act="acts/other.md"))])
        v = R.write_shard(os.path.join(d, "s00"), b, st, {"host": "test"})
        assert v["validator_ok"] and v["replay_ok"] and v["texts"] == 2 and v["text_ok"] == 2, v
        m = json.load(open(os.path.join(d, "s00", "manifest.json")))
        assert m["validator"]["ok"] and m["replay"]["ok"] and m["sources"] == 2
        lines = [json.loads(l) for l in open(os.path.join(d, "s00", "stats.jsonl"))]
        assert all({"id", "nodes", "provisions", "stated", "sha_ok", "unparsed", "references", "tree_id",
                    "errors"} <= set(s) for s in lines)
        bp = os.path.join(d, "s00", "blobs", adapter.sha(pdf2))
        open(bp, "wb").write(pdf2 + b"x")                                       # tamper one blob
        rep = R.replay(os.path.join(d, "s00"))
        assert not rep["ok"] and rep["blob_fail"] == 1 and rep["text_ok"] == 1
    finally:
        shutil.rmtree(d)


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok  ", k)
            except Exception as e:
                bad += 1; print("FAIL", k, repr(e)[:300])
    sys.exit(1 if bad else 0)
