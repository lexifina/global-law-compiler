"""Regression cases for the open flags (tester cases first, then own cases). No live inputs."""
import hashlib
import json

import pytest

from compiler.frontends.taxast import exporter, importer, ownership, spans


def stored(rows):
    return [json.loads(json.dumps(r, ensure_ascii=False)) for r in rows]


def rt(raw, src):
    r = importer.import_tree(raw, "zz/a.json", "v", src)
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), src)) == raw
    return r


def doc_of(nodes, src):
    d = dict(format="taxast/1", cc="ZZ", act="A",
             source=dict(file="s", sha256=hashlib.sha256(src).hexdigest(), bytes=len(src)), nodes=nodes)
    return exporter.dumps(d)


def nd(i, text, span, parent=None, kind="section", num="1", refs=()):
    return dict(id=i, kind=kind, parent=parent, num=num, title=None, text=text,
                text_sha1=importer.sha1_rule(text), span=span, repealed=False, in_force_from=None,
                amended_by=[], refs=list(refs))


# ---- tester cases (glc-tlogb regressions/test_p7_b.py) ----

@pytest.mark.parametrize("text,src", [("tax < 5 and rate > 9", "tax 9"), ("< 15% >", "nothing"),
                                      ("1^2", "12"), ("^", "none"), ("1 000 20", "100020")])
def test_not_exact(text, src):
    assert spans.check(text, src) not in spans.EXACT


def test_publisher_boundary():
    assert ownership.tree_kind(dict(tree=True, file="tt/sda_76.01_20261211.json",
                                    official_url="https://rgd.legalaffairs.gov.tt/act")) != "not_an_instrument"


@pytest.mark.parametrize("url,kind", [
    ("https://www.irs.gov/pub/irs-drop/n-24-01.pdf", "not_an_instrument"),
    ("https://apps.irs.gov/x", "not_an_instrument"),
    ("https://notirs.gov/x", "whole_act"),
    ("https://www.gov.uk/guidance/vat-rates", "not_an_instrument"),
    ("https://www.gov.uk/government/publications/x", "whole_act"),
    ("https://www.hmrc.gov.uk/manuals/x", "not_an_instrument"),
    ("https://www.legislation.gov.uk/ukpga/2010/4", "whole_act"),
    ("https://www.emta.ee/en/rates", "not_an_instrument"),
])
def test_publisher_hosts_parsed(url, kind):
    assert ownership.tree_kind(dict(tree=True, file="a/b.json", official_url=url)) == kind


@pytest.mark.parametrize("case", ["missing_span", "dangling", "wrong_at", "replacement"])
def test_local_fault(case):
    text = "Art \ufffd1" if case == "replacement" else "Art 1"
    raw = text.encode()
    ref = dict(raw=text, to="absent" if case == "dangling" else "A", resolved=True, external=False,
               at=int(case == "wrong_at"))
    node = dict(id="A", kind="section", parent=None, num="1", title=None, text=text,
                text_sha1=hashlib.sha1(raw).hexdigest(),
                span=None if case == "missing_span" else dict(start=0, end=len(raw)),
                repealed=False, in_force_from=None, amended_by=[], refs=[ref])
    doc = dict(format="taxast/1", cc="ZZ", act="A",
               source=dict(file="s", sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw)), nodes=[node])
    try:
        result = importer.import_tree(json.dumps(doc).encode(), "zz/a.json", "v", raw)
    except importer.IntegrityError:
        return
    assert result["faults"] or result["nodes"][1]["quality"] != "ok" or result["tree"]["gaps"]
    want = {"missing_span": "span_missing", "dangling": "ref_dangling", "wrong_at": "ref_at_wrong",
            "replacement": "suspect_decoding"}[case]
    assert ("A", want) in result["faults"]
    assert result["tree"]["counters"]["eligible"] is False


def test_local_control_has_no_fault():
    text = "Art 1"
    src = text.encode()
    r = rt(doc_of([nd("A", text, dict(start=0, end=len(src)),
                      refs=[dict(raw="Art", to="A", resolved=True, external=False, at=0)])], src), src)
    assert r["faults"] == [] and r["tree"]["counters"]["eligible"] is True


