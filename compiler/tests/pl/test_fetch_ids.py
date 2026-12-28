"""fetch_ids.sh of a family never removes or replaces the tracked identity core (compiler/ids)."""
import pathlib
import subprocess

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[3]


@pytest.mark.parametrize("family", ["landact", "pl_prov"])
def test_tracked_core_is_left_alone(tmp_path, family):
    if not (ROOT / ".git").exists():
        pytest.skip("not a git checkout")
    clone = tmp_path / "clone"
    subprocess.run(["git", "clone", "-q", "--shared", str(ROOT), str(clone)], check=True, timeout=300)
    # the scripts of this checkout, committed or not
    for f in (family, "repo_prov"):
        rel = pathlib.Path("compiler/frontends", f, "fetch_ids.sh")
        (clone / rel).write_bytes((ROOT / rel).read_bytes())
    r = subprocess.run(["bash", "compiler/frontends/%s/fetch_ids.sh" % family], cwd=clone, timeout=300,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    changed = subprocess.run(["git", "status", "--porcelain", "--", "compiler/ids"], cwd=clone, check=True,
                             capture_output=True, text=True).stdout
    assert changed == ""
