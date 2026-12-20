"""Publisher family dev tests. Runs under pytest or as a plain script (python3 -m compiler.tests.publisher.test_adapter).
Corpus tests read the held files (or a read-only copy named by GLC_PUB_ROOT_<NAME>) and skip a collection
that is not reachable; the scanner fixtures are synthetic."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
import xml.etree.ElementTree as ET
from compiler.frontends.publisher import scan as S, sources, run as R

SAMPLE = 40   # rows per collection, manifest order


def test_scan_compat():
    # common-scanner equivalence fixture (P1 owns the scanner; raw text keeps CR and CDATA bytes)
    raw = b'<r>\r\n&#13;<![CDATA[a\rb]]></r>'
    _, texts = S.scan(raw)
    assert "".join(S.text_of(raw, t) for t in texts) == "\r\n\ra\rb"


def test_scan_text_matches_parser():
    for v in ['<r>1<![CDATA[2]]>3</r>', '<r>x&#x20;&#38;lt;<![CDATA[&gt;]]></r>',
              '\ufeff<r a=">">\u516d<c/>e\u0301</r>', '<r><!-- c -->a<b>c</b>d</r>']:
        raw = v.encode()
        els, texts = S.scan(raw)
        txt = "".join(S.text_of(raw, t) for t in texts)
        assert txt.replace("\r\n", "\n") == "".join(ET.fromstring(raw).itertext())
        for e in els:
            assert raw[e.start:e.start + 1] == b"<" and raw[e.end - 1:e.end] == b">"


def test_scan_rejects():
    for raw in (b'<a></b>', b'<a/><b/>', b'<a>', b'<r>\xff</r>', b''):
        try:
            S.scan(raw)
        except S.ScanError:
            continue
        raise AssertionError("accepted %r" % raw)


def _reachable(name):
    return os.path.exists(sources.manifest_file(name)) and os.path.isdir(sources.root_of(name))


def _sample(name, n=SAMPLE):
    rows = sources.manifest(name)
    # keep every row as 'held' but build only the sample rows
    b, stats, att, n = R.build(name, 0, "dev", rows=rows[:n])
    return b, stats, att


def check_collection(name, n=SAMPLE):
    if not _reachable(name):
        print("skip", name, "(not reachable)"); return
    b, stats, att = _sample(name, n)
    assert all(a["state"] == "emitted" for a in att), [a for a in att if a["state"] != "emitted"][:3]
    for s in stats:
        assert s["unparsed"] == 0, s
        assert s["sha_ok"], s
        assert s["stated"] is None or s["provisions"] == s["stated"], s
    v = R.verdicts(b, stats)
    assert v["validator_ok"], [(k, x["examples"]) for k, x in v["validator"].items() if not x["ok"]]
    assert v["byte_replay"]["passed"] == len(stats), v["byte_replay"]
    b2, _, _ = _sample(name, n)
    assert b.digest() == b2.digest(), "build not deterministic"
    print("ok", name, len(stats), "trees")


def test_california():
    check_collection("united-states-california-law")


def test_us_code():
    check_collection("united-states-code-law")


def test_germany():
    check_collection("germany-federal-legislation-law")


def test_italy_senate_akn():
    # 96-file dev sample (25 bill texts, 19+25 sitting reports, 27 amendments incl. an equal-bytes pair); no publisher count is stated
    check_collection("italy-law-senate-akn", 100)


def test_akn_ref_target():
    from compiler.frontends.publisher import profiles as Pr
    ids = {"p1": ("TLCPerson", "http://dati.senato.it/osr/Persona/1"), "ar1": ("activeRef", "http://dati.senato.it/DDL/14/3")}
    assert Pr.akn_ref_target(ids, None, "#p1") is None
    assert Pr.akn_ref_target(ids, None, "#ar1") == "http://dati.senato.it/DDL/14/3"
    assert Pr.akn_ref_target(ids, None, "#zz") == "#zz"
    assert sources.resolve("italy-law-senate-akn", "#zz", set(), "w:it/x")["resolution"] == "self"
    assert sources.resolve("italy-law-senate-akn", "http://dati.senato.it/DDL/14/3", set(), "w:it/x")["resolution"] == "not_held"


def test_equal_bytes_two_acquisitions():
    # Table 31: byte identity is not acquisition identity. Two Senate amendments filed at two paths
    # with equal bytes (senato/14/00077816-em and senato/14/00077834-em, one git blob) give two
    # acquisition rows with distinct ids, both naming the same source_sha256.
    name = "italy-law-senate-akn"
    if not _reachable(name):
        print("skip", name, "(not reachable)"); return
    rows = sources.manifest(name)
    pair = [r for r in rows if r["path"].endswith(("/00077816-em.akn.xml", "/00077834-em.akn.xml"))
            and "/senato/leg-14/" in r["path"]]
    assert len(pair) == 2, [r["path"] for r in pair]
    b, stats, att, _ = R.build(name, 0, "dev", rows=pair)
    assert all(a["state"] == "emitted" for a in att), att
    acq = b.rows("acquisition") if hasattr(b, "rows") else b.tables["acquisition"]
    ids = [a["acquisition_id"] for a in acq]
    assert len(ids) == len(set(ids)), "duplicate acquisition_id"
    by = {}
    for a in acq:
        by.setdefault(a["source_sha256"], set()).add(a["path"])
    assert any(len(v) > 1 for v in by.values()), "sample lacks an equal-bytes pair"


def test_git_blob_pin():
    assert sources.file_hash("italy-law-senate-akn", b"hello\n") == "ce013625030ba8dba906f756967f9e9ca394464a"


def _akn_kinds(xml):
    from compiler.frontends.publisher import adapter as Ad, profiles as Pr
    A, root, cx, texts, rng = Ad.parse(Pr.AKN, xml.encode())
    out = []
    def walk(sp):
        out.append((sp.kind, getattr(sp, "reason", None)))
        for c in sp.children:
            walk(c)
    walk(root)
    return out


AKN_NS = 'xmlns="http://docs.oasis-open.org/legaldocml/ns/akn/3.0"'


def test_akn_outcome_inline():
    # AKN outcome (the result of a vote) is an inline element: its words stay in the paragraph
    k = _akn_kinds('<akomaNtoso %s><amendment><amendmentBody><amendmentContent><p>Em. 1.1 <outcome>Approvato</outcome></p>'
                   '</amendmentContent></amendmentBody></amendment></akomaNtoso>' % AKN_NS)
    assert not any(x == "unparsed" for x, _ in k), k


def test_akn_act_annex():
    # AKN act is a document type; under attachments it is an annex of the bill, like an attached bill
    k = _akn_kinds('<akomaNtoso %s><bill><body><article><num>Art. 1</num><paragraph><content><p>a</p></content></paragraph>'
                   '</article></body><attachments><act><body><article><num>Art. 1</num><content><p>b</p></content></article>'
                   '</body></act></attachments></bill></akomaNtoso>' % AKN_NS)
    assert not any(x == "unparsed" for x, _ in k), k
    assert sum(1 for x, _ in k if x == "annex") == 1, k


def test_akn_unknown_abstains():
    # negatives: an unknown wrapper and the legacy elements seen in the dump stay unparsed (abstain)
    for el in ("frobnicate", "book", "LINK", "DDL", "NUMART", "DOCUMENTO", "center"):
        k = _akn_kinds('<akomaNtoso %s><bill><body><article><num>Art. 1</num><content><p>a <%s>x</%s></p></content>'
                       '</article></body></bill></akomaNtoso>' % (AKN_NS, el, el))
        assert any(x == "unparsed" and r == "unmapped element " + el for x, r in k), (el, k)


if __name__ == "__main__":
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            f(); print("pass", k)
