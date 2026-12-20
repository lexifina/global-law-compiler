"""FLAG-70126: provisions carry no self-minted provision_key. The registry mints provision keys; until it
is on main a provision carries the identity core expression key of its enacted words (label, furniture,
notes and editorial parts left out) and a pending marker. KEYS_PIN 97e42aa vectors."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import idkeys
from pdffam.test_adapter import DOC, rec, bundle_of, failed
from pdffam.test_extract import make_pdf


def test_keys_pin_vector():
    assert idkeys.IDS_PIN == "c60e59fd418ea62772caaee6437e8d972193f0ea"
    e = "e:0b5937213c5fc0a226d68dc33c52094f95006bd5375ff44451cd3cca3783ff46"
    assert idkeys.pexpr_key("  The  tax\u00a0is\n10 %. ") == e == idkeys.pexpr_key("The tax is 10 %.")


def _provs(doc):
    pdf = make_pdf(doc)
    b, st = bundle_of([(pdf, rec(pdf))])
    assert failed(b) == []
    return [n for n in b.rows("node") if n["kind"] == "provision"]


def test_no_self_minted_provision_key_and_expression_key():
    ps = _provs(DOC)
    assert ps and all("provision_key" not in n for n in ps)
    for n in ps:
        x = n["ext"]
        assert x["identity_pending"] == "registry_not_merged"
        assert x["expression_key"].startswith("e:") and len(x["expression_key"]) == 66
        assert x["provision_candidate"].startswith("p:")
    assert ps[0]["ext"]["expression_key"] == idkeys.pexpr_key("This law applies.")


def test_expression_key_stable_on_rerun_and_independent_of_label():
    a = [n["ext"]["expression_key"] for n in _provs(DOC)]
    assert a == [n["ext"]["expression_key"] for n in _provs(DOC)]
    # the same words under another label give the same expression key
    doc = [[l.replace("Words defined.", "This law applies.") for l in p] if p else p for p in DOC]
    b = [n["ext"]["expression_key"] for n in _provs(doc)]
    assert b[1] == a[0] and b[0] == a[0] and a[1] != a[0]
