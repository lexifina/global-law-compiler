"""Japanese files: 附則 blocks are their own divisions (never inside an article) and a caption line
（…） before an article designation starts that article (verify3 B1.3 i17, captions i66-i79)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_b1 import _one  # noqa: E402

G = "ja-Jpan/1"
MURAYAMA = """# 社会福祉法人の助成に関する条例

(趣旨)
## 第1条
　この条例は、助成に関し必要な事項を定める。
(委任)
## 第5条
　この条例の施行に関し必要な事項は、市長が別に定める。
附則
この条例は、公布の日から施行する。
附則(平成12年9月20日条例第44号)
この条例は、公布の日から施行する。
"""


def _span(b, n):
    s = n["segments"][0]
    return b.blobs and s[1], s[2]


def _txt(b, n):
    A = MURAYAMA.encode("utf-8")
    s = n["segments"][0]
    return A[s[1]:s[2]].decode("utf-8")


def test_suppl_blocks_are_not_inside_the_last_article():
    b, s = _one(G, "l:jp-x", MURAYAMA)
    nodes = b.tables["node"]
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert [n["label_raw"] for n in provs] == ["第1条", "第5条"]
    last = _txt(b, provs[-1])
    assert "附則" not in last and last.startswith("(委任)")
    heads = [n for n in nodes if n["kind"] == "heading" and (n.get("ext") or {}).get("step") == "suppl"]
    assert len(heads) == 2
    assert _txt(b, heads[1]).startswith("附則(平成12年9月20日条例第44号)")
    assert (heads[1]["ext"] or {}).get("label") == "h12-44"
    assert s["provisions"] == 2


def test_caption_starts_the_article_and_title_block_ends_before_it():
    b, _ = _one(G, "l:jp-x", MURAYAMA)
    nodes = b.tables["node"]
    first = [n for n in nodes if n["kind"] == "provision"][0]
    assert _txt(b, first).startswith("(趣旨)\n## 第1条")
    title = [n for n in nodes if (n.get("ext") or {}).get("reading") == "title_block"][0]
    assert "趣旨" not in _txt(b, title)


def test_reference_to_suppl_is_no_break():
    t = "第一条　附則第二条の規定により定める。\n附則第二条の規定は、適用しない。\n"
    b, s = _one(G, "n:jp", t)
    assert s["provisions"] == 1
    assert not [n for n in b.tables["node"] if (n.get("ext") or {}).get("step") == "suppl"]


def test_caption_full_width_without_headings():
    t = "（目的）\n第一条　この法律は、目的とする。\n（定義）\n第二条　定義する。\n附則　抄\n１　施行する。\n"
    b, s = _one(G, "n:jp", t)
    A = t.encode("utf-8")
    provs = [n for n in b.tables["node"] if n["kind"] == "provision"]
    got = [A[n["segments"][0][1]:n["segments"][0][2]].decode() for n in provs]
    assert got[0].startswith("（目的）") and got[1].startswith("（定義）")
    assert "附則" not in got[1] and s["provisions"] == 2
