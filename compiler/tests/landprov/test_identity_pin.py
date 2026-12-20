"""The identity pin of the landing-per-provision adapter names a commit of the identity core, and its
table of file hashes is that commit's own record of compiler/ids, file by file."""
import os
import subprocess

import pytest

from compiler.frontends.landprov import ident

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def _record(commit):
    out = subprocess.run(("git", "-C", ROOT, "ls-tree", commit, "compiler/ids/"), capture_output=True, text=True)
    if out.returncode != 0 or not out.stdout.strip():
        pytest.skip("no git record of %s here" % commit[:12])
    rows = [line.split() for line in out.stdout.splitlines()]
    return {os.path.basename(r[3]): r[2] for r in rows if r[1] == "blob"}


def test_table_is_the_pinned_commit_record():
    assert _record(ident.PIN) == ident.BLOBS


def test_table_covers_every_file_of_the_core():
    here = os.path.dirname(os.path.abspath(ident.keys.__file__))
    assert sorted(f for f in os.listdir(here) if f.endswith(".py")) == sorted(ident.BLOBS)


def test_a_file_that_differs_from_the_pin_is_refused(monkeypatch):
    monkeypatch.setitem(ident.BLOBS, "resolver.py", "0" * 40)
    with pytest.raises(RuntimeError, match="resolver.py"):
        ident.check()
