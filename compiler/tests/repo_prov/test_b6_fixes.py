"""B6 repair tests (FLAG-60130, FLAG-60131 and the B1.4/B1.7 cases of verify3 on 6184b42).
Synthetic texts; the real cases run when their copies are present (GLCFRP_FX)."""
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.repo_prov import adapter            # noqa: E402
from compiler.frontends.repo_prov import ids as keys        # noqa: E402

FX = os.environ.get("GLCFRP_FX", "")


def _emit(text, path="a.md"):
    rec = dict(unit="t:xx", act="a", path=path, work="w:t:xx/a", expression="current", holding="t:xx",
               licence="test", retrieved_from="file:" + path)
    one = {}
    tid, st = adapter.emit(one, rec, text.encode(), keys, "dev")
    A = text.encode()
    return st, [(n, A[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in one["node"]]


def _paths(text):
    return [c["path"][-1] for c in adapter.layout(text)[4]]


PT = ("Decreto-Lei n.º 1/1978\nde 1 de Janeiro\n\nO Governo decreta o seguinte:\n\n"
      + "".join("%s O texto do artigo %d com bastante conteúdo.\n" % (lab, n) for n, lab in [
          (1, "Artigo 1.º"), (2, "Art. 2.º"), (3, "Art. 3.º"), (4, "Art.º 4.º - 1 -"), (5, "Art. 5.º"),
          (6, "Art.·6.º"), (7, "Art. 7.º")]))


def test_pt_article_lines_cut_flag_60130():
    ps = _paths(PT)
    for n in range(1, 8):
        assert "art:%d" % n in ps, (n, ps)
    st, nodes = _emit(PT)
    txt = [t for n, t in nodes if n["kind"] == "provision"]
    assert sum(t.startswith("Art.º 4.º") for t in txt) == 1
    assert sum(t.startswith("Art.·6.º") for t in txt) == 1
    assert not any("Art.º 4.º" in t and "Art. 3.º" in t for t in txt)


PT2 = ("Decreto-Lei n.º 2/1980\n\nO Governo decreta o seguinte:\n\nCAPÍTULO I\nDisposições\n"
       + "".join("ARTIGO %d.º\n(Epígrafe %d)\nO texto do artigo %d.\n" % (n, n, n) for n in (1, 2))
       + "CAPÍTULO II\nPenalidades\nARTGO 3.º\n(Penalidades)\nO texto do artigo 3.\n"
       + "ARTIGOS 4.º\n(Outra)\nO texto do artigo 4.\nARTIGO 5.º\n(Final)\nO texto do artigo 5.\n")


def test_pt_misspelt_article_heads_flag_60130():
    ps = _paths(PT2)
    for n in range(1, 6):
        assert "art:%d" % n in ps, (n, ps)


def test_pt_recut_keeps_words_and_out_of_sequence_numbers():
    t = ("Artigo 1.º O texto.\nArtes e ofícios são abrangidos.\nArt. 2.º O texto.\n"
         "Nos termos do Art. 9.º da lei.\nArt. 3.º O texto.\n")
    assert _paths(t)[-3:] == ["art:1", "art:2", "art:3"] or "art:9" not in _paths(t)


REAL = [("decreto-lei/1978/195", 7), ("decreto-lei/1980/103", 21), ("decreto-lei/1980/459", 11),
        ("decreto-lei/1981/28", 2), ("decreto-lei/1982/338", 2), ("decreto/1927/13xxx/13004", 16)]


@pytest.mark.parametrize("rel,n", REAL)
def test_pt_real_flag_60130(rel, n):
    p = os.path.join(FX, "pt", rel, "texto.md")
    if not FX or not os.path.exists(p):
        pytest.skip("fixture copy not present")
    s = open(p, encoding="utf-8").read()
    ps = _paths(s)
    assert "art:%d" % n in ps
    nums = sorted(int(x[4:]) for x in ps if x.startswith("art:") and x[4:].isdigit())
    assert nums == list(range(1, max(nums) + 1)), nums
    _, nodes = _emit(s, 'texto.md')
    owners = [(row, span) for row, span in nodes
              if (row.get('ext') or {}).get('path', [''])[-1] == f'art:{n}']
    assert len(owners) == 1
    row, span = owners[0]
    label = ('Art.º 7.º', 'ARTGO 21.º', 'ARTIGOS 11.º', 'Art.º 2.º', 'Art.º 2.º',
             'Art.·16.º')[REAL.index((rel, n))]
    assert row['kind'] == 'provision' and row['label_raw'] == label
    assert span.startswith(label)


# ---- FLAG-60131: provision heading leaves --------------------------------------------------
from compiler.frontends.repo_prov import heading, run   # noqa: E402

PT3 = ("Decreto do Presidente da República n.º 10/2019\nde 6 de fevereiro\n"
       "O Presidente da República decreta o seguinte:\n"
       "Artigo 1.º\nAprovação\nÉ ratificado o Protocolo.\n"
       "Artigo 2.º\nReservas\n1 - Ao aprovar o presente Protocolo, a República formula reservas.\n"
       "Artigo 3.º\n1 - O texto sem epígrafe.\n2 - Outro número.\n")


def _one(text, path="texto.md"):
    rec = dict(unit="t:xx", act="a", path=path, work="w:t:xx/a", expression="current", holding="t:xx",
               licence="test", retrieved_from="file:" + path, commit="0" * 40)
    one = {}
    adapter.emit(one, rec, text.encode(), keys, "dev")
    return one


def _own_bytes(one, A):
    """Every byte owned by exactly one node: leaves own their extent, holders their role pieces."""
    kids = {n["parent_key"] for n in one["node"]}
    owned = [0] * len(A)
    for n in one["node"]:
        if n["kind"] in ("instrument", "division"):
            continue
        sp = heading.own_spans(n, n["node_key"] in kids)
        for s, e in sp:
            for x in range(s, e):
                owned[x] += 1
    return owned


def test_pt_heading_line_after_label_flag_60131():
    one = _one(PT3)
    A = PT3.encode()
    hs = [A[n["segments"][0][1]:n["segments"][0][2]].decode() for n in one["node"] if n["kind"] == "heading"]
    assert hs == ["Aprovação", "Reservas"], hs
    owned = _own_bytes(one, A)
    assert max(owned) == 1                                   # no byte in two nodes
    assert all(owned[x] == 1 for x in range(len(A)) if not chr(A[x]).isspace() and A[x] < 128)
    v = run.verify_one(one, "dev")
    assert v["replay"] == "pass" and v["validator"] == "pass", v


def test_heading_negatives_flag_60131():
    A = "Artigo 3.º\n1 - O texto.\n".encode()
    assert heading.heading_span(A, 0, len(A), "Artigo 3.º") is None      # numbered paragraph
    A = "Artigo 3.º\nO texto do artigo termina aqui.\nMais.\n".encode()
    assert heading.heading_span(A, 0, len(A), "Artigo 3.º") is None      # a sentence, not a title
    A = "Artigo 3.º\nReservas\n".encode()
    assert heading.heading_span(A, 0, len(A), "Artigo 3.º") is None      # nothing after the title
    A = "Artigo 3.º - O texto.\nReservas\nMais.\n".encode()
    assert heading.heading_span(A, 0, len(A), "Artigo 3.º") is None      # label not alone


def test_nz_label_line_heading_flag_60131():
    A = "# Section 1: Short Title and commencement\n\n(1) This Act may be cited as the Test Act.\n".encode()
    hd = heading.heading_span(A, 0, len(A), "Section 1")
    assert hd and A[hd[0]:hd[1]] == b"Short Title and commencement"


@pytest.mark.skipif(not os.path.exists(os.path.join(FX, "pt/decreto-presidente-republica/2019/10/texto.md")),
                    reason="real copy not present")
def test_pt_real_2019_10_flag_60131():
    A = open(os.path.join(FX, "pt/decreto-presidente-republica/2019/10/texto.md"), "rb").read()
    one = _one(A.decode())
    hs = [A[n["segments"][0][1]:n["segments"][0][2]].decode() for n in one["node"] if n["kind"] == "heading"]
    assert "Reservas" in hs, hs
    assert max(_own_bytes(one, A)) == 1
    v = run.verify_one(one, "dev")
    assert v["replay"] == "pass" and v["validator"] == "pass", v


# ---- B1.4 GI 217: "4.(1)  text" regulation numbers -----------------------------------------
from compiler.frontends.repo_prov import embedded as E   # noqa: E402

GI = ("Test Regulations 2026\n\nARRANGEMENT OF REGULATIONS\n\n1. Title. 2. Application. 3. Forms.\n\n"
      "In exercise of the powers conferred by section 13 of the Act, the Government has made the "
      "following Regulations-\n\nTitle.\n\n1.  These Regulations may be cited as the Test Regulations.\n\n"
      "Application.\n\n2.(1)  These Regulations apply to firearms.\n\n(2)  They apply from the date.\n\n"
      "Forms.\n\n3.  The forms are set out in Schedule 1.\n\nSCHEDULE 1\n\nTable I\n\n1 Pistols 2 Revolvers\n")


def _leaves(ps):
    for p in ps:
        if p.get("children"):
            yield from _leaves(p["children"])
        else:
            yield p


def test_gi_regulation_with_attached_subregulation():
    A = GI.encode()
    ps = E.split_file(A, 0, len(A), "preamble", dict(path=["pre"]))
    assert ps is not None
    prov = [p for p in _leaves(ps) if p["kind"] == "provision"]
    assert [p.get("path") for p in prov] == [["reg:1"], ["reg:2"], ["reg:3"]], [p.get("path") for p in prov]
    two = next(p for p in prov if p["path"] == ["reg:2"])
    assert b"They apply from the date" in A[two["s"]:two["e"]]
    three = next(p for p in prov if p["path"] == ["reg:3"])
    assert b"SCHEDULE 1" not in A[three["s"]:three["e"]]


def test_gi_number_with_paren_text_is_not_a_regulation():
    t = ("In exercise of the powers conferred by section 1, the Minister has made the following Rules-\n\n"
         "Title.\n\n1.  These Rules may be cited as the Rules.\n\nScope.\n\n2.(a) is not a number line\n")
    A = t.encode()
    ps = E.split_file(A, 0, len(A), "preamble", dict(path=["pre"])) or []
    paths = [p.get("path") for p in _leaves(ps) if p["kind"] == "provision"]
    assert ["reg:2"] not in paths


# ---- KE: regulation numbers printed "N.! text" (Kenya Gazette PDF text layer) ----------------
KE = ("THE ACT\nARRANGEMENT OF REGULATIONS\nPART I—PRELIMINARY\n1. Citation\n2. Interpretation\n"
      "IN EXERCISE of the powers the Cabinet Secretary makes these Regulations—\n"
      "PART I—PRELIMINARY\n1.! These Regulations may be cited as the X Regulations.\nCitation.\n"
      "2.! In these Regulations—\n(1) paragraph (1) shall apply.\n(2) paragraph (2) shall apply.\n"
      "PART II—CONTROL\n3.! No person shall emit.\n4.! The Authority shall test.\n"
      "FIRST SCHEDULE\nTable one\nSECOND SCHEDULE\nTable two\n")


def test_ke_bang_regulations():
    cs = adapter.layout(KE)[4]
    ps = [c["path"] for c in cs]
    assert ps[0] == ["pre"]
    assert ps[1:] == [["part:i", "reg:1"], ["part:i", "reg:2"], ["part:ii", "reg:3"], ["part:ii", "reg:4"],
                      ["sch:1"], ["sch:2"]], ps
    lines = adapter.layout(KE)[0]
    assert lines[cs[1]["a"]].startswith("1.! ") and lines[cs[3]["a"]].startswith("3.! ")
    inside = [i for c in cs[1:5] for i in range(c["a"], c["b"])]
    assert lines.index("PART II—CONTROL") not in inside          # the PART line is the division's, not reg 2's


def test_ke_bang_negative_without_bang():
    t = KE.replace(".!", ".")
    assert adapter.bang_recut(adapter.layout(t)[0], [dict(path=["text"], a=0, b=3)]) is None


def test_ke_bang_folder_path(tmp_path):
    from compiler.frontends.repo_prov import folder
    (tmp_path / "act").mkdir()
    (tmp_path / "act" / "text.md").write_text(KE, encoding="utf-8")
    cs = [dict(path=["paragraph:1"], label_raw="(1)", context=[], file="act/text.md", line_start=1, line_end=30)]
    out = folder._bang(str(tmp_path), "act/text.md", cs)
    assert [c["path"][-1] for c in out] == ["pre", "reg:1", "reg:2", "reg:3", "reg:4", "sch:1", "sch:2"]
    assert all(c["file"] == "act/text.md" for c in out)
    assert out[1]["line_start"] == 8 and out[2]["line_end"] == 12   # 1-based "1.! " line; reg 2 stops before PART II


def test_ke_real_air_quality_regulations():
    rel = "subsidiary/2024/environmental-management-and-coordination-air-quality-regula/text.md"
    p = os.path.join(FX, "ke", rel)
    if not FX or not os.path.exists(p):
        pytest.skip("fixture copy not present")
    ps = [c["path"][-1] for c in adapter.layout(open(p, encoding="utf-8").read())[4]]
    regs = [int(x[4:]) for x in ps if x.startswith("reg:")]
    assert regs == list(range(1, 69)) and sum(x.startswith("sch:") for x in ps) == 14


SM = ("Decreto Delegato 1 gennaio 2015 n.80\n\nRatifica di prova.\n\nNoi Capitani Reggenti\n\nArticolo Unico\n\n1.\n"
      "Il testo dell articolo unico con contenuto.\n\nDato dalla Nostra Residenza, addi 1 gennaio 2015\n\n"
      "I CAPITANI REGGENTI\nTizio - Caio\n")


def test_sm_articolo_unico_and_signature():
    A = SM.encode()
    ps = E.split_file(A, 0, len(A), "preamble", {"path": ["pre"]})
    assert ps, "no split"
    kinds = [p["kind"] for p in ps]
    assert kinds.count("provision") == 1 and "signature" in kinds, kinds
    pr = [p for p in ps if p["kind"] == "provision"][0]
    assert A[pr["s"]:pr["e"]].startswith(b"Articolo Unico") and pr["label"] == "Articolo Unico"
    sg = [p for p in ps if p["kind"] == "signature"][0]
    assert A[sg["s"]:sg["e"]].startswith(b"Dato dalla Nostra Residenza")
    assert ps[0]["s"] == 0 and ps[-1]["e"] <= len(A)


def test_sm_dato_atto_is_not_a_signature():
    assert not E.SIGN.match("Dato atto che il Consiglio ha deliberato")
    assert E.SIGN.match("Dato dalla Nostra Residenza, addi 1 gennaio 2015")


@pytest.mark.skipif(not os.path.isdir(os.path.join(FX, "sm")), reason="fixture absent")
def test_sm_real_decreto_2015_80():
    from compiler.frontends.repo_prov import folder  # noqa: F401
    p = os.path.join(FX, "sm")
    hits = [os.path.join(d, f) for d, _, fs in os.walk(p) for f in fs if f == "intestazione.md" and "2015/80" in d]
    if not hits:
        pytest.skip("act absent")
    A = open(hits[0], "rb").read()
    ps = E.split_file(A, 0, len(A), "preamble", {"path": ["pre"]})
    assert ps and any(x["kind"] == "provision" and x.get("label") == "Articolo Unico" for x in ps)


def test_ky_caption_ending_etc_opens_a_section():
    """A section caption ending "etc." ("12." / "Arrest ..., etc." / "12. (1) ...") opens the next section."""
    text = ("9. Person to be advised\n\nThe court shall inform the person.\n10.\nForfeiture of recognisance\n"
            "10. (1) A court may order forfeiture.\n11.\nArrest for failure to surrender to custody, etc.\n"
            "11. (1) A court may issue a warrant.\n12.\nOffences\n12. A person shall not act.\n")
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["sec:9"])) or []
    labs = [p.get("label") for p in ps if p["kind"] == "provision" and not p.get("orig")]
    assert labs == ["10.", "11.", "12."], labs


