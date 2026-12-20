"""B9 repair tests: verify5 B1.3 #2 on b7 (TJ decision 1991/383): the numbered points of a
decision are separate provisions between the deciding words and the signer. Synthetic texts."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)

from compiler.frontends.repo_prov import embedded as E      # noqa: E402

HEAD = "ДЕВОНИ ВАЗИРОНИ ҶУМҲУРИИ ТОҶИКИСТОН\nҚАРОР\nДар бораи сохтмони СЭО\n"
DEC = "Бо мақсади таъмини сохтмон Девони Вазирони Ҷумҳурии Тоҷикистон қарор мекунад:\n"
SIG = "Сарвазири\nҶумҳурии Тоҷикистон И. Ҳаёев\nш. Душанбе,\nаз 29 декабри соли 1991, № 383\nҚАРОР\n"
PTS = ("1. Ба маълумот гирифта шавад.\nДавоми банди якум.\n"
       "2. Вазорати молия маблағ ҷудо намояд.\n3. Иҷро карда шавад.\n")


def _split(text):
    A = text.encode()
    return A, E.split_file(A, 0, len(A), "provision", dict(path=["matn"]))


def _covered(A, ps):
    # every non-blank byte is in exactly one piece, pieces in order
    last = 0
    for p in ps:
        assert p["s"] >= last and A[last:p["s"]].strip() == b""
        last = p["e"]
    assert A[last:].strip() == b""


def test_points_are_separate_provisions_at_their_offsets():
    t = HEAD + DEC + PTS + SIG
    A, ps = _split(t)
    k = [p["kind"] for p in ps]
    assert k == ["heading", "provision", "provision", "provision", "provision", "signature", "note"]
    pr = ps[1:5]
    assert pr[0].get("orig") and A[pr[0]["s"]:pr[0]["e"]].decode() == DEC.strip()
    for n, p in enumerate(pr[1:], 1):
        assert p["label"] == "%d." % n and p["path"] == ["art:%d" % n]
        assert p["s"] == A.index(("%d. " % n).encode(), len((HEAD + DEC).encode()))
        assert p.get("count") is False and p.get("point")
    assert A[pr[1]["s"]:pr[1]["e"]].decode().endswith("Давоми банди якум.")
    assert A[ps[5]["s"]:ps[5]["e"]].decode().startswith("Сарвазири")
    _covered(A, ps)


def test_decision_without_points_keeps_one_provision():
    A, ps = _split(HEAD + DEC + "Ба маълумот гирифта шавад.\n" + SIG)
    assert [p["kind"] for p in ps] == ["heading", "provision", "signature", "note"]
    assert ps[1].get("orig")


def test_points_not_starting_at_one_are_not_split():
    A, ps = _split(HEAD + DEC + PTS.replace("1. ", "4. ", 1) + SIG)
    assert [p["kind"] for p in ps].count("provision") == 1


def test_points_not_right_after_deciding_words_are_not_split():
    A, ps = _split(HEAD + DEC + "Матни иловагӣ.\n" + PTS + SIG)
    assert [p["kind"] for p in ps].count("provision") == 1


def test_single_point_is_not_split():
    A, ps = _split(HEAD + DEC + "1. Иҷро карда шавад.\n" + SIG)
    assert [p["kind"] for p in ps].count("provision") == 1


def test_numbered_lines_after_signature_stay_outside_the_points():
    t = HEAD + DEC + "1. Мӯҳлат тамдид карда шавад.\n2. Риоя карда шавад.\n" + SIG + \
        "Номгӯи воситаҳо\n3. Сатри замима.\n4. Сатри дигар.\n"
    A, ps = _split(t)
    pr = [p for p in ps if p["kind"] == "provision"]
    assert [p.get("label") for p in pr] == [None, "1.", "2."]
    assert ps[-1]["kind"] == "note" and A[ps[-1]["s"]:ps[-1]["e"]].decode().endswith("4. Сатри дигар.")
    _covered(A, ps)
