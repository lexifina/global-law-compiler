"""fetch_ids.sh must never delete a tracked or untracked compiler/ids (ORCH 16 Dec 01:07Z)."""
import pathlib
import re

SCRIPT = pathlib.Path(__file__).resolve().parents[2] / "frontends" / "repo_prov" / "fetch_ids.sh"


def test_no_removal_of_core_paths():
    text = SCRIPT.read_text(encoding="utf-8")
    body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
    assert not re.search(r"\brm\b[^\n]*compiler/(ids|tests/identity|schema)", body)
    assert "git ls-files -- compiler/ids" in body          # tracked core left alone
    assert "left unchanged" in body                       # differing untracked copy left alone


def test_no_network_fetch():
    body = SCRIPT.read_text(encoding="utf-8")
    assert "git fetch -q" not in body
