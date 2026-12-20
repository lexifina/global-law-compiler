"""Nonconsecutive article designations and restarted numbering."""
import pytest

from compiler.tests.landact.test_adapter import bundle, rec, all_pass


def parse(lines, lang=None):
    data = ("# Title\n\n" + "\n\n".join(lines) + "\n").encode()
    b, _ = bundle([(rec("sparse", line_shim=lang), data)])
    all_pass(b)
    return list(b.rows("node"))


def paths(nodes):
    return ["/".join(n["ext"]["path"]) for n in nodes if n["kind"] == "provision"]


@pytest.mark.parametrize("lang,lines,want", [
    ("ko", ["## 제9조(종료)", "제9조(종료) 내용\n제10조 삭 제 <2023.5.18.>", "## 부칙", "이 조례."],
     ["art:9", "art:10"]),
    ("ko", ["## 제1조", "내용", "## 부칙", "## 제2조", "제2조(정의) 내용\n제3조 ~ 제4조 생략",
            "## 제5조", "제5조(시행일) 내용\n제9조 중 변경\n제6조 생략"],
     ["art:1", "sch:1/art:2", "sch:1/art:3-to-4", "sch:1/art:5", "sch:1/art:6"]),
    ("ko", ["## 제1조", "내용", "## 부칙", "## 제1조", "제1조(시행일) 내용\n부 칙 〈2021. 11. 5. 규칙 제914호〉",
            "## 제1조", "제1조(시행일) 내용"], ["art:1", "sch:1/art:1", "sch:2/art:1"]),
    ("ja", ["## 第1条", "本文", "附則", "## 第1条", "本文", "## 第3条", "本文"],
     ["art:1", "sch:1/art:1", "sch:1/art:3"]),
    ("ja", ["## 第1条", "本文", "附則", "## 第2条の2", "本文"], ["art:1", "sch:1/art:2-2"]),
])
def test_sparse(lang, lines, want):
    assert paths(parse(lines, lang)) == want


def test_comparison_not_addendum_articles():
    nodes = parse(["## 제1조", "본문", "## 부칙", "시행일\n신․구조문 대비표\n현  행            개 정 안",
                   "## 제2조", "제2조(정의)             제2조(정의)"], "ko")
    assert paths(nodes) == ["art:1"]
    assert [n["ext"]["reason"] for n in nodes if n["kind"] == "unparsed"] == ["column_interleave"]