def test_unmap_budget():
    from compiler.frontends.taxast.align import Alignment

    class Events(list):
        passes = 0

        def __iter__(self):
            self.passes += 1
            return super().__iter__()
    a = Alignment(b"x\r\n" * 100)
    a.events = Events(a.events)
    assert [a.unmap(i) for i in range(200)] == [i + i // 2 for i in range(200)]
    assert a.events.passes <= 1


# ---- FLAG-6: payload cap ----

def words(n):
    return " ".join("w%d" % i for i in range(n))


@pytest.mark.parametrize("cut,extra,capped", [
    (importer.CAP - 1, 400, False),   # under the cap: never a cap fault
    (importer.CAP, 400, True),        # text cut at the cap while the span goes on
    (importer.CAP + 1, 400, False),   # over the cap: not the cap
    (importer.CAP, 0, False),         # exactly the cap and the span ends there: control
])
def test_capped_payload(cut, extra, capped):
    full = words(6000)
    assert len(full) > importer.CAP + 500
    text = full[:cut].rstrip() if extra == 0 else full[:cut]
    if extra == 0:
        text = full[:cut]
        while len(text) < cut:
            text += "x"
        span_text = text
    else:
        span_text = full[:cut + extra]
    assert len(text) == cut
    src = span_text.encode()
    r = rt(doc_of([nd("A", text, dict(start=0, end=len(src)))], src), src)
    assert (("A", "capped_payload") in r["faults"]) is capped
    if capped:
        # capped_payload and span_cut_prefix (the cut words re-read) are both cap faults
        assert r["tree"]["counters"]["cap"] == 2 and not r["tree"]["counters"]["eligible"]
        assert ("A", "span_cut_prefix") in r["faults"]


# ---- FLAG-1: a parent span that holds a child's words is an envelope ----

def test_envelope_role_and_round_trip():
    src = b"Art 1 (1) Income is taxed."
    r = rt(doc_of([nd("A/1", "Art 1 (1) Income is taxed.", dict(start=0, end=len(src))),
                   nd("A/1/1", "(1) Income is taxed.", dict(start=6, end=len(src)), parent="A/1",
                      kind="subsection")], src), src)
    par, kid = r["nodes"][1], r["nodes"][2]
    assert par["segments"][0][3] == "envelope" and kid["segments"][0][3] == "own"


def test_disjoint_child_keeps_own_role():
    src = b"Art 1 Scope. (1) Income is taxed."
    r = rt(doc_of([nd("A/1", "Art 1 Scope.", dict(start=0, end=12)),
                   nd("A/1/1", "(1) Income is taxed.", dict(start=13, end=len(src)), parent="A/1",
                      kind="subsection")], src), src)
    assert r["nodes"][1]["segments"][0][3] == "own"


# ---- FLAG-2: a child placed after its parent like a sibling: address withheld, ids exact ----

def test_sibling_like_child():
    src = b"Art 1 one. Art 2 two."
    r = rt(doc_of([nd("A/1", "Art 1 one.", dict(start=0, end=10)),
                   nd("A/1/2", "Art 2 two.", dict(start=11, end=21), parent="A/1", num="2")], src), src)
    kid = r["nodes"][2]
    assert kid["ext"]["tax"]["address_withheld"] == "sibling_like_child"
    assert kid["ext"]["tax"]["id"] == "A/1/2"
    assert ("A/1/2", "address_withheld") in r["faults"]
    assert r["tree"]["counters"]["structural"] == 1


def test_true_child_not_withheld():
    src = b"Art 1 one. Art 2 two."
    r = rt(doc_of([nd("A/1", "Art 1 one.", dict(start=0, end=10)),
                   nd("A/1/5", "Art 2 two.", dict(start=11, end=21), parent="A/1", num="5",
                      kind="subsection")], src), src)
    assert "address_withheld" not in r["nodes"][2]["ext"]["tax"]


# ---- FLAG-8: counters fail closed ----

def test_counters_fail_closed():
    src = b"Art 1"
    n = dict(nd("A", "Art 1", dict(start=0, end=5)), text_sha1="da39a3ee5e6b4b0d3255bfef95601890afd80709")
    r = rt(doc_of([n], src), src)
    c = r["tree"]["counters"]
    assert r["faults"] and c["structural"] == 1 and c["eligible"] is False
    assert sum(c[k] for k in importer.COUNTERS) == len(r["faults"]) + len(r["tree"]["gaps"])


def test_source_gap_counts_as_integrity():
    src = b"Art 1"
    raw = doc_of([nd("A", "Art 1", dict(start=0, end=5))], src)
    r = importer.import_tree(raw, "zz/a.json", "v", None)
    assert r["tree"]["gaps"] == ["source_not_held"]
    assert r["tree"]["counters"]["integrity"] >= 1 and r["tree"]["counters"]["eligible"] is False


# ---- FLAG-3: a target in another file is a claim, kept unverified ----

def test_cross_file_claim_is_a_note():
    src = b"Art 1 see Art 9"
    ref = dict(raw="Art 9", to="B/9", resolved=True, external=False, at=10, cross_file="zz/b.json")
    r = rt(doc_of([nd("A", "Art 1 see Art 9", dict(start=0, end=len(src)), refs=[ref])], src), src)
    tax = r["nodes"][1]["ext"]["tax"]
    assert tax["notes"] == [{"ref": 0, "ref_scope": "cross_file", "claim": "unverified"}]
    assert r["faults"] == []


@pytest.mark.parametrize('scope', ['target_file', 'cross_file'])
@pytest.mark.parametrize('words,editorial', [
    ('[Section 29 Subsection (7) amended by No. 4]', True),
    ('Section 29 Subsection (7) amended by No. 4', False),
    ('[Section 29 Subsection (7) amended by No. 4', False),
    ('[Section 29 Subsection (7) applies]', False),
    ('[Section 29 Subsection (7) amendedness]', False),
    ('[Section 29] [Section 29 Subsection (7) amended by No. 4]', False),
])
def test_amendment_annotation(scope, words, editorial):
    text = 'See also ' + words
    src = text.encode()
    ref = dict(raw='Section 29', at=text.index('Section'), to='B/29', resolved=True,
               external=False, **{scope: 'zz/b.json'})
    r = rt(doc_of([nd('A', text, dict(start=0, end=len(src)), refs=[ref])], src), src)
    tax = r['nodes'][1]['ext']['tax']
    assert tax['refs'] == [ref]
    note, = tax['notes']
    assert note['claim'] == 'unverified' and note['ref_scope'] == scope
    assert (note.get('annotation') == 'editorial') is editorial
