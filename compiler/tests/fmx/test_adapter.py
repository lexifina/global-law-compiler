"""Adapter tests on a synthetic Formex 4 consolidated act (no corpus file is read)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from compiler.ids import keys
from glcv.bundle import Bundle
from glcv.checks import run_all
from glcv.accept import Corpus
from compiler.frontends.fmx import adapter
from compiler.frontends.fmx.scan import scan, text_of

DOC = ("<CONS.ACT><INFO.CONSLEG><P>Consolidated text</P></INFO.CONSLEG><CONS.DOC>"
       "<TITLE><TI><P>Regulation (EU) 1/2020</P></TI></TITLE>"
       "<PREAMBLE><GR.CONSID><CONSID><NP><NO.P>(1)</NO.P><TXT>A recital, see "
       "<REF.DOC.OJ COLL=\"L\" NO.OJ=\"10\" DATE.PUB=\"20200101\" PAGE.FIRST=\"1\">OJ L 10, 1.1.2020, p. 1</REF.DOC.OJ>"
       ".</TXT></NP></CONSID></GR.CONSID></PREAMBLE>"
       "<ENACTING.TERMS><DIVISION><TITLE><TI><P>CHAPTER I</P></TI><STI><P>General</P></STI></TITLE>"
       "<ARTICLE IDENTIFIER=\"001\"><TI.ART>Article 1</TI.ART><STI.ART><P>Scope</P></STI.ART>"
       "<PARAG IDENTIFIER=\"001.001\"><NO.PARAG>1.</NO.PARAG><ALINEA>"
       "<?CLG.MDFO ID=\"m1\" ACTIVE.DOC=\"32021R0002\" ACTION=\"REPLACEMENT\"?>This applies"
       "<?CLG.MDFC IDREF=\"m1\"?> under <LINK URI=\"http://data.europa.eu/eli/reg/2019/5/oj\">Regulation 2019/5</LINK>"
       " and <LINK URI=\"https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31964L0432\">Directive 64/432</LINK>."
       "</ALINEA></PARAG>"
       "<PARAG IDENTIFIER=\"001.002\"><NO.PARAG>2.</NO.PARAG><ALINEA>Second, inserting:"
       "<QUOT.S><ARTICLE IDENTIFIER=\"001\"><TI.ART>Article 1</TI.ART><ALINEA>Quoted article.</ALINEA></ARTICLE>"
       "</QUOT.S></ALINEA></PARAG></ARTICLE></DIVISION></ENACTING.TERMS></CONS.DOC>"
       "<CONS.ANNEX><TITLE><TI><P>ANNEX I</P></TI></TITLE><CONTENTS>"
       "<ARTICLE IDENTIFIER=\"001\"><TI.ART>Article 1</TI.ART><ALINEA>Annex article.</ALINEA></ARTICLE>"
       "</CONTENTS></CONS.ANNEX></CONS.ACT>").encode()

REC = dict(celex="02020R0001-20210101", record_celex="32020R0001", version_date="2021-01-01",
           path="manifestations/x.fmx4.zip", source_url="https://publications.europa.eu/resource/cellar/x/zip",
           retrieved_utc="2026-12-14T16:59:12.953424+00:00", sha256="0" * 64, role="consolidation",
           formex_article_elements=3)


def _build(data=DOC, held=("32020R0001", "31964L0432")):
    out = {}
    tid, st = adapter.emit(out, REC, data, set(held), keys, "run-test", "x.xml")
    blobs = out.pop("_blobs")
    from compiler.frontends.fmx.run import finish
    b = finish(Bundle(manifest={"key_spec": "identity/1@test", "releasable": False, "run": "run-test"},
                      tables=out, blobs=blobs))
    return b, st


def test_article_001_keys_distinct():
    """Body article, quoted article and annex article share IDENTIFIER 001: three distinct provision keys."""
    b, st = _build()
    arts = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert len(arts) == 3 == st["provisions"] == st["articles"]
    pk = [n.get("provision_key") for n in arts]
    assert len(set(pk)) == 3 and all(pk)


def test_labels_and_heads():
    b, _ = _build()
    labs = {n.get("label_raw") for n in b.rows("node")}
    assert {"Article 1", "1.", "2.", "CHAPTER I", "ANNEX I"} <= labs


def test_marks_attached_as_evidence():
    b, st = _build()
    am = [n for n in b.rows("node") if (n.get("ext") or {}).get("amended_by")]
    assert st["marks_spans"] == 1 == st["marks_placed"] and len(am) == 1
    assert am[0]["ext"]["amended_by"][0]["doc"] == "32021R0002" and am[0]["kind"] == "subparagraph"


def test_reference_resolution():
    b, st = _build()
    res = {r["markup"] + ":" + r["resolution"] for r in b.rows("reference")}
    assert res == {"REF.DOC.OJ:not_held", "LINK:not_held", "LINK:resolved"}
    r = [r for r in b.rows("reference") if r["resolution"] == "resolved"][0]
    assert r["target_instrument"] == "w:eu/31964L0432"


def test_stated_count_and_checks_clean():
    b, st = _build()
    assert st["stated"] == 3 and b.rows("stated_count")[0]["count"] == 3
    c = Corpus(); c.works.update({"w:eu/32020R0001", "w:eu/31964L0432"})
    res, _ = run_all(b, c)
    bad = [(r["check"], r["examples"][:2]) for r in res if not r["ok"]]
    assert not bad, bad


def test_stated_withheld_on_mismatch():
    rec = dict(REC, formex_article_elements=2)
    out = {}
    _, st = adapter.emit(out, rec, DOC, set(), keys, "run-test", "x.xml")
    assert st["stated"] is None and "stated_count" not in out


def test_line_ends_normalised_after_references():
    """CR LF, a literal CR and &#13; all become LF in the text layer; text_of keeps the raw view."""
    data = b"<CONS.ACT><ALINEA>a\r\nb&#13;c<![CDATA[d\re]]></ALINEA></CONS.ACT>"
    els, texts = scan(data)
    raw = "".join(text_of(data, t) for t in texts)
    assert "\r" in raw
    A = adapter.parse(data)[0]
    assert b"\r" not in A and A.strip() == b"a\nb\nc" + b"d\ne"


