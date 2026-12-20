"""Layout fixtures for the F2A adapter (glc-f-land-prov's compiler/frontends/landprov), written before the adapter.
Each fixture is a synthetic act folder in one of the layouts measured in the units claimed by glc-f-land-prov-2.
Expected provision counts come from the files' own designations (path-blind), never from file names.
Skipped until compiler.frontends.landprov.adapter exists; the contract is build_act(unit, act_row, files) -> Bundle
(or a dict of table rows) whose node table has kind == "provision" rows."""
import os, sys, pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # compiler/tests: glcv
import blind


UNIT = {"unit": "2:test-split", "part": "nat2", "root": None, "licence": "test", "corpus_repo": "test"}

# name -> (files in index.txt order, expected provisions, note)
FIX = {
    "cn_plain": ({"index.txt": "preamble.md\nart-001.md\nart-002.md\n", "meta.json": '{"title": "某法", "url": "http://example.invalid/a"}',
                  "preamble.md": "某法\n\n第一章　总则\n", "art-001.md": "第一条为了……，制定本法。\n", "art-002.md": "第二条本法适用于……。\n"},
                 2, "one file per article; preamble holds a chapter heading only"),
    "cn_swallowed": ({"index.txt": "art-027.md\nart-029.md\n", "meta.json": '{"title": "某法"}',
                      "art-027.md": "第二十七条国家推动……。\n\n第二十八条与国防密切相关的……。\n", "art-029.md": "第二十九条……。\n"},
                     3, "art-027.md runs on into 第二十八条, which has no own file: the tree must hold 3 provisions"),
    "lv_dup": ({"index.txt": "preamble.md\npt-001.md\npt-002.md\npt-001-dup-2.md\n", "meta.json": '{"title": "Lēmums Nr.91"}',
                "preamble.md": "Lēmums Nr.91\n", "pt-001.md": "1. Atzīt ...\n", "pt-002.md": "2. Uzdot ...\n",
                "pt-001-dup-2.md": "1. Valsts celtniecības rūpnīca\n"},
               3, "dup files are repeated numbering in an annex list: reading order from index.txt, not file names; "
                  "preamble.md (title line) is a preamble node, not a provision (the index counts it as row 'pre')"),
    "lv_nested": ({"index.txt": "pt-003.md\n", "meta.json": '{"title": "Noteikumi"}',
                   "pt-003.md": "3. Noteikumi nosaka:\n3.1. kārtību;\n3.2. termiņus.\n"},
                  1, "3.1 and 3.2 are sub-points of 3: one provision (sub-points are paragraphs, not provisions)"),
    "cr_grouped": ({"index.txt": "articulo-1.md\ndisposiciones-transitorias.md\n", "meta.json": '{"title": "Reglamento", "source_url": "https://example.invalid/x.pdf"}',
                    "articulo-1.md": "Artículo 1.—Objeto.\n",
                    "disposiciones-transitorias.md": "Transitorio I.—Primero.\n\nTransitorio II.—Segundo.\n\nTransitorio III.—Tercero.\n"},
                   4, "three transitory provisions in one file without a number of its own"),
    "lv_readme": ({"README.md": "# Saistošie noteikumi\n\nRīgas dome, saistošie noteikumi Nr. 1; <https://likumi.lv/ta/id/1>\n",
                   "pt-001.md": "1. Noteikumi nosaka kārtību.\n", "pt-002.md": "2. Noteikumi stājas spēkā.\n"},
                  2, "lv-local README.md is a title card (title, citation, URL), not a provision (index: 0 README rows)"),
    "lv_dup_same_bytes": ({"index.txt": "pt-001.md\npt-002.md\npt-001-dup-2.md\npt-002-dup-2.md\n",
                           "pt-001.md": "1. Teksts A.\n", "pt-002.md": "2. Teksts B.\n",
                           "pt-001-dup-2.md": "1. Cits teksts.\n", "pt-002-dup-2.md": "2. Teksts B.\n"},
                          4, "vestnesis 1994/03/id-58036: a -dup-N file with the same bytes as an earlier file is a "
                             "further occurrence listed in index.txt (index row kept): 4 provisions"),
    "lv_held_over": ({"pt-014.md": "14. Noteikumi.\n", "pt-015.md": "15. Apbūve (14006).\n4.8.1.4. Parametri\n16. 80 10\n6. KĀRTĪBA\n17. Inženiertīklus precizē.\n"},
                     3, "valmieras-novada-dome/348135: the last file runs on into point 17, which has no file (\"16. 80 10\" is a table row): 3 provisions"),
    "lv_page_record": ({"pt-001.md": "1. Noteikumi.\n", "pt-002.md": "2. Stājas spēkā.\nTiesību akta pase\nNosaukums: Noteikumi\n18. Pieņemts\n<div class=\"x\">\n"},
                       2, "valmieras-novada-dome/348135: the likumi.lv record card after the last point is a note, not text of point 2 and not a split"),
    "cr_texto_firma": ({"index.txt": "texto.md\nfirma.md\n", "texto.md": "BANCO CENTRAL\n\nArtículo 1.—Objeto. Uno.\n\nArtículo 2.—Dos.\n\nArtículo 3.—Tres.\n",
                        "firma.md": "Rige a partir de su publicación.—Lic. N. N., Secretario.\n"},
                       3, "cr-gaceta texto.md holds the whole act (index row 'text'); firma.md is a signature block (index row 'sig'), not a provision"),
    "toc_preamble": ({"index.txt": "preamble.md\nart-001.md\n", "meta.json": '{"title": "某法"}',
                      "preamble.md": "目录\n第一章　总则\n第二章　附则\n\n第一章　总则\n", "art-001.md": "第一条……。\n"},
                     1, "a contents list in the preamble is not provisions"),
}