def test_caption_ending_full_stop_without_repeat_is_not_a_section():
    text = ("9. Person\n\nThe court shall inform the person.\n10.\nThe person was informed.\nMore text follows here.\n")
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["sec:9"])) or []
    assert not any(p.get("label") == "10." for p in ps)


@pytest.mark.skipif(not os.path.isdir(os.path.join(FX, "ky")), reason="fixture absent")
def test_ky_bail_act_has_twenty_sections():
    A = open(os.path.join(FX, "ky/acts/1992/1992-0007-bail-act/sec-009.md"), "rb").read()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["sec:9"])) or []
    assert [p.get("path") for p in ps if p["kind"] == "provision"][1:] == [["sec:%d" % n] for n in range(10, 21)]


from compiler.frontends.repo_prov import arrangement as AR   # noqa: E402


def _arr(text):
    A = text.encode()
    return A, AR.split(A, 0, len(A), {"path": ["text"]}, E._lines, E._piece, E._seq, E._annex)


ARR = ("ARRANGEMENT OF SECTIONS\n\nPART I\n\n1. Short title\n2. Interpretation\n3. Technical Working Groups\n"
       "4. Repeal\nSCHEDULE\n\nPreamble\nWHEREAS it is needed.\nENACTED by the Parliament:\n\nPART I\n\n"
       "Short title\n\n1.\nThis Act may be cited.\n\nInterpretation\n\n2. In this Act words mean.\n\n"
       "Technical Working Group\n\n1. (1) A group may be set up.\n\nRepeal\n\n4. The old Act is repealed.\n\n"
       "SCHEDULE\n\nFORMS\nForm A.\n")


