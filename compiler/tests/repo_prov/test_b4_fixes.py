"""B4 repair tests (verify3 on fcf8278, B1.4): matter held inside one file's extent that is not the
file's own provision (embedded.split_file), and the pt article headings of FLAG-60130.
Synthetic texts; the verifier's real cases run when their copies are present."""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from compiler.frontends.repo_prov import embedded as E, folder, run   # noqa: E402
import test_folder as TF                                              # noqa: E402

RS = ("Члан 2.\n\nТекст Споразума гласи:\n\nLOAN AGREEMENT\n\n"
      + "".join("%d. CLAUSE %d\nThe Parties agree on matter %d.\n" % (n, n, n) for n in range(1, 10)))
CASES = {
    "ar": ("signature", ["cierre"],
           "DADA EN LA SALA DE SESIONES, EN BUENOS AIRES, A LOS DIEZ DIAS.\n\n— REGISTRADO BAJO EL N° 26.001 —\n\n"
           "JUAN PEREZ — MARIA GOMEZ.\n\nACUERDO ENTRE LAS PARTES\n\nLas Partes acuerdan lo siguiente:\n\n"
           "ARTICULO 1\n\nObjeto del acuerdo.\n\nARTICULO 2\n\nVigencia del acuerdo.\n\nHECHO EN BUENOS AIRES.\n",
           {"Objeto": ("provision", ["cierre", "q1", "art:1"]), "Vigencia": ("provision", ["cierre", "q1", "art:2"])}),
    "rs": ("provision", ["art:2"], RS,
           {"matter 1.": ("provision", ["art:2", "q1", "art:1"]), "matter 9.": ("provision", ["art:2", "q1", "art:9"])}),
    "pt": ("preamble", ["pre"],
           "Decreto n.\u00ba 1/2000\nde 2 de Outubro\nO Governo decreta, nos termos da Constitui\u00e7\u00e3o, o seguinte:\n"
           "Artigo \u00fanico. \u00c9 aprovado o Acordo entre as Partes, que segue em anexo.\n"
           "Visto e aprovado em Conselho de Ministros de 2 de Julho de 2000. - Fulano - Beltrano.\nPublique-se.\n"
           "O Primeiro-Ministro, Fulano.\n\nRESOLUTION 1 OF THE CONFERENCE\nThe conference:\n"
           "Noting article VIII of the Convention;\n1 - Adopts the amendments set out in the annex.\n"
           "Annex to Resolution 1\nCHAPTER 1\nGeneral provisions\nRegulation 7\nSurveys of passenger ships\n"
           "In the second sentence the words are deleted.\nRegulation 8\nSurveys of cargo ships\n"
           "In the first sentence the words are replaced.\n",
           {"aprovado o Acordo": ("provision", ["art:1"]), "Visto e": ("signature", None),
            "Noting": ("note", None)}),
    "gi": ("preamble", ["pre"],
           "Test Regulations 2020\n\nLN.2020/001\n\nIn exercise of the powers conferred by section 5 of the Act, "
           "the Minister has made the following Regulations:\n\nTitle and commencement.\n\n"
           "1.  These Regulations may be cited as the Test Regulations.\n\nForms.\n\n"
           "2.  The forms are set out in the Schedule.\n\nSCHEDULE\n\nForm A.\n",
           {"may be cited": ("provision", ["reg:1"]), "forms are set": ("provision", ["reg:2"]),
            "Form A": ("note", None), "In exercise": ("enacting_words", None)}),
    "ky": ("provision", ["sec:9"],
           "9. Interpretation\n\nIn this Law words mean words.\nPART 2 - ADMINISTRATION\n10.\nDirector\n"
           "10. (1) There shall be a Director.\n11.\nDuties\n11. (1) The Director shall act.\nSCHEDULE\nForm B.\n",
           {"shall be a Director": ("provision", ["sec:10"]), "shall act": ("provision", ["sec:11"]),
            "PART 2": ("heading", None), "words mean": ("provision", None)}),
    "za": ("provision", ["section:89"],
           "89. Regulations\n\nThe Minister may make regulations.\n\nShort title\n90 This Act is called the Test Act.\n",
           {"is called": ("provision", ["section:90"]), "may make": ("provision", None)}),
    "mz": ("provision", ["art:87"],
           "Artigo 87\n\nO presente regime aplica-se a todos.\n\nSUBSECÇÃO III\n\nDisposições finais\n",
           {"SUBSECÇÃO III": ("heading", None), "aplica-se": ("provision", None)}),
}


