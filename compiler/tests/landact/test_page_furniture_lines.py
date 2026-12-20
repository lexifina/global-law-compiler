"""Land acts: page numbers, running footers and gazette page heads printed inside a provision are held
as furniture nodes (common/page_furniture.py), and the provision keeps every other byte.

Real excerpts (compiler/tests/common/page_furniture_cases, sources in SOURCES.json) of the documents the
W2 census reading at 8e037c0d failed for page furniture: KP, YE, SD, CF, MA.
"""
import os

import pytest

from compiler.frontends.common import page_furniture as PF
from compiler.tests.landact.test_adapter import bundle, rec

CASES = os.path.join(os.path.dirname(os.path.dirname(__file__)), "common", "page_furniture_cases")


def _owner(rows, j):
    best = None
    for n in rows:
        if n["kind"] == "instrument":
            continue
        for _, a, z, _r in n["segments"]:
            if a <= j < z:
                best = n
    return best


@pytest.mark.parametrize("name,country", [
    ("kp_unido_1999_19", "kp"), ("kp_doalos_1977", "kp"), ("ye_hocc_2025_68", "ye"),
    ("sd_cbos_2010_6", "sd"), ("cf_arrete_2026_0022", "cf"), ("ma_decree_2_23_245", "ma"),
])
def test_furniture_out_of_provisions(name, country):
    with open(os.path.join(CASES, name + ".txt"), "rb") as f:
        text = f.read()
    b, _ = bundle([(rec("regulation", "l:%s-local" % country), text)])
    rows = b.rows("node")
    found = PF.spans(text)
    assert found
    for s, e, role in found:
        o = _owner(rows, s)
        assert o["kind"] != "provision", text[s:e]
        if o["kind"] == "furniture":
            assert o["ext"]["role"] == role
            assert [(x, y) for _, x, y, _r in o["segments"]] == [(s, e)]


def _provision_bytes(rows):
    out = set()
    for n in rows:
        if n["kind"] == "provision":
            for _, x, y, _r in n["segments"]:
                out.update(range(x, y))
    return out


@pytest.mark.parametrize("name,country", [
    ("kp_unido_1999_19", "kp"), ("ye_hocc_2025_68", "ye"), ("sd_cbos_2010_6", "sd"),
    ("cf_arrete_2026_0022", "cf"), ("ma_decree_2_23_245", "ma"),
])
def test_byte_accounting_against_the_build_without_it(name, country, monkeypatch):
    """Provision bytes without the pass, minus provision bytes with it, are furniture lines (and the blanks
    around them, which the trimmed cut leaves between segments)."""
    from compiler.frontends.landact import adapter as LA
    with open(os.path.join(CASES, name + ".txt"), "rb") as f:
        text = f.read()
    with_pass = _provision_bytes(bundle([(rec("regulation", "l:%s-local" % country), text)])[0].rows("node"))
    furniture = set()
    for s, e, _ in PF.spans(text):
        furniture.update(range(s, e))
    monkeypatch.setattr(LA.page_furniture, "spans", lambda A: [])
    without = _provision_bytes(bundle([(rec("regulation", "l:%s-local" % country), text)])[0].rows("node"))
    assert with_pass <= without
    moved = {i for i in without - with_pass if text[i:i + 1] not in (b" ", b"\n", b"\t")}   # cuts are trimmed
    assert moved and moved <= furniture


def test_mid_article_page_break_keeps_one_provision():
    with open(os.path.join(CASES, "kp_unido_1999_19.txt"), "rb") as f:
        text = f.read()
    b, _ = bundle([(rec("regulation", "l:kp-local"), text)])
    rows = b.rows("node")
    before, after = text.index(b"relating to social and"), text.index(b"economic situations, population")
    assert _owner(rows, before) is _owner(rows, after)
    assert _owner(rows, before)["kind"] == "provision"
    assert _owner(rows, text.index(b"\n41\n") + 1)["kind"] == "furniture"
