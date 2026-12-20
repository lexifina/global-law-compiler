"""A corpus file that holds more articles than its name says (FLAG-60109: the flat index gives one row per
file; the tree gives one provision per printed article, each with its own address, and loses no text).

cn-gongbao-split 国防动员法: art-027.md prints 第二十七条 and 第二十八条 and there is no art-028.md.
cr-gaceta acuerdo/2008/179: articulo-9.md prints articles 9 and 16 to 24."""
from compiler.tests.landprov._lp_util import build, text, kind

CN = {
    "art-026.md": "第二十六条国家将国防动员潜力统计调查纳入政府统计调查制度体系。\n".encode(),
    "art-027.md": ("第二十七条国家推动经济建设和国防建设协调发展，依托经济社会发展增强国防实力。\n\n"
                   "第二十八条与国防密切相关的建设项目和重要产品目录，由国务院发展改革部门拟定。\n").encode(),
    "art-029.md": "第二十九条列入目录的建设项目和重要产品，应当依照法律进行设计、生产、施工、监理和验收。\n".encode(),
}
CR = {
    "articulo-8.md": "Artículo 8º—Trámite. La boleta se presenta ante la jefatura inmediata.\n".encode(),
    "articulo-9.md": ("Artículo 9º—Requisitos. Toda boleta de autorización debe indicar el motivo.\n\n"
                      "Artículo 16.—Posibilidad de aplicar descansos compensatorios. El jerarca puede autorizarlos.\n\n"
                      "Artículo 17.—Requisitos. Para aplicar los descansos se requiere acuerdo escrito.\n").encode(),
    "articulo-10.md": "Artículo 10.—Plazo. La boleta se tramita dentro de tres días hábiles.\n".encode(),
}


def _check(files, unit, want):
    out = build(files, len(files), unit=unit)
    ps = kind(out, "provision")
    got = [(p["ext"]["file"], p["ext"]["provision_candidate"], p.get("label_raw")) for p in ps]
    assert sorted(got) == sorted(want)      # file order comes from the contents list, not tested here
    assert not any(p["ext"].get("address_repeated") for p in ps)
    # each provision holds exactly its own article, and together they hold the whole text of every file
    for p in ps:
        assert text(out, p).startswith(p["label_raw"])
    for f, b in files.items():
        parts = [text(out, p) for p in ps if p["ext"]["file"] == f]
        assert "".join(b.decode().split()) == "".join("".join(parts).split())


def test_cn_file_with_two_articles():
    _check(CN, "2:test-cn", [("art-026.md", "art:26", "第二十六条"), ("art-027.md", "art:27", "第二十七条"),
                             ("art-027.md", "art:28", "第二十八条"), ("art-029.md", "art:29", "第二十九条")])


def test_cr_file_with_later_articles():
    _check(CR, "2:test-cr", [("articulo-8.md", "art:8", "Artículo 8º"), ("articulo-9.md", "art:9", "Artículo 9º"),
                             ("articulo-9.md", "art:16", "Artículo 16"), ("articulo-9.md", "art:17", "Artículo 17"),
                             ("articulo-10.md", "art:10", "Artículo 10")])
