"""Label acceptance for pilot P2 Estonia (Decisions tab: >= 99.5% with paths,
>= 95% blind to paths). Gold is the publisher's contents list in each act's
README at the PIN ("| [§ x](para-..md) |"), read apart from the provision
files; the reader sees only the provision file's first line (blind) or the
first line and the file name (with paths). Tax acts are scored apart."""
import pytest
from conftest import HISTORY
from ee_git import score as S


@pytest.fixture(scope="session")
def res():
    return S.score(str(HISTORY))


def test_gold_is_complete(res):
    assert res["readme_rows"] >= 34000
    assert res["gold_uncanonical"] == []
    assert res["acts_without_readme"] == []
    # listed in a README but no file at the PIN: reported, not scored
    assert res["not_held"] <= 20


@pytest.mark.parametrize("grp", ["non_tax", "tax", "all"])
def test_thresholds(res, grp):
    g = res["groups"][grp]
    assert g["n"] > 0
    assert g["with_paths"]["rate"] >= 0.995, g
    assert g["blind"]["rate"] >= 0.95, g


def test_non_tax_population(res):
    assert res["groups"]["non_tax"]["n"] >= 33000


def test_exact_printed_label(res):
    """Rule 4: the printed label is kept exactly."""
    for grp in ("non_tax", "tax"):
        e = res["groups"][grp]["exact_label"]
        assert e["compared"] == res["groups"][grp]["n"]
        assert e["equal"] == e["compared"]
