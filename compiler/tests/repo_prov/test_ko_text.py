"""The same printed enactment in a text member and in separate members."""
import pytest

from compiler.frontends.repo_prov import embedded as E


MAIN = ("제1장 총칙\n제1조(목적) 본문\n제2조(정의) 내용\n제2조의2 삭제 <2001. 2. 3.>\n"
        "제2장 벌칙\n제3조(벌칙) 내용\n제4조\n")
FIRST = "부칙 <법률 제123호, 1998. 2. 3.>\n이 법은 공포한 날부터 시행한다.\n"
LAST = ("부칙 <법률 제456호, 2000. 12. 9.> (개정법)\n제1조 (시행일) 본문\n제2조부터 제5조까지 생략\n"
        "제6조(다른 법률의 개정) 개정한다.\n제7조제1항 중 본문을 고친다.\n제7조를 다음과 같이 한다.\n"
        "제7조(행정심판) 본문\n제7조 생략")


def split(text, file="text.md", path="text", unit="n:kr", members=None):
    data = text.encode()
    c = dict(file="demo/" + file, path=[path], _members=members or {})
    pieces = E.split_file(data, 0, len(data), "provision", c, unit=unit)
    if pieces:
        assert E._covers(data, 0, len(data), pieces)
    return [(p["kind"], p.get("path"), data[p["s"]:p["e"]].decode()) for p in pieces or []]


def test_numbered_runs_reset_only_in_dated_scope():
    rows = split(MAIN + FIRST + LAST)
    assert [p for k, p, _ in rows if k == "provision"] == [
        ["art:1"], ["art:2"], ["art:2-2"], ["art:3"], ["art:4"], ["buchik:19980203-123"],
        *[["buchik:20001209-456", f"art:{n}"] for n in (1, 2, 6, 7)]]
    assert [t for k, _, t in rows if k == "heading"] == ["제1장 총칙", "제2장 벌칙", LAST.splitlines()[0]]
    assert FIRST.strip() in rows[7][2]
    assert rows[-2][2].endswith("제7조(행정심판) 본문")
    assert rows[-1][2] == "제7조 생략"


def test_insert_not_an_article_of_separate_supplement():
    rows = split(LAST, "buchik-20001209-456.md", "buchik:20001209-456")
    assert [p[-1] for _, p, _ in rows if p] == ["art:1", "art:2", "art:6", "art:7"]
    assert rows[-2][2].endswith("제7조(행정심판) 본문")


@pytest.mark.parametrize("body,options", [
    (MAIN + FIRST + FIRST, {}), (MAIN + FIRST, {"unit": "n:jp"}),
    (MAIN + FIRST, {"members": {"art:1": None}}), (MAIN + FIRST, {"file": "form.md"}),
    (MAIN + "제2조(정의) 다시\n" + FIRST, {}), ("다음과 같이 한다.\n" + MAIN + FIRST, {}),
    (MAIN + "부칙 <법률 제123호>\n" + FIRST, {}), (MAIN + FIRST + "제2조를 삭제한다.\n", {"path": "ann:1"}),
])
def test_ambiguous_host_or_repeated_address(body, options):
    assert not any(p for _, p, _ in split(body, **options))


def test_inserted_series_stays_in_amending_article():
    body = ("부칙 <법률 제123호>\n제1조(시행일) 본문\n제2조(다른 법률의 개정) 개정한다.\n"
            "제3장(제20조의2 내지 제20조의7)을 다음과 같이 신설한다.\n제3장 특례\n"
            "제20조의2 (감면) 본문\n제20조의3 (추징) 본문\n제3조 부터 제5조 까지 생략")
    rows = split(body, "buchik-123.md", "buchik:123")
    assert [p[-1] for _, p, _ in rows if p] == ["art:1", "art:2", "art:3"]
    assert rows[-2][2].endswith("제20조의3 (추징) 본문")


def test_instruction_can_be_the_body_of_an_article():
    body = ("부칙 <법률 제123호>\n제1조(시행일) 본문\n"
            "제2조(다른 법률의 개정) 다음과 같이 개정한다.\n제14조제1항을 삭제한다.\n제3조 생략")
    rows = split(body, "buchik-123.md", "buchik:123")
    assert [p[-1] for _, p, _ in rows if p] == ["art:1", "art:2", "art:3"]