def test_arrangement_places_sections_with_a_damaged_number():
    """Section 3 printed as "1." in the body is placed by its caption from the arrangement."""
    A, ps = _arr(ARR)
    assert ps and E._covers(A, 0, len(A), ps)
    pr = [p for p in ps if p["kind"] == "provision"]
    assert [p["label"] for p in pr] == ["1.", "2.", "3.", "4."]
    assert A[pr[2]["s"]:pr[2]["e"]].startswith(b"Technical Working Group\n\n1. (1)")
    assert [p["kind"] for p in ps][:2] == ["note", "preamble"] and ps[-1]["kind"] == "annex"


def test_arrangement_with_a_section_not_found_changes_nothing():
    A, ps = _arr(ARR.replace("Repeal\n\n4. The old", "Something else\n\nThe old"))
    assert ps is None


def test_text_without_arrangement_changes_nothing():
    A, ps = _arr("1. Short title\n2. Interpretation\n3. Other\n")
    assert ps is None


@pytest.mark.skipif(not os.path.isdir(os.path.join(FX, "gm")), reason="fixture absent")
def test_gm_environment_act_has_sixty_five_sections():
    A = open(os.path.join(FX, "gm/acts/1994/national-environment-management/text.md"), "rb").read()
    ps = AR.split(A, 0, len(A), {"path": ["text"]}, E._lines, E._piece, E._seq, E._annex)
    assert ps and E._covers(A, 0, len(A), ps)
    assert [p["label"] for p in ps if p["kind"] == "provision"] == ["%d." % n for n in range(1, 66)]


