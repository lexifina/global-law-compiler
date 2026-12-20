"""FLAG-60118 (443 article labels reported missing). Measured on corpus 049d739ed5fb:
no provision file holds more than one "# Art." heading line (142,484 .md files: 129,052 with
one heading, 13,432 with none), so "open a provision on every Art. N. heading line" adds nothing.
440 of the 443 labels lie inside a range heading, e.g. ustawa/1960/168/art-164-do-179.md
"# Art. 164-179." / "(uchylone)": the tree holds ONE provision with label_key "art:164-179",
label_end "179", state repealed_marker; the reported labels are its members.
3 (ustawa/1974/141 art. 19-21) are named only in a division heading
"## (zawierający art. 19-21 - uchylony)": kept verbatim as a heading node, never minted as provisions."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
from glcv.bundle import Bundle
import run_bundle as RB

README = ("# Ustawa z dnia 14 czerwca 1960 r. Kodeks postępowania administracyjnego\n\n"
          "Dz.U. 1960 nr 30 poz. 168 · <https://eli.gov.pl/api/acts/DU/1960/168>\n").encode()
RANGE = "## Dział III Przepisy szczególne w sprawach ubezpieczeń społecznych\n\n# Art. 164-179.\n\n(uchylone)\n".encode()
DIV = ("## Rozdział III\n\n## (zawierający art. 19-21 - uchylony)\n\n## Dział DRUGI Stosunek pracy\n\n"
       "## Rozdział I\n\n## Przepisy ogólne\n\n# Art. 22.\n\n§ 1. Tekst.\n").encode()
A, K = "ustawa/1960/168", "ustawa/1974/141"


def _nodes(tmp_path):
    files = [(A + "/art-164-do-179.md", RANGE, None), (K + "/art-022.md", DIV, None)]
    b, stats = RB.build(files, "run-test", {A: README, K: README})
    b.save(str(tmp_path / "b"))
    b = Bundle.load(str(tmp_path / "b"))
    by = {s["path"]: s for s in stats}
    return b, by


def test_range_heading_one_provision(tmp_path):
    b, by = _nodes(tmp_path)
    t = by[A + "/art-164-do-179.md"]
    assert t["state"] == "repealed_marker"
    ps = [n for n in b.rows("node") if n["tree_id"] == t["tree_id"] and n["kind"] == "provision"]
    assert len(ps) == 1
    p = ps[0]
    assert p["ext"]["label_key"] == "art:164-179" and p["label_end"] == "179"


def test_division_note_kept_as_heading(tmp_path):
    b, by = _nodes(tmp_path)
    t = by[K + "/art-022.md"]["tree_id"]
    ns = [n for n in b.rows("node") if n["tree_id"] == t]
    ps = [n for n in ns if n["kind"] == "provision"]
    assert [p["ext"]["label_key"] for p in ps] == ["art:22"]
    assert sum(n["kind"] == "heading" for n in ns) >= 5
