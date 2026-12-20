"""B1 bundle helpers: draw is the harness draw; stated counts only where the source prints them."""
import gzip
import json
import random

from compiler.frontends.gazette import b1


def _scope(tmp_path, n):
    rows = ["u%d\ta/%03d\ta/%03d.md\t1\t\n" % (i % 3, i, i) for i in range(n)]
    with gzip.open(tmp_path / "eligible.tsv.gz", "wt", encoding="utf-8") as f:
        f.writelines(rows)
    return tmp_path


def test_draw_matches_harness_rule(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "N", 5)
    sc = _scope(tmp_path, 40)
    out = tmp_path / "out"
    assert b1.draw(str(sc), str(out)) == (40, 5)
    el = json.loads((out / "eligible.json").read_text())
    assert el["eligible"] == sorted(el["eligible"]) and len(set(el["eligible"])) == 40
    assert sorted(el["sample"]) == sorted(random.Random(el["seed"]).sample(el["eligible"], 5))
    with gzip.open(out / "FILES.tsv.gz", "rt") as f:
        ids = {l.split("\t")[1] + "/" + l.split("\t")[2] for l in f}
    assert ids == set(el["sample"])


def test_draw_rejects_duplicate_ids(tmp_path):
    with gzip.open(tmp_path / "eligible.tsv.gz", "wt") as f:
        f.writelines(["u\ta\ta.md\t1\t\n", "u\ta\tb.md\t1\t\n"])
    try:
        b1.draw(str(tmp_path), str(tmp_path / "o"))
    except ValueError:
        return
    raise AssertionError("duplicate eligible ids accepted")


def test_stated_only_for_printed_sole_article():
    sole = {"basis": "sole_article_label", "stated": 1}
    assert b1.stated_of({"printed": sole}) == 1
    assert b1.stated_of({"printed": sole, "transitional": 2}) is None
    assert b1.stated_of({"printed": None, "stated": 7}) is None
    assert b1.stated_of({"printed": {"basis": "index", "stated": 3}}) is None


def test_draw_header_is_stable(tmp_path):
    sc = _scope(tmp_path, 8)
    b1.draw(str(sc), str(tmp_path / 'out'))
    data = (tmp_path / 'out' / 'FILES.tsv.gz').read_bytes()
    assert data[4:8] == bytes(4) and not (data[3] & 8)
    assert len(gzip.decompress(data).splitlines()) == 8


def test_acquisition_map_header_is_stable(tmp_path, monkeypatch):
    from compiler.frontends.gazette import acqbasis
    sha = 'a' * 40

    def fixture(repo, *args):
        assert repo == 'france-law'
        if args[0] == 'rev-parse':
            return sha + '\n'
        assert args == ('ls-tree', '-r', 'HEAD:journal-officiel')
        return '100644 blob ' + 'b' * 40 + '\ttexte.md\n'

    monkeypatch.setattr(acqbasis, '_git', fixture)
    assert acqbasis.build_map('france-law', str(tmp_path)) == sha
    data = (tmp_path / ('france-law@' + sha + '.tsv.gz')).read_bytes()
    assert data[4:8] == bytes(4) and not (data[3] & 8)
    assert gzip.decompress(data) == b'texte.md\t' + b'b' * 40 + b'\n'
