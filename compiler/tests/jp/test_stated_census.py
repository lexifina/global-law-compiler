"""stated_census: articles and printed ranges counted apart, non-article roles carry no count."""
from jp_git import stated_census as S
from jp_git import labels as L

LAW = "act/1999/001"


def _r(name, stated, prov, gold="x"):
    return {"id": LAW + "/" + name, "stated": stated, "provisions": prov, "readme_label": gold}


def test_groups_split_range_from_article():
    assert S.group_of(LAW + "/art-001.md") == "art"
    assert S.group_of(LAW + "/art-038-to-084.md") == "art_range"
    assert S.group_of(LAW + "/suppl/original.md") == "suppl"


def test_recorded_one_short_on_non_article_is_no_count_now():
    c = S.census([_r("suppl/original.md", 1, 0), _r("title.md", 1, 0), _r("art-001.md", 1, 1),
                  _r("art-038-to-084.md", 1, 1), _r("suppl/h14-65.md", 1, 3)])
    assert c["suppl"]["recorded"] == {"over": 1, "under": 1}
    assert c["suppl"]["current"] == {"no_stated_count": 2}
    assert c["title"]["current"] == {"no_stated_count": 1}
    assert c["art"]["current"] == {"equal": 1} and c["art_range"]["current"] == {"equal": 1}


def test_range_is_one_row_not_offset():
    # a printed range is the publisher's one README row: stated 1, never M-N+1, never +1
    c = S.census([_r("art-038-to-084.md", 1, 1)])
    assert c["art_range"]["current"] == {"equal": 1}
    c = S.census([_r("art-038-to-084.md", 1, 0)])
    assert c["art_range"]["current"] == {"under": 1}


def test_unlisted_article_and_not_emitted():
    c = S.census([_r("art-002.md", None, 1, gold=None), {"id": LAW + "/art-003.md", "stated": 1}])
    assert c == {"art": {"recorded": {"no_stated_count": 1}, "current": {"no_stated_count": 1}}}


def test_range_label_keys_agree():
    # README label, text label and file name name the same run (held source: 1,128/1,128)
    assert L.art_key("第三十八条から第八十四条まで") == "38..84"
    assert L.art_key("第三百六十七条及び第三百六十八条") == "367+368"
    assert L.lead_article("第三十八条から第八十四条まで　削除")[1] == "38..84"
