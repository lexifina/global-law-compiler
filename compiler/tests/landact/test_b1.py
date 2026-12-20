"""B1 sample: deterministic draw, directory rows expanded, sealed rows excluded, stated counts."""
import gzip
import json
import os

from compiler.frontends.landact import b1


def _scope(tmp):
    root = tmp / "corpus"
    (root / "acts" / "d").mkdir(parents=True)
    for n in ("a", "b"):
        (root / "acts" / (n + ".md")).write_text("# %s\n" % n)
    for n in ("x", "y", "z"):
        (root / "acts" / "d" / (n + ".md")).write_text("# %s\n" % n)
    (root / "acts" / "d" / "note.txt").write_text("not a law\n")
    sc = tmp / "gen1"
    sc.mkdir()
    (sc / "UNITS.json").write_text(json.dumps({"units": [{"unit": "u1", "root": str(root)},
                                                         {"unit": "coe-ecthr", "root": "/nonexistent/coe-ecthr"}]}))
    rows = ["h\tu1\ta\tacts/a.md\t3\t", "h\tu1\tb\tacts/b.md\t\t", "h\tu1\td\tacts/d\t\t",
            "h\tcoe-ecthr\tq\tq.md\t1\t"]
    with gzip.open(sc / "FILES.tsv.gz", "wt") as f:
        f.write("".join(r + "\n" for r in rows))
    return sc


def test_eligible_expands_dirs_and_skips_sealed(tmp_path):
    el, roots = b1.eligible(str(_scope(tmp_path)))
    ids = [e[0] for e in el]
    assert ids == ["u1/a", "u1/b", "u1/d/x", "u1/d/y", "u1/d/z"]
    assert el[0][4] == "3" and el[2][4] == "" and el[2][3] == "acts/d/x.md"
    assert not any("coe-ecthr" in i for i in ids)




def _sel(tmp_path, monkeypatch, el, root, routes, n):
    import gzip as gz
    monkeypatch.setattr(b1, "N", n)
    monkeypatch.setattr(b1, "eligible", lambda scope: (el, {"u": str(root)}))
    from compiler.frontends.landact import run as R
    monkeypatch.setattr(R, "tax_profiles", lambda p: {})
    monkeypatch.setattr(R, "units_meta", lambda scope: {"u": {"unit": "u"}})
    (tmp_path / "s").mkdir()
    (tmp_path / "s" / "UNITS.json").write_text('{"units": []}')
    with gz.open(tmp_path / "s" / "FILES.tsv.gz", "wt") as f:
        f.write("")
    with gz.open(tmp_path / "e.tsv.gz", "wt") as f:
        f.write("".join("\t".join(r) + "\n" for r in routes))
    a = type("A", (), dict(out=str(tmp_path / "o"), scope=str(tmp_path / "s"), tax="", elig=str(tmp_path / "e.tsv.gz")))()
    b1.select(a)
    return tmp_path / "o"


def test_select_is_the_seeded_draw_over_held_ids(tmp_path, monkeypatch):
    """Not-held ids are gaps (listed, not eligible); the sample is random.Random(SEED).sample(eligible, N)."""
    import hashlib
    import random
    root = tmp_path / "c"
    root.mkdir()
    ids = ["u/a%02d" % i for i in range(12)]
    el = [(i, "u", i.split("/")[1], i.split("/")[1] + ".md", "", "") for i in ids]
    routes = []
    for k, i in enumerate(ids):
        p = root / (i.split("/")[1] + ".md")
        if k % 4 == 0:
            routes.append((i, "gap", "", str(p)))
            continue
        p.write_text("x%d" % k)
        routes.append((i, "parse", hashlib.sha256(p.read_bytes()).hexdigest(), str(p)))
    o = _sel(tmp_path, monkeypatch, el, root, routes, 4)
    held = [r[0] for r in routes if r[1] == "parse"]
    assert (o / "eligible.txt").read_text().split() == held
    assert (o / "gaps.txt").read_text().split() == [r[0] for r in routes if r[1] == "gap"]
    got = (o / "sample.txt").read_text().split()
    assert sorted(got) == sorted(random.Random(b1.SEED).sample(held, 4)) and got == sorted(got)
    assert all(l.split("\t")[7].startswith(str(root)) for l in (o / "sample.tsv").read_text().splitlines())


