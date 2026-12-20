"""C08: the index rows held outside provision nodes (a title file held as the preamble, pre/sig/toc rows)
are counted at build time with the file roles of the commit that builds, so a plan made before a file
role changed (BR-SP 000-titulo.md, now a preamble) cannot leave the comparison one row short."""
import os

import pyarrow as pa
import pyarrow.parquet as pq

from compiler.frontends.landprov import adapter, run

UNIT = {"unit": "s:test-br", "part": "subnational", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
NAMES = ["000-titulo.md", "art-0001.md", "art-0002.md"]


def _ix(d, act="decreto-2025-1", names=NAMES, paths=None):
    os.makedirs(d, exist_ok=True)
    pq.write_table(pa.table({"act_id": [act] * len(names), "file": [act + "/" + n for n in names],
                             "path": paths or [["art:%d" % i] for i in range(len(names))]}),
                   os.path.join(d, "provisions.parquet"))
    run._HELD.clear()


def _files():
    return {"000-titulo.md": "Decreto nº 1, de 1/1/2025\n\nDispõe sobre a matéria.\n".encode(),
            "art-0001.md": "Artigo 1º - Fica aprovado o regulamento.\n".encode(),
            "art-0002.md": "Artigo 2º - Este decreto entra em vigor na data de sua publicação.\n".encode()}


def test_title_file_rows_counted_at_build(tmp_path):
    ix = str(tmp_path / "ix")
    _ix(ix)
    nf, npre = run._held_rows(ix)
    assert npre == {"decreto-2025-1": 1} and len(nf["decreto-2025-1"]) == 3
    # the plan's stale column said 0; the build's count replaces it
    row = {"act_id": "decreto-2025-1", "corpus_path": "decreto-2025-1", "title": "t", "official_url": None,
           "stated": 3, "stated_pre": npre.get("decreto-2025-1", 0), "single_file": False}
    one = adapter.build_act(UNIT, row, _files())
    kinds = [n["kind"] for n in one["node"]]
    assert kinds.count("preamble") == 1 and one["_stats"]["provisions"] == 2
    assert one["index_act"][0]["provisions"] == 2 == one["_stats"]["provisions"]


def test_body_rows_stay_strict(tmp_path):
    ix = str(tmp_path / "ix")
    _ix(ix, names=["art-0001.md", "art-0002.md", "art-0003.md"])
    assert run._held_rows(ix)[1] == {}
    _ix(ix, names=["a.md", "a.md", "b.md"], paths=[["pre"], ["art:1"], ["sig"]])
    assert run._held_rows(ix)[1] == {"decreto-2025-1": 2}
