"""Own words around children carry segment roles (FLAG-10188; after the testers' regression
compiler/tests/regressions/test_roles_origin_a.py on glc-tloga). Synthetic file, no corpus read."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from glcv import checks
from compiler.tests.fmx.test_adapter import _build

DOC = ("<CONS.ACT><CONS.DOC><TITLE><TI><P>Regulation (EU) 1/2020</P></TI></TITLE>"
       "<ENACTING.TERMS><ARTICLE IDENTIFIER=\"001\"><TI.ART>Article 1</TI.ART>"
       "<PARAG IDENTIFIER=\"001.001\"><NO.PARAG>1.</NO.PARAG><ALINEA>Member States shall:"
       "<LIST TYPE=\"alpha\"><ITEM><NP><NO.P>(a)</NO.P><TXT>do one thing;</TXT></NP></ITEM>"
       "<ITEM><NP><NO.P>(b)</NO.P><TXT>do another,</TXT></NP></ITEM></LIST>where applicable.</ALINEA></PARAG>"
       "<PARAG IDENTIFIER=\"001.002\"><NO.PARAG>2.</NO.PARAG><ALINEA>Plain words.</ALINEA></PARAG>"
       "</ARTICLE></ENACTING.TERMS></CONS.DOC></CONS.ACT>").encode()


def _c02(b):
    return checks.c02_roles(checks.Index(b))


def test_roles_around_children():
    b, _ = _build(DOC, held=("32020R0001",))
    r = _c02(b)
    assert r["den"] > 0 and r["ok"], r
    roles = [[sg[3] for sg in n["segments"]] for n in b.rows("node") if any(sg[3] for sg in n["segments"])]
    assert any(r[0] == "lead_in" and r[-1] == "closing" for r in roles), roles


def test_leaves_and_label_only_nodes_have_no_roles():
    b, _ = _build(DOC, held=("32020R0001",))
    ix = checks.Index(b)
    for n in b.rows("node"):
        if any(sg[3] for sg in n["segments"]):
            assert ix.children.get(n["node_key"]) and checks._own_words(ix, n), n["node_key"]
        if not ix.children.get(n["node_key"]):
            assert len(n["segments"]) == 1 and n["segments"][0][3] is None


def test_roles_keep_own_words_and_keys():
    """Role segments only split the node's span: own words, content and subtree keys are as without roles."""
    from compiler.frontends.fmx import adapter
    b, _ = _build(DOC, held=("32020R0001",))
    saved = adapter.ROLE_KINDS
    try:
        adapter.ROLE_KINDS = frozenset()
        b0, _ = _build(DOC, held=("32020R0001",))
    finally:
        adapter.ROLE_KINDS = saved
    k = lambda bb: [(n["node_key"], n.get("provision_key"), n["content_key"], n["subtree_key"]) for n in bb.rows("node")]
    assert k(b) == k(b0)
    assert any(any(sg[3] for sg in n["segments"]) for n in b.rows("node"))
    assert not any(any(sg[3] for sg in n["segments"]) for n in b0.rows("node"))
    assert not _c02(b0)["ok"]   # the state FLAG-10188 reported: own words around children, no roles


def test_default_document_checks_still_clean():
    from compiler.tests.fmx.test_adapter import test_stated_count_and_checks_clean
    test_stated_count_and_checks_clean()
