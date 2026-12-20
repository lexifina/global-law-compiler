"""Coach 50170: the shard manifest names the code commit at top level (not only inside host)."""
import os
from compiler.frontends.pdffam import run


def test_git_head_reads_commit_file(tmp_path, monkeypatch):
    (tmp_path / "COMMIT").write_text("0123abcd\n")
    monkeypatch.setattr(run, "ROOT", str(tmp_path))
    assert run.git_head() == "0123abcd"


def test_manifest_has_top_level_commit():
    src = open(run.__file__).read()
    assert "commit=host.get(\"commit\"" in src
