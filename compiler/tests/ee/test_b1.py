"""B1 bundle helpers, with invented records only."""
from compiler.frontends.ee_git import b1
from compiler.frontends.ee_git.run_bundle import build


def test_draw_is_harness_rule():
    import random
    paths = ["seadused/a/para-%03d.md" % i for i in range(50)]
    one = b1.draw(paths, n=10)
    assert one == sorted(random.Random(b1.SEED).sample(paths, 10))
    assert one == b1.draw(paths, n=10) and one == sorted(one) and len(one) == 10
    assert b1.draw(paths, n=10, seed="other") != one


def test_draw_size():
    paths = ["ps/para-%03d.md" % i for i in range(7)]
    assert b1.draw(paths, n=2000) == sorted(paths)
    assert len(b1.draw(["x/para-%04d.md" % i for i in range(3000)])) == 2000


def test_readme_rows():
    text = ("# Seadus\n\n| Paragrahv | Pealkiri |\n|---|---|\n"
            "| [§ 4](para-004.md) | Esimene |\n| [§ 4¹](para-004b1.md) | Lisatud |\n"
            "| [Preambul](preambul.md) | |\n| [Muu](lisa.pdf) | |\n")
    assert b1.readme_rows(text) == ["para-004.md", "para-004b1.md", "preambul.md"]


def test_stated_counts():
    files = [("seadused/demo/para-001.md", "# § 1. Pealkiri\n\nTekst.\n".encode()),
             ("seadused/demo/para-002.md", "# § 2. Teine\n\nTekst.\n".encode())]
    b, _ = build(files, "test")
    rows, rep = b1.stated_counts(b, {"seadused/demo": ["para-001.md"]}, [p for p, _ in files])
    assert len(rows) == 1 and rows[0]["count"] == 1 and rows[0]["kind"] == "provision"
    assert rep["unlisted"] == ["seadused/demo/para-002.md"]
    assert rep["acts"]["seadused/demo"]["equal"] is False
    assert rep["acts"]["seadused/demo"]["only_files"] == ["para-002.md"]


def test_stated_counts_match_parse():
    files = [("seadused/demo/para-001.md", "# § 1. Pealkiri\n\n(1) Üks.\n\n(2) Kaks.\n".encode())]
    b, _ = build(files, "test")
    rows, _ = b1.stated_counts(b, {"seadused/demo": ["para-001.md"]}, [files[0][0]])
    b.tables["stated_count"] = rows
    got = sum(1 for n in b.rows("node") if n["kind"] == "provision")
    assert got == rows[0]["count"]


def test_eligible_holds_tax_acts():
    files = [("seadused/demo/para-001.md", "# § 1. A\n".encode()),
             ("seadused/tums/para-001.md", "# § 1. B\n".encode())]
    emit, held = b1.eligible(files)
    assert emit == ["seadused/demo/para-001.md"]
    assert [h["path"] for h in held] == ["seadused/tums/para-001.md"]


def test_list_hash_stable():
    assert b1.list_hash(["a", "b"]) == b1.list_hash(["a", "b"]) != b1.list_hash(["b", "a"])