def test_select_reads_a_renamed_file_under_its_index_id(tmp_path, monkeypatch):
    """The index path acts/q.md was renamed to acts/law-1-q.md (front matter number q): the drawn row is
    hashed and staged from the held file, and keeps its index id and index path in the sample."""
    import hashlib
    root = tmp_path / "c"
    (root / "acts").mkdir(parents=True)
    p = root / "acts" / "law-1-q.md"
    p.write_text('---\nnumber: "q"\n---\n\n## § 1\n\nText.\n')
    el = [("u/acts/q", "u", "acts/q", "acts/q.md", "", "")]
    o = _sel(tmp_path, monkeypatch, el, root, [("u/acts/q", "parse", hashlib.sha256(p.read_bytes()).hexdigest(), str(p))], 1)
    assert (o / "sample.txt").read_text().split() == ["u/acts/q"]
    assert (o / "sample.tsv").read_text().split("\t")[3] == "acts/q.md"
    assert (o / "stage.list").read_text().strip().endswith("acts/law-1-q.md")


def test_stated_by_source():
    from compiler.frontends.landact import adapter as A
    from compiler.frontends.common import marker_screen as MS
    f = lambda t: b1.stated_by_source(t.encode(), A, MS)[:2]
    assert f("DECRETO N. 1\n\nArtigo único. Fica aprovado o regulamento.\n") == (1, "sole article phrase printed in the source")
    assert f("Texto que cita o artigo único da lei anterior.\n")[0] is None       # phrase inside a sentence: no count
    toc = "Inhaltsverzeichnis\n\n## § 1\nZweck\n## § 2\nBegriffe\n## § 3\nInkrafttreten\n\n## § 1\nZweck\n\nText.\n" \
          "## § 2\nBegriffe\n\nText.\n## § 3\nInkrafttreten\n\nText.\n"
    assert f(toc) == (3, "printed contents list entries")
    assert f("## § 1\n\nText.\n\n## § 2\n\nText.\n") == (None, "no count stated in the source")


def test_stated_by_source_annexed_text():
    from compiler.frontends.landact import adapter as A
    from compiler.frontends.common import marker_screen as MS
    f = lambda t: b1.stated_by_source(t.encode(), A, MS)[:2]
    # the sole article approves an annexed regulation that has its own articles: the source states no count
    ann = "DISPONGO:\n\n## Artículo único.- Aprobación del Reglamento.\n\nSe aprueba el Reglamento.\n\n" \
          "## Artículo 1.- Objeto.\n\nTexto.\n\n## Artículo 2.- Principios.\n\nTexto.\n"
    assert f(ann) == (None, "sole article phrase, then an annexed text with its own articles")
    # a contents list of numbered document sections ('1.1', '2.1') is not a list of provisions
    doc = "## § 1.\nText.\n## § 2.\nText.\n\nSpis treści\n\n1.1 Wielkość ....... 3\n1.2 Stan ....... 4\n\n" \
          "1.1 Wielkość\n\nText.\n1.2 Stan\n\nText.\n"
    assert f(doc)[0] is None


def test_empty_archive_placeholder_is_not_a_tax_profile(tmp_path):
    from compiler.frontends.landact import run
    empty, body = (run.adapter.sha(b) for b in (b'', b'Art. 1'))
    path = tmp_path / 'profiles.tsv'
    path.write_text(f'{empty}\t0\tunavailable\n{body}\t1\theld\n')
    assert run.tax_profiles(path) == {body: 'held'}
