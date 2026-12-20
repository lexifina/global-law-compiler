"""Planted faults for the non-Latin script adapter: every case must abstain (None) or be
rejected. The count of cases is recorded in frontends/scripts/MEASURE.md."""
import pytest

from scripts import hook as H
from scripts import numerals as N
from scripts import signs as S

# (grammar, line): designation() must return None
PLANTED_LINES = [
    ("ja-Jpan/1", "Статья 1 Настоящий закон"),           # foreign script under Japanese
    ("ja-Jpan/1", "第十十条\u3000この法律は"),               # malformed CJK numeral
    ("ja-Jpan/1", "第十百条\u3000この法律は"),
    ("zh-Hans/1", "第百百条 本法"),
    ("zh-Hans/1", "第二十十条 本法"),
    ("fa-Arab/1", "Article 1 This law"),                  # Latin heading under Persian
    ("ru-Cyrl/1", "согласно статье 3 настоящего"),        # wrapped reference, not a heading
    ("ar-Arab/1", "وفقا للمادة 3 من هذا"),                 # wrapped reference
    ("ko-Kore/1", "제3조에 따라"),                         # wrapped reference
    ("zh-Hans/1", "依照本法第三条规定"),                    # wrapped reference
    ("el-Grek/1", "σύμφωνα με το άρθρο 3"),               # wrapped reference
    ("ja-Jpan/1", "平成十年四月一日"),                      # date line
    ("ru-Cyrl/1", "12.03.2020"),                          # date line
    ("ja-Jpan/1", "- 12 -"),                              # page header
    ("ru-Cyrl/1", "Страница 5 из 10"),                    # page header
    ("ru-Cyrl/1", "1 | 2 | 3"),                           # table row
    (None, "Статья 1"),                                   # no grammar chosen
]


@pytest.mark.parametrize("gid,line", PLANTED_LINES)
def test_planted_line_abstains(gid, line):
    assert H.designation(gid, line) is None


@pytest.mark.parametrize("s", ["十十", "十百", "百百", "二十十", "一千千"])
def test_planted_cjk_numeral_rejected(s):
    assert N.cjk_int(s) is None


def test_planted_mixed_script_sample_has_no_grammar():
    assert H.grammar_for(["ru"], "n:ru", "Статья 1 第一条 Article 1 مادة " * 3) is None
    assert H.grammar_for(["ja"], "n:jp", "Статья 1 Настоящий закон регулирует отношения " * 3) is None


def test_planted_equal_numbers_under_different_parents_do_not_join():
    # FLAG-10175: 'art:1' under chapter 1 and under chapter 2 are not shared siblings
    shared, labelled = S.shared_rate({("a", "chap:1"): ["1"], ("a", "chap:2"): ["1"]})
    assert (shared, labelled) == (0, 2)


def test_planted_count():
    assert len(PLANTED_LINES) + 5 + 2 + 1 >= 14
