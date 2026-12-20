"""`pytest` from the repository root runs the whole suite through tools/run_tests.sh.

The test modules share basenames across folders (test_adapter, test_b1, ...), so one pytest process cannot collect
compiler/tests at once; tools/run_tests.sh runs one process per folder. With no path on the command line (or the
root or compiler/tests as the path), this hook hands over to that script with the same Python and returns its exit
status. A pytest call naming a folder or file inside compiler/tests runs as usual.
"""
import os
import subprocess
import sys

_ROOT = os.path.dirname(os.path.abspath(__file__))


def pytest_cmdline_main(config):
    args = [a for a in config.args if not a.startswith("-")]
    whole = {os.path.normpath(p) for p in (_ROOT, os.path.join(_ROOT, "compiler", "tests"))}
    if args and any(os.path.normpath(os.path.abspath(a)) not in whole for a in args):
        return None
    env = dict(os.environ, PY=os.environ.get("PY", sys.executable))
    return subprocess.call(["bash", os.path.join(_ROOT, "tools", "run_tests.sh")], cwd=_ROOT, env=env)