def _write(tmp, files):
    for n, t in files.items():
        (tmp / n).write_text(t, encoding="utf-8")
    return {n: (tmp / n).read_bytes() for n in files}

def _provisions(out):
    rows = out.rows("node") if hasattr(out, "rows") else out["node"]
    return [r for r in rows if r.get("kind") == "provision"]

def test_fixture_labels_are_path_blind():
    # the expected counts above agree with the path-blind reader on the provision files
    assert blind.first_label("第二十七条国家".encode()) is not None
    assert len(blind.inner_labels(FIX["cn_swallowed"][0]["art-027.md"].encode())) == 2

@pytest.mark.parametrize("name", sorted(FIX))
def test_layout(tmp_path, name):
    adapter = pytest.importorskip("compiler.frontends.landprov.adapter")
    files, want, note = FIX[name]
    data = _write(tmp_path, files)
    unit = dict(UNIT, root=str(tmp_path.parent))
    act_row = {"act_id": tmp_path.name, "corpus_path": tmp_path.name, "title": "t", "official_url": None}
    out = adapter.build_act(unit, act_row, data)
    assert len(_provisions(out)) == want, note


def test_acquisition_without_revision_uses_official_url():
    """A holding read page by page (no repository commit) records the act's official address."""
    from compiler.frontends.landprov import adapter
    unit = {"unit": "l:lv-local", "licence": "Autortiesību likums 6. pants", "root": "/x"}
    act = dict(act_id="a/1", corpus_path="a/1", title="t", official_url="https://likumi.lv/ta/id/1")
    out = adapter.build_act(unit, act, {"index.txt": b"pt-001.md\n", "pt-001.md": "1. Teksts.\n".encode()})
    acq = out["acquisition"]
    assert acq and all(a.get("retrieved_from") == "https://likumi.lv/ta/id/1" for a in acq)
    unit2 = dict(unit, commit="abc")
    out2 = adapter.build_act(unit2, act, {"index.txt": b"pt-001.md\n", "pt-001.md": "1. Teksts.\n".encode()})
    assert all("retrieved_from" not in a and a["commit"] == "abc" for a in out2["acquisition"])


def test_same_bytes_occurrence_is_held(tmp_path):
    """A further occurrence with the same bytes as an earlier file has no coordinates of its own yet
    (vestnesis 1994/03/id-58036, FLAG-10167): the tree is held with its reason, not emitted."""
    from compiler.frontends.landprov import adapter
    files, want, _ = FIX["lv_dup_same_bytes"]
    data = _write(tmp_path, files)
    unit = dict(UNIT, root=str(tmp_path.parent))
    act_row = {"act_id": tmp_path.name, "corpus_path": tmp_path.name, "title": "t",
               "official_url": "https://example.invalid/1", "stated": 4}
    out = adapter.build_act(unit, act_row, data)
    assert len(_provisions(out)) == want
    assert out["_held"]["reason"] == "repeated_occurrence_same_bytes"
    assert out["_held"]["files"] == ["pt-002-dup-2.md=pt-002.md"]


def test_no_repeat_is_not_held(tmp_path):
    from compiler.frontends.landprov import adapter
    files, _, _ = FIX["lv_dup"]
    data = _write(tmp_path, files)
    unit = dict(UNIT, root=str(tmp_path.parent))
    out = adapter.build_act(unit, {"act_id": tmp_path.name, "corpus_path": tmp_path.name, "title": "t",
                                   "official_url": None}, data)
    assert "_held" not in out
