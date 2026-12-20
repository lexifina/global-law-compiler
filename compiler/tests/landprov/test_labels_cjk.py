"""Printed CJK article numbers in line_label (matrix shared with the scripts cross-test, 24 lines)."""
import pytest

from compiler.frontends.landprov.labels import kan, line_label

LINES = [
    ("第一条 为了规范", "art:1"), ("第十条", "art:10"), ("第二十三条", "art:23"),
    ("第一百零二条", "art:102"), ("第一百一十条", "art:110"), ("第三条之一", "art:3-1"),
    ("第十八条之二十", "art:18-20"), ("第１８２条", "art:182"), ("第182条", "art:182"),
    ("第一〇二条", "art:102"), ("第一千零一条", "art:1001"), ("第两百条", "art:200"),
    ("第一万零五条", "art:10005"), ("第一万二千条", "art:12000"),
    ("第十十条", None), ("第十百条", None), ("第百百条", None), ("第二十十条", None),
    ("第一章 总则", "chap:1"), ("第三节 监督", "div:3"), ("第二编 分则", "part:2"),
    ("第五條 本法", "art:5"), ("第十二章　附则", "chap:12"), ("第条", None),
]


@pytest.mark.parametrize("line,want", LINES)
def test_line_label_matrix(line, want):
    r = line_label(line)
    assert (r[0] if r else None) == want


def test_raw_is_printed_form():
    assert line_label("第１８２条 本法")[1] == "第１８２条"
    assert line_label("第一〇二条")[1] == "第一〇二条"


@pytest.mark.parametrize("s", ["零", "百", "十十", "一十十", "二百百", "千百", "一百零", "一万万", "万"])
def test_kan_rejects(s):
    assert kan(s) is None


def test_kan_values_1_to_9999_round_trip():
    D = "零一二三四五六七八九"
    def render(n):
        out, zero = "", False
        for u, c in ((1000, "千"), (100, "百"), (10, "十"), (1, "")):
            d = n // u % 10
            if d:
                if zero and out:
                    out += "零"
                out += D[d] + c
                zero = False
            elif out:
                zero = True
        return out
    for n in range(1, 10000):
        assert kan(render(n)) == n, (n, render(n))


def test_cjk_article_spacing_and_branch():
    from compiler.frontends.landprov import labels
    assert labels.line_label("第 1 條 本法")[0] == "art:1"
    assert labels.line_label("第２条の２　市長")[0] == "art:2-2"
    assert labels.line_label("第　３　条　x")[0] == "art:3"


def test_point_label():
    from compiler.frontends.landprov import labels
    assert labels.point_label("一、為辦理")[0] == "pt:1"
    assert labels.point_label("十二、其他")[0] == "pt:12"
    assert labels.point_label("本要點") is None
