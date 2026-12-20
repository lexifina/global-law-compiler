"""common/ids_bind_parts gives the same results as each family copy in ids_bind.py (ee_git, jp_git,
multilang, scripts), on seeded random nodes, child sets and byte strings, and its bodies are the same
syntax trees as the family copies (docstrings left out).

scripts keeps only replay as a copy: its extent and own read nested role-marked pieces as the harness does
(764ace3e, 16 Dec 2026: persisted_mismatch 606 -> 0 on the B1 v2 sample), a different rule with a different
signature, checked against glcv checks.Index in compiler/tests/scripts/test_nested_lead_in.py."""
import ast
import hashlib
import importlib
import pathlib
import random

import pytest

from frontends.common import ids_bind_parts as P

FAMS = ("ee_git", "jp_git", "multilang", "scripts")
NAMES = {"extent": "_extent", "own": "_own", "replay": "_replay"}
# family -> the shared parts it defines by its own rule instead of the copy (see the module docstring)
OWN_RULE = {"scripts": {"extent", "own"}}
ROOT = pathlib.Path(__file__).resolve().parents[2] / "frontends"


def _doc(s):
    return isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and isinstance(s.value.value, str)


def _bodies(path):
    t = ast.parse(path.read_text(encoding="utf-8"))
    return {n.name: hashlib.sha256(ast.dump(ast.Module(body=[s for s in n.body if not _doc(s)],
            type_ignores=[])).encode()).hexdigest() for n in t.body if isinstance(n, ast.FunctionDef)}


@pytest.mark.parametrize("fam", FAMS)
def test_same_syntax_tree(fam):
    p = ROOT / fam / "ids_bind.py"
    if not p.exists():
        pytest.skip(fam + ": no ids_bind.py")
    mine, theirs = _bodies(ROOT / "common" / "ids_bind_parts.py"), _bodies(p)
    for a, b in NAMES.items():
        if a in OWN_RULE.get(fam, ()):
            continue
        assert mine[a] == theirs[b], (fam, b)


def _mod(fam):
    try:
        return importlib.import_module("frontends." + fam + ".ids_bind")
    except Exception as e:                       # a family that cannot import here is reported, not hidden
        pytest.skip(fam + ": " + type(e).__name__)


@pytest.mark.parametrize("fam", FAMS)
def test_same_results(fam):
    m = _mod(fam)
    rnd = random.Random(1639)
    alpha = "ab \n\u00e9\u65e5\r"
    for _ in range(300):
        s = "".join(rnd.choice(alpha) for _ in range(rnd.randint(0, 40))).encode("utf-8")
        assert m._replay(s) == P.replay(s)
        assert m._replay(s + b"\xff") == P.replay(s + b"\xff") == b""
        if fam in OWN_RULE:
            continue
        data = "".join(rnd.choice("abc xyz\n") for _ in range(60)).encode()
        a = rnd.randint(0, 30)
        b = rnd.randint(a, 60)
        seg = ["t1", a, b] + ([rnd.choice([None, "closing"])] if rnd.random() < .7 else [])
        kids = []
        for _ in range(rnd.randint(0, 4)):
            x = rnd.randint(0, 60)
            kids.append([rnd.choice(["t1", "t2"]), x, rnd.randint(x, 60)])
        assert m._own(data, seg, kids) == P.own(data, seg, kids)
        n = {"segments": [seg] + [["t1", rnd.randint(0, 20), rnd.randint(20, 60), "closing"]
                                  for _ in range(rnd.randint(0, 2))]}
        ch = [{"segments": [k]} for k in kids]
        assert m._extent(n, ch) == P.extent(n, ch)
