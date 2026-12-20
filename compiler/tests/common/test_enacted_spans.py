import importlib
import pytest

from compiler.frontends.common.enacted_spans import enacted_spans, lead_end


class T:
    def __init__(self):
        self.counts = {}

    def inc(self, k, n=1):
        self.counts[k] = self.counts.get(k, 0) + n


def words(data, sp):
    return b"".join(data[a:b] for _, a, b in sp).decode()


def test_unlabelled_keeps_first_operative_line():
    data = "# 見出し\n\n（目的）\n第一項の文。\n".encode()
    t = T()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), None, t)
    assert words(data, sp) == "第一項の文。\n" and t.counts == {"label_counted": 1}
    data = "Each person shall file a return.\nSecond line.\n".encode()
    assert enacted_spans(data, "t", ("t", 0, len(data)), None)[0][1] == 0


def test_caption_with_trailing_words_is_operative():
    data = "（目的）は定める。\n".encode()
    assert enacted_spans(data, "t", ("t", 0, len(data)), None)[0][1] == 0


def test_label_line_rest_then_body():
    data = "Article 12. Scope\nThis Act applies.\n".encode()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "Article 12")
    assert words(data, sp) == "ScopeThis Act applies.\n"


def test_label_not_located_keeps_whole_extent():
    data = "第一条の二　本文。\n".encode()
    t = T()
    assert enacted_spans(data, "t", ("t", 0, len(data)), "第九条", t) == [("t", 0, len(data))]
    assert t.counts["label_not_located"] == 1


def test_family_markers():
    data = "== Heading ==\n\nOperative text.\n".encode()
    assert lead_end(data, 0, len(data), heading_marks=(b"==",), captions=()) == data.index(b"Operative")
    data = "[Title]\nOperative.\n".encode()
    assert lead_end(data, 0, len(data), heading_marks=(), captions=(("[", "]"),)) == 8


def test_offsets_inside_segment():
    pre = "xxxx\n".encode()
    body = "# H\nText.\n".encode()
    data = pre + body + b"tail"
    sp = enacted_spans(data, "t", ("t", len(pre), len(pre) + len(body)), None)
    assert words(data, sp) == "Text.\n"


def _p5():
    for name in ("compiler.frontends.jp_git.ids_bind", "jp_git.ids_bind"):
        try:
            return importlib.import_module(name)
        except ImportError:
            pass
    pytest.skip("P5 reference (jp_git, in main since f45c452) not importable")


CASES = [
    ("# 見出し\n\n（目的）\n第一項の文。\n", None),
    ("（目的）は定める。\n", None),
    ("第一条　この法律は、定める。\n２　前項。\n", "第一条"),
    ("第一条の二　本文。\n", "第九条"),
    ("Article 3: Text\nMore.\n", "Article 3"),
    ("", None),
    ("# only heading\n", None),
]


@pytest.mark.parametrize("text,label", CASES)
def test_same_as_p5_reference(text, label):
    I = _p5()
    data = text.encode()
    seg = ("t", 0, len(data))
    assert enacted_spans(data, "t", seg, label, T()) == I._enacted_spans(data, "t", seg, label, I.Bound())


def test_label_needs_token_boundary():
    # FLAG-40164: "Article 3" inside "Article 30" is not the printed label
    data = "Article 30. Text\nBody.\n".encode()
    t = T()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "Article 3", t)
    assert sp == [("t", 0, len(data))] and t.counts.get("label_not_located") == 1


def test_label_not_split_by_decimal():
    data = "3.5 per cent applies\n".encode()
    t = T()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "3", t)
    assert t.counts.get("label_not_located") == 1


def test_one_separator_and_dot_digit_kept():
    # FLAG-40165: ".5%" must not lose its dot
    data = "Art. 4 .5% is the rate.\n".encode()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "Art. 4")
    assert words(data, sp).startswith(".5% is the rate.")
    data = "Art. 4.: Text\n".encode()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "Art. 4")
    assert words(data, sp).startswith(": Text")


def test_fullwidth_separator_is_one_unit():
    # FLAG-40166: "\uff1a" is three bytes and is consumed whole
    data = "\u7b2c\u4e00\u6761\uff1a\u672c\u6587\u3002\n".encode()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "\u7b2c\u4e00\u6761")
    w = words(data, sp)
    assert w.startswith("\u672c\u6587") and w.encode("utf-8").decode("utf-8") == w


def test_bytes_separators_still_accepted():
    data = "Article 3: Text\n".encode()
    sp = enacted_spans(data, "t", ("t", 0, len(data)), "Article 3", separators=b" .:\t")
    assert words(data, sp).startswith("Text")


# CJK, kana and hangul have no word spaces: a label may run into the text (glc-f-land-prov, 16 Dec).
from compiler.frontends.common.enacted_spans import _find_label


@pytest.mark.parametrize("line,lab,want", [
    ("\u4e00\u3001\u672c\u6cd5\u6240\u79f0", "\u4e00\u3001", 0),
    ("\u7b2c\u4e09\u6761\u672c\u6cd5", "\u7b2c\u4e09\u6761", 0),
    ("\u7b2c3\u6761\u306e\u898f\u5b9a", "\u7b2c3\u6761", 0),
    ("\uc81c1\uc870\uc774 \ubc95\uc740", "\uc81c1\uc870", 0),
    ("13 a", "1", -1),
    ("3.5 per cent", "3", -1),
    ("\u7b2c3\u6761\u306e2 \u672c\u6cd5", "\u7b2c3\u6761", -1),
    ("\u7b2c\u4e09\u6761\u4e4b\u4e00", "\u7b2c\u4e09\u6761", -1),
    ("\u7b2c\u4e09\u5341\u6761", "\u7b2c\u4e09", -1),
    ("\u7b2c13\u6761", "\u7b2c1", -1),
    ("Article 3a", "Article 3", -1),
    ("\uc81c3\uc870\uc7582 \ubc95", "\uc81c3\uc870", -1),
    ("\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e53\u0e17\u0e27\u0e34 \u0e43\u0e2b\u0e49", "\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e53", -1),
    ("\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e53\u0e43\u0e2b\u0e49", "\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e53", 0),
    ("\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e510", "\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e51", -1),
])
def test_label_boundary_in_scripts_without_spaces(line, lab, want):
    assert _find_label(line, lab) == want


def test_title_brackets_are_quote_openers_flag_40234():
    from compiler.frontends.common.enacted_spans import _find_label
    for left, right in (("\u300a", "\u300b"), ("\u3008", "\u3009")):
        assert _find_label(left + "\u7b2c\u4e09\u6761" + right + "\u4fee\u6539", "\u7b2c\u4e09\u6761") == -1
    assert _find_label("# \u7b2c\u4e09\u6761 \u4fee\u6539", "\u7b2c\u4e09\u6761") == 2
