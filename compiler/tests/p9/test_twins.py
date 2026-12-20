"""P9 twins: unit tests on temporary folders, and the hand-read gold scored on the corpora."""
import collections
import hashlib
import json
import os

import pytest

from compiler.frontends.multilang import twins as T

GOLD = os.path.join(os.path.dirname(__file__), "data", "twin_gold.json")


def _mk(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)


@pytest.fixture
def ch(tmp_path):
    r = str(tmp_path)
    for d, t in (("101", "Der Bund 3"), ("101/fr", "La Confédération 3"), ("101/it", "La Confederazione 3")):
        _mk(r, d + "/art-001.md", "# Art. 1\n" + t)
    _mk(r, "101/art-002.md", "# Art. 2\nnur deutsch")
    _mk(r, "101/README.md", "| x |")
    return r


def test_same_file_name_in_declared_pair_is_verified(ch):
    assert T.predict(ch, "CH", "101/art-001.md", "101/fr/art-001.md") == "verified"


def test_one_language_only_gets_no_twin(ch):
    assert T.predict(ch, "CH", "101/art-002.md", "101/fr/art-002.md") == "none"
    rows = T.pair_twins(ch, "CH", "101", dict(T.PAIRS[-1][2]), "de", "fr")
    assert [r["a_file"] for r in rows] == ["101/art-001.md"]


def test_different_file_names_are_not_twins(ch):
    assert T.predict(ch, "CH", "101/art-001.md", "101/fr/art-002.md") == "none"


def test_undeclared_pair_is_unverified_and_off(ch):
    _mk(ch, "999/art-001.md", "x")
    _mk(ch, "999/fr/art-001.md", "x")
    assert T.predict(ch, "CH", "999/art-001.md", "999/fr/art-001.md") == "unverified"


def test_one_to_many_and_readme_excluded(ch):
    rows = T.all_twins(ch, "CH")
    de = [r for r in rows if r["a_file"] == "101/art-001.md"]
    assert sorted(r["b_lang"] for r in de) == ["fr", "it"]
    assert not any("README" in r["a_file"] for r in rows)
    assert all(r["state"] == "verified" and r["basis"] == "publisher_file_name" for r in rows)


def test_checks_report_but_never_decide(ch):
    rows = T.all_twins(ch, "CH")
    assert all(r["checks"]["numbers_equal"] for r in rows)
    c = T.checks("a" * 10, "b" * 30)
    assert c["length_ratio_out"] and c["length_ratio"] == 3.0


def test_authentic_is_never_guessed():
    assert T.authentic("BE", "constitution", "de") == "authentic"
    assert T.authentic("CH", "101", "it") == "authentic"
    assert T.authentic("CH", "101", "rm") == "unknown"
    assert T.authentic("BE", "code-penal", "fr") == "unknown"
    assert T.authentic("XX", "y", "fr") == "unknown"


def test_gold_shape():
    g = json.load(open(GOLD, encoding="utf-8"))["items"]
    per = collections.Counter(i["pair"] for i in g)
    assert len(per) == 7 and min(per.values()) >= 30
    assert all(sum(1 for i in g if i["pair"] == p and not i["gold_twin"]) >= 5 for p in per)


def score(gold, roots):
    st = collections.defaultdict(lambda: [0, 0, 0])
    for i in gold:
        root = roots[i["jur"]]
        for f, h in (("a_file", "a_sha256"), ("b_file", "b_sha256")):
            assert hashlib.sha256(open(os.path.join(root, i[f]), "rb").read()).hexdigest() == i[h], i[f]
        p = T.predict(root, i["jur"], i["a_file"], i["b_file"]) == "verified"
        s = st[i["pair"]]
        s[0] += p and i["gold_twin"]
        s[1] += p and not i["gold_twin"]
        s[2] += (not p) and i["gold_twin"]
    return {k: (tp / (tp + fp) if tp + fp else 0.0, tp / (tp + fn) if tp + fn else 0.0) for k, (tp, fp, fn) in st.items()}


def test_gold_precision_recall_on_corpora():
    doc = json.load(open(GOLD, encoding="utf-8"))
    roots = {j: os.environ.get("P9_%s_ROOT" % j, r) for j, r in doc["corpora"].items()}
    if not all(os.path.isdir(r) for r in roots.values()):
        pytest.skip("corpora not present")
    res = score(doc["items"], roots)
    for pair, (p, r) in res.items():
        assert p >= 0.95 and r >= 0.95, (pair, p, r)
