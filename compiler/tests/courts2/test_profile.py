"""Gen2 profile fields (FLAG-70111, 70117, 50154, 60112): judgment units, rights and terms,
unknown hash state, and references that pass the verifier's own checks (run_all, incl. K06)."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import test_courts2 as T  # noqa: E402
from glcv.checks import run_all  # noqa: E402

ADD = {"br-tst": "\nConforme o art. 7º da CLT e o REsp 123.456/SP, ver ECLI:BR:TST:2020:RR.1234567.\n",
       "hr-vsrh": "\nPrema čl. 5. ZPP i odluci Rev 1/2019-2.\n",
       "tr-danistay": "\n2577 sayılı İdari Yargılama Usulü Kanunu ve 2019/1 E., 2020/2 K. sayılı karar.\n"}


def _text(c):
    lines = T.TEXTS[c].split("\n")
    k = len(lines) // 2
    return "\n".join(lines[:k]) + ADD[c] + "\n".join(lines[k:])


def test_stats_profile_fields():
    for c in ADD:
        b, st = T.build(c, [T.rec(c, c + "-prof", T.TEXTS[c])])
        s = st[0]
        assert s["provisions"] == 0 and s["judgment_units"] > 0, (c, s)
        assert s["stated"] is None and s["sha_ok"] is True and s["acquisition_sha_state"] == "unknown", (c, s)
        # no published hash in the record: acquisition hash unknown, reconstruction hash always present
        assert s["replay_ok"] is True and s["acquisition_sha256"] is None, (c, s)
        assert len(s["reconstruction_sha256"]) == 64, (c, s)


def test_acquisition_carries_terms_and_rights():
    for c in ADD:
        b, _ = T.build(c, [T.rec(c, c + "-acq", T.TEXTS[c])])
        for a in b.rows("acquisition"):
            assert a.get("terms_ref") and a.get("rights") and a.get("retrieval_basis"), (c, a)
            assert set(a["rights"]) >= {"hold", "process_internal", "show_explorer", "release_outside"}
        for r in b.rows("rendition"):
            assert r.get("recipe") and r.get("acquisition"), (c, r)


def test_references_pass_the_verifier():
    for c in ADD:
        t = _text(c)
        b, st = T.build(c, [T.rec(c, c + "-ref", t)])
        refs = b.rows("reference")
        assert st[0]["references"] == len(refs) >= 3, (c, st[0])
        res, _ = run_all(b)
        assert not T.failed(res), (c, T.failed(res))
        for r in refs:
            assert r["resolution"] == "ambiguous" and r["role"] == "citation", r
            assert r.get("cited_as") in (None, "ecli", "reporter", "docket", "name_only"), r


def test_no_case_reference_crosses_an_ecli():
    c = "br-tst"
    t = _text(c)
    data = t.encode()
    e = [(m.start(), m.end()) for m in re.finditer(rb"ECLI:[A-Z]{2}:[A-Z0-9.]{1,7}:[0-9]{4}:[A-Za-z0-9.]+", data)]
    b, _ = T.build(c, [T.rec(c, c + "-ecli", t)])
    assert e
    for r in b.rows("reference"):
        s, f = r["span"][1], r["span"][2]
        for a, z in e:
            assert not (a < s < z < f or s < a < f < z or (a < s and f <= z) and r.get("cited_as") != "ecli"), (r, a, z)
