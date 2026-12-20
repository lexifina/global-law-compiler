"""A page line inside a provision does not make a further provision: the provision goes on as a
further segment of the same node, and a stated count of the provisions is kept."""
from compiler.frontends.repoact import adapter
from compiler.tests.repoact.test_repoact import rec, bundle, all_pass

ORD = ("SECTION 1. The Council finds that the program is needed.\n\nPage 1 of 3\n\n"
       "The program shall run for two years.\n\nPage 2 of 3\n\n"
       "The Commissioner shall report each year.\n\n"
       "SECTION 2. This ordinance takes effect upon passage.\n\nPage 3 of 3\n")


def test_two_page_lines_one_provision():
    data = ORD.encode("utf-8")
    b, [(tid, st)] = bundle([(rec("chi2p"), data)])
    all_pass(b)
    A = adapter.as_text(data)
    pv = [n for n in b.rows("node") if n["kind"] == "provision"]
    fu = [A[n["segments"][0][1]:n["segments"][0][2]].decode() for n in b.rows("node") if n["kind"] == "furniture"]
    assert st["provisions"] == len(pv) == 2
    assert len(pv[0]["segments"]) == 3
    assert "Page 1 of 3" in fu and "Page 2 of 3" in fu
    words = " ".join(A[s:e].decode() for _, s, e, _ in pv[0]["segments"])
    assert "two years" in words and "each year" in words and "Page" not in words
    digests = [n["ext"]["provision_candidate"]["digest"] for n in pv]
    assert len(set(digests)) == len(digests)
    assert not any(n["ext"].get("identity_pending") for n in pv)


def test_stated_count_kept_across_page_lines():
    data = ORD.encode("utf-8")
    b, [(tid, st)] = bundle([(rec("chi2s"), data)])
    rows = [r for r in b.rows("stated_count") if r.get("kind") == "provision"]
    for r in rows:
        assert r["count"] == st["provisions"]