def test_tj_decision_frame_title_and_signature_are_not_the_provision():
    text = ("ҚАРОРИ МАҶЛИСИ\nДар бораи тасдиқи Созишнома\nМаҷлиси намояндагон қарор мекунад:\n"
            "1. Созишнома тасдиқ карда шавад.\n2. Ҳукумат огоҳ намояд.\nРаиси Маҷлиси намояндагони\n"
            "Маҷлиси Олӣ М. Зокирзода\nш. Душанбе, 10 июни соли 2020, № 95\nҚАРОРИ МАҶЛИСИ\n")
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["matn"]))
    assert [p["kind"] for p in ps] == ["heading", "provision", "provision", "provision", "signature", "note"]
    pr = ps[1]
    assert A[pr["s"]:pr["e"]].startswith("Маҷлиси намояндагон қарор".encode()) and pr.get("orig")
    assert [p.get("label") for p in ps[2:4]] == ["1.", "2."]
    assert A[ps[4]["s"]:ps[4]["e"]].endswith("№ 95".encode())


def test_decision_without_signer_changes_nothing():
    text = "Ҳукумат қарор мекунад:\n1. Тасдиқ карда шавад.\n2. Иҷро карда шавад.\n"
    A = text.encode()
    assert E.split_file(A, 0, len(A), "provision", dict(path=["matn"])) is None


def test_it_annex_title_before_first_article_is_a_heading():
    text = "ALLEGATO\n\nCOMMISSIONE TECNICA PARITETICA\n\nArt. 1.\n\nLe controversie sono demandate.\n"
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:1"]))
    assert [p["kind"] for p in ps] == ["heading", "provision"]
    assert A[ps[1]["s"]:ps[1]["e"]].startswith(b"Art. 1.")


def test_article_with_lowercase_lead_is_unchanged():
    text = "Il testo precede.\n\nArt. 1.\n\nLe controversie.\n"
    A = text.encode()
    assert E.split_file(A, 0, len(A), "provision", dict(path=["art:1"])) is None