def _flat(ps):
    for p in ps:
        yield p
        yield from _flat(p.get("children", []))


def _owner(ps, o):
    return [p for p in _flat(ps) if "children" not in p and p["s"] <= o < p["e"]]


@pytest.mark.parametrize("name", sorted(CASES))
def test_split_owner(name):
    kind, path, text, want = CASES[name]
    A = text.encode()
    ps = E.split_file(A, 0, len(A), kind, dict(path=path))
    assert ps is not None, name
    assert sum(1 for p in ps if p.get("orig")) == 1
    assert next(p for p in ps if p.get("orig"))["kind"] == kind
    assert E._covers(A, 0, len(A), ps)
    for needle, (k, p) in want.items():
        o = A.index(needle.encode())
        h = _owner(ps, o)
        assert len(h) == 1, (name, needle, h)
        assert h[0]["kind"] == k, (name, needle, h[0])
        if p is not None:
            assert h[0].get("path") == p, (name, needle, h[0])


@pytest.mark.parametrize("kind,text", [
    ("provision", "Article 3\n\nThe Minister may make rules.\n"),
    ("preamble", "Considering the need for rules,\n\nthe Parliament enacts:\n"),
    ("signature", "Dado en Madrid, a 1 de enero.\n\nEl Rey.\n"),
])
def test_plain_extent_is_not_split(kind, text):
    A = text.encode()
    assert E.split_file(A, 0, len(A), kind, dict(path=["art:3"] if kind == "provision" else ["pre"])) is None


FILES = {"ar": "cierre.md", "rs": "clan-002.md", "pt": "texto.md", "gi": "front.md",
         "ky": "sec-009.md", "za": "section-089.md", "mz": "art-087.md"}
CONTAINER = {"instrument", "division", "annex", "preamble", "quote", "carried"}


def _act(tmp, name, text):
    d = tmp / "corpus" / "acts" / name
    d.mkdir(parents=True)
    (d / "README.md").write_text("# %s\n" % name)
    fn = FILES[name]
    (d / fn).write_bytes(text.encode())
    (d / "index.txt").write_text(fn + "\n")
    return str(tmp / "corpus"), "acts/" + name


@pytest.mark.parametrize("name", sorted(CASES))
def test_emitted_tree(tmp_path, name):
    """The emitted tree replays and validates; every needle lies in exactly one childless node of the
    right kind; no container holds words of its own."""
    kind, path, text, want = CASES[name]
    root, rel = _act(tmp_path, name, text)
    one, tid, st = TF.emit(root, rel)
    v = run.verify_one(one, "dev")
    assert v["replay"] == "pass" and v["validator"] == "pass", v
    A = text.encode()
    nodes = [n for n in one["node"] if n["segments"]]
    kids = {}
    for n in nodes:
        kids.setdefault(n.get("parent_key"), []).append(n)
    def extent(n):
        return min(g[1] for g in n["segments"]), max(g[2] for g in n["segments"])

    def owns(n, o):   # a leaf owns its extent; a holder of children only its role-marked pieces
        if not kids.get(n["node_key"]):
            return extent(n)[0] <= o < extent(n)[1]
        return any(g[3] is not None and g[1] <= o < g[2] for g in n["segments"])
    owners = [n for n in nodes if n["kind"] != "division"]
    for needle, (k, _p) in want.items():
        o = A.index(needle.encode())
        h = [n for n in owners if owns(n, o)]
        assert len(h) == 1 and h[0]["kind"] == k, (name, needle, [(n["kind"], n["segments"]) for n in h])
    for n in nodes:
        ch = kids.get(n["node_key"])
        if n["kind"] in CONTAINER and ch:
            s, e = extent(n)
            own = bytearray(A[s:e])
            for c in ch:
                for x in range(*extent(c)):
                    if s <= x < e:
                        own[x - s] = 32
            assert not own.strip(), (name, n["kind"], bytes(own).strip()[:60])
    assert st["provisions"] >= 1