def test_deterministic():
    b1, _ = _build(); b2, _ = _build()
    assert b1.digest() == b2.digest()


def test_expression_needs_a_calendar_day():
    for v, ok in (("2021-01-01", True), ("2024-02-29", True), ("2026-02-29", False), ("2021-1-01", False),
                  ("2024-13-01", False), ("20240229", False), (None, False), (20240229, False),
                  (b"2024-02-29", False)):
        assert adapter.calendar_ok(v) is ok
    e, basis = adapter.expression_of(dict(REC, version_date=None))
    assert (e, basis) == ("ed-" + "0" * 16, "file_sha256")
    out = {}
    adapter.emit(out, dict(REC, version_date="2026-02-29"), DOC, {"32020R0001"}, keys, "run-test", "x.xml")
    t = out["tree"][0]
    assert t["build_spec"]["expression"] == "ed-" + "0" * 16
    assert t["ext"]["version_date_rejected"] == "2026-02-29"


def test_unlabelled_step_counts_same_kind_only():
    """Dropping the preamble (another kind) leaves the provision keys of an unlabelled annex unchanged."""
    bare = DOC.replace(b"<TITLE><TI><P>ANNEX I</P></TI></TITLE>", b"")
    nopre = bare[:bare.index(b"<PREAMBLE>")] + bare[bare.index(b"</PREAMBLE>") + len(b"</PREAMBLE>"):]
    pk = lambda b: sorted(n["provision_key"] for n in b.rows("node") if n["kind"] == "provision")
    b1, _ = _build(bare)
    b2, _ = _build(nopre)
    assert pk(b1) == pk(b2) and len(pk(b1)) == 3


def test_root_spans_whole_text_with_blank_head_and_tail():
    from glcv.checks import Index, replay_tree
    data = DOC.replace(b"<CONS.ACT>", b"<CONS.ACT>\n\n", 1).replace(b"</CONS.ACT>", b"\n</CONS.ACT>")
    A, root, *_ = adapter.parse(data)
    assert A.startswith(b"\n\n") and A.endswith(b"\n")
    assert (root.s, root.e) == (0, len(A))
    b, _ = _build(data)
    ix = Index(b)
    r = [n for n in b.rows("node") if not n.get("parent_key")]
    assert len(r) == 1
    rebuilt, gaps = replay_tree(ix, r[0])
    assert list(rebuilt.values()) == [A] and not gaps


def test_compound_annex_steps():
    """FLAG-10338: distinct annex titles must scope their Article 1 independently."""
    from compiler.frontends.fmx.labels import canon
    keys_seen = set()
    for suffix, step in [('XIII', 'xiii'), ('XIII.1', 'xiii.1'), ('II', 'ii'),
                         ('II A', 'iia'), ('II B', 'iib'), ('II C', 'iic'),
                         ('22-01', '22%2D01'), ('22-02', '22%2D02')]:
        title = 'ANNEX ' + suffix
        b, _ = _build(DOC.replace(b'ANNEX I', title.encode() + b'</P><P>A description'))
        annex = next(n for n in b.rows('node') if n['kind'] == 'annex')
        assert annex['label_raw'] == title
        assert canon(annex['label_raw']) == step
        pk = [n['provision_key'] for n in b.rows('node') if n['kind'] == 'provision'][-1]
        assert pk and pk not in keys_seen
        keys_seen.add(pk)


def test_annex_designation_boundaries():
    from compiler.frontends.fmx.labels import annex_label
    assert annex_label('ANNEX II\u00a0B\nSOIL ANALYSIS') == 'ANNEX II\u00a0B'
    assert annex_label('ANNEX II BUDGET') == 'ANNEX II'
    assert annex_label('ANNEX II A description') == 'ANNEX II'
    assert annex_label('ANNEX II\nB') == 'ANNEX II'
    assert annex_label('ANNEX\nI') == 'ANNEX'
    assert annex_label('APPENDIX 2.1\nDetails') == 'APPENDIX 2.1'
    assert annex_label('ANNEX IIa') == 'ANNEX IIa'
