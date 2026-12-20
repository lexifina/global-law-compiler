"""Taiwan 中央法規標準法 第13條 and the dating of versions (EXP-30234).

第13條: 「法規明定自公布或發布日施行者，自公布或發布之日起算至第三日起發生效力。」
(law.moj.gov.tw, pcode=A0030133, 修正日期 民國93年05月19日). The promulgation day
is day one, so the act takes effect on promulgation + 2 days.

Held records (taiwan-law history, 12,039 commits): 3,835 of 3,835 commits with
In-force-basis "third-day-after-promulgation" and a stated promulgation day have
In-force = promulgation + 2. The commit author date is not a safe date: 638 TW
and 2,210 KO commits carry 1970-01-01 (git cannot store earlier dates); the real
day is only in the In-force trailer. A version reader must take valid_from from
the trailer, never from the author date.
"""
import datetime
import importlib

import pytest

# (promulgated, In-force) pairs read from held commit bodies (taiwan-law)
HELD = [
    ("2008-08-06", "2008-08-08"),   # 期貨交易稅條例 修正
]


def third_day(promulgated: str) -> str:
    d = datetime.date.fromisoformat(promulgated)
    return (d + datetime.timedelta(days=2)).isoformat()


@pytest.mark.parametrize("prom,inf", HELD)
def test_third_day_rule_matches_held_record(prom, inf):
    assert third_day(prom) == inf


def test_third_day_counts_promulgation_as_day_one():
    # not prom + 3, and not the promulgation day itself
    assert third_day("2024-02-28") == "2024-03-01"   # leap year
    assert third_day("2023-12-30") == "2024-01-01"


def _reader():
    try:
        return importlib.import_module("compiler.frontends.repo_prov.versions")
    except ModuleNotFoundError:
        return None


BACKDATED = {
    "sha": "0" * 40,
    "authored": "1970-01-01T12:00:00+08:00",
    "committed": "2026-11-03T10:00:00+00:00",
    "trailers": [("In-force", "1947-01-01"),
                 ("In-force-basis", "promulgation-day")],
}


def test_versions_reader_takes_in_force_not_author_date():
    mod = _reader()
    if mod is None or not hasattr(mod, "valid_from"):
        pytest.skip("repo_prov has no versions reader yet (EXP-30234)")
    vf = mod.valid_from(BACKDATED)
    assert vf == "1947-01-01", vf
    assert not str(vf).startswith("1970")