V3 = "/data/lint/ast-store/glc-verify3/fcf82781dd0f8790202b28b61140d5c2434891cc/ownership.json"
CASE_DIR = "/tmp/glcfrp_cases"
REAL_PATHS = {0: ["cierre"], 1: ["cierre"], 3: ["pre"], 4: ["pre"], 5: ["pre"], 6: ["sec:9"], 7: ["pre"],
              8: ["art:2"], 9: ["section:89"], 10: ["art:87"]}


@pytest.mark.skipif(not (os.path.exists(V3) and os.path.isdir(CASE_DIR)), reason="verifier copies absent")
def test_verifier_cases():
    """The ten non-BE B1.4 cases (verify3 on fcf8278): each listed byte offset lies in exactly one
    leaf, and that leaf is a provision found in the text (or the next heading, MZ)."""
    d = json.load(open(V3))
    for i, p in REAL_PATHS.items():
        A = open(os.path.join(CASE_DIR, "%d.txt" % i), "rb").read()
        s, e = d[i]["span"]
        ps = E.split_file(A, s, e, d[i]["kind"], dict(path=p))
        assert ps is not None, i
        for o in d[i]["byte_offsets"]:
            h = _owner(ps, o)
            assert len(h) == 1, (i, o)
            assert h[0]["kind"] == ("heading" if i == 10 else "provision"), (i, o, h[0]["kind"])
            assert not h[0].get("orig"), (i, o)


@pytest.mark.parametrize("line", ["Art.º 1.º", "Art.º 12.º - Objecto", "Art.·3.º", "ARTGO 4.º",
                                  "ARTIGOS 5.º e 6.º", "Artigo 7.º", "ARTIGO 8.º"])
def test_pt_article_headings_flag_60130(line):
    assert folder.blind_label(line), line


@pytest.mark.parametrize("line", ["Artes e ofícios", "Arthur Silva, Ministro", "O artista"])
def test_pt_words_are_not_headings(line):
    assert not folder.blind_label(line), line


SN_TABLE = ("Article 2\nSont retirés les baux consentis sur l'assiette foncière du projet, figurant au tableau ci après :\n"
            "N° ORDRE\nPRENOMS ET NOM\nN° LOT\nOBSERVATIONS\n"
            + "".join("%d\nPrenom Nom %d\n%d\nA. A le 14 juin 2004\n" % (n, n, n) for n in range(1, 9)))
CD_TABLE = ("Article 2 :\nLa répartition des sièges pour chacune des provinces est fixée comme suit :\n"
            "N°\nProvinces\nEnrôlés\nSièges obtenus\n"
            + "".join("%d\nProvince %d\n%d.553.322\n%d\n" % (n, n, n, 50 + n) for n in range(1, 9)))


@pytest.mark.parametrize("text", [SN_TABLE, CD_TABLE], ids=["sn-decret-2006-295", "cd-11-014"])
def test_numbered_table_rows_are_not_sections(text):
    """Rows of a table (bare row number, then short cells) stay inside the article (b4 KNOWN_ISSUES 1)."""
    A = text.encode()
    assert E.split_file(A, 0, len(A), "provision", dict(path=["art:2"])) is None


def test_bare_number_with_sentence_is_still_a_section():
    text = ("Article 2\nThe Minister may make rules.\nPowers\n3\nPowers\nThe Minister may act in the cases set out.\n")
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:2"]))
    assert ps is not None
    o = A.index(b"may act")
    h = _owner(ps, o)
    assert len(h) == 1 and h[0].get("path") == ["art:3"], h
