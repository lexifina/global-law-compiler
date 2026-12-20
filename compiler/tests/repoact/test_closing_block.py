"""Closing matter (place-and-date, signing and closing-formula lines) after the last provision or
the single body of a file is furniture (coach 0938b re-count on the frozen B1 sample)."""
import pytest

adapter = pytest.importorskip("compiler.frontends.repoact.adapter")


def _kinds(src, prefix):
    lines, _, _, _, chunks, _ = adapter.layout(src, None)
    i = next(i for i, x in enumerate(lines) if x.strip().startswith(prefix))
    return [adapter._kind(c["path"]) for c in chunks if c["a"] <= i < c["b"]], lines, chunks


def _all(src):
    lines, _, _, _, chunks, _ = adapter.layout(src, None)
    return [adapter._kind(c["path"]) for c in chunks]


def test_hu_place_date_and_signers():
    src = ("1. §\n\nE rendelet a kihirdetését követő napon lép hatályba.\n\n2. §\n\nA miniszter végrehajtja.\n\n"
           "Budapest, 2021. december 20.\n\nDr. Kiss Péter s. k.,\nminiszter\n")
    k, _, _ = _kinds(src, "Budapest,")
    assert k == ["furniture"]
    assert _kinds(src, "A miniszter")[0] == ["provision"]


def test_lb_rule_then_arabic_place_date():
    src = ("المادة 1\n\nتطبق احكام هذا القانون.\n\nالمادة 2\n\nيعمل بهذا القانون فور نشره.\n\n---\n\n"
           "بيروت في 3/11/2006\n\nرئيس الجمهورية\n")
    assert _kinds(src, "بيروت")[0] == ["furniture"]
    assert _kinds(src, "يعمل")[0] == ["provision"]


def test_us_in_witness_whereof():
    src = ("Section 1. Purpose.\n\nThis order sets the rules.\n\nSection 2. Effective date.\n\nThis order is effective now.\n\n"
           "IN WITNESS WHEREOF, I have hereunto set my hand.\n\nJohn Doe\nGovernor\n")
    assert _kinds(src, "IN WITNESS")[0] == ["furniture"]
    assert _kinds(src, "This order is effective")[0] == ["provision"]


def test_single_body_sader_fi_keeps_body_as_provision_text():
    src = "قرار بشأن تنظيم العمل\n\nيعمل بهذا القرار من تاريخ نشره.\n\nصدر في رام الله بتاريخ 5/5/2010\n\nالرئيس\n"
    k, lines, chunks = _kinds(src, "صدر في")
    assert k == ["furniture"]
    assert chunks[0]["path"] == ["text"]


def test_it_data_a():
    src = ("Art. 1\n\nLa presente legge entra in vigore.\n\nArt. 2\n\nÈ abrogata la legge 5.\n\n"
           "Data a L\x27Aquila, addi\x27 4 marzo 2010\n\nIL PRESIDENTE\n")
    assert _kinds(src, "Data a")[0] == ["furniture"]


def test_br_place_date():
    src = ("Art. 1º Fica instituído o programa.\n\nArt. 2º Esta lei entra em vigor na data de sua publicação.\n\n"
           "Cuiabá-MT, 04 de agosto de 2022.\n\nFULANO DE TAL\nPrefeito\n")
    k, _, _ = _kinds(src, "Cuiabá")
    assert k == ["furniture"]


def test_rule_with_nothing_after_stays_in_body():
    src = "Sec. 1. Signs.\n\nPermits are required.\n\n(Ord. 1, 2001)\n\n---\n"
    assert "furniture" not in _all(src)


def test_rule_then_notes_is_not_a_closing():
    src = "Sec. 1. Signs.\n\nPermits are required.\n\n---\n\n**Notes**\n\nSee also chapter 4 of the code on permits for buildings.\n"
    assert _kinds(src, "**Notes**")[0] != ["furniture"]


def test_rule_then_more_body_is_not_a_closing():
    src = "Sec. 1. Signs.\n\nPermits are required.\n\n---\n\nA permit lapses after one year unless renewed by the holder.\n"
    assert _kinds(src, "A permit lapses")[0] == ["provision"]


def test_inline_date_in_body_stays():
    src = "Art. 1\n\nThe act of 4 March 2010 applies.\n\nArt. 2\n\nThis applies from Brussels, 4 March 2010 onwards to all members.\n"
    assert "furniture" not in _all(src)


def test_eu_done_at_before_annex():
    src = ("Article 1\n\nThe persons listed in Annex I are subject to the measures.\n\nArticle 2\n\n"
           "This Regulation shall be binding in its entirety.\n\nDone at Brussels, 23 January 2012.\n\n"
           "For the Council\nThe President\nC. ASHTON\n\nANNEX I\n\nList of persons\n")
    assert _kinds(src, "Done at")[0] == ["furniture"]
    assert _kinds(src, "This Regulation")[0] == ["provision"]
    assert _kinds(src, "List of persons")[0] == ["annex"]
