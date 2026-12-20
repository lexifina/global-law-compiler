# -*- coding: utf-8 -*-
"""Japanese local units (reiki layout): the engine reads no 第N条 designation; reading 'ja' splits articles, keeps
supplementary-provision blocks (附則) as sch:N, reads the bracketed caption before an article as its caption."""
from compiler.tests.landact.test_adapter import bundle, rec, all_pass
from compiler.frontends.landact import shims

FM = "---\ntitle: 例示条例\nfetched: 2026-12-14T14:51:58Z\n---\n\n"
MD = (FM + "○例示町職員の懲戒に関する条例\n平成17年10月１日条例第24号\n例示町職員の懲戒に関する条例\n"
      "（趣旨）\n## 第１条\n　この条例は、地方公務員法第29条第４項の規定に基づき定める。\n"
      "（懲戒の手続）\n## 第２条\n　処分は、書面を交付して行う。\n"
      "## 第２条の２\n　第２条第１項中「書面」とあるのは、電磁的記録を含む。\n"
      "第３条第２項中「書面」とあるのは、記録とする。\n"
      "（委任）\n## 第３条\n　必要な事項は、規則で定める。\n（令4条例28・一部改正）\n"
      "附　則\n（施行期日）\n１　この条例は、平成17年10月１日から施行する。\n"
      "附　則（令和２年３月19日条例第５号）\nこの条例は、令和２年４月１日から施行する。\n").encode()
PLAIN = (FM + "○例示規則\n規則第8号\n目次\n第1章　総則(第1条)\n第2章　雑則(第十条・第十一条)\n附則\n"
         "第1章　総則\n(目的)\n第1条　この規則は、目的を定める。\n第2章　雑則\n(委任)\n第十条　委任する。\n"
         "第十一条　施行する。\n附則(令和6年規則第6号)\nこの規則は、公布の日から施行する。\n").encode()


def _paths(b, kind):
    return [n["ext"]["path"] for n in b.rows("node") if n["kind"] == kind]


def test_ja_numbers():
    assert [shims.ja_int(t) for t in ("12", "１２", "十", "十二", "二十三", "百五", "三〇")] == \
        ["12", "12", "10", "12", "23", "105", "30"]


def test_ja_md_articles_branches_addenda_captions():
    b0, [(_, st0)] = bundle([(rec("ja0"), MD)])
    assert _paths(b0, "provision") == [["art:1"], ["art:2"], ["art:2-2"], ["art:3"]]   # marker_layout
    assert _paths(b0, "annex") == []                     # addenda need the ja reading
    b, [(_, st)] = bundle([(rec("ja", line_shim="ja"), MD)])
    assert _paths(b, "provision") == [["art:1"], ["art:2"], ["art:2-2"], ["art:3"]]
    assert _paths(b, "annex") == [["sch:1"], ["sch:2"]]
    caps = [n for n in b.rows("node") if n["kind"] == "heading" and (n.get("ext") or {}).get("role") == "caption"]
    assert len(caps) == 3                                # （趣旨） （懲戒の手続） （委任）; the amendment note is none
    all_pass(b)


def test_ja_plain_contents_kanji_chapters():
    b, [(_, st)] = bundle([(rec("jap", line_shim="ja"), PLAIN)])
    assert _paths(b, "provision") == [["art:1"], ["art:10"], ["art:11"]]   # contents entries start nothing
    assert _paths(b, "annex") == [["sch:1"]]
    all_pass(b)


def test_ja_cross_reference_lines_are_text():
    f = shims.make("ja", lambda line: None)
    assert f("第3条第2項中「書面」とあるのは") is None
    assert f("第3条から第5条までの規定") is None
    assert f("第3条の規定により") is None
    assert f("第3条　本文")[:2] == ("art", "3")
    assert f("第５条の１２の２")[:2] == ("art", "5-12-2")
    assert f("第2章　雑則")[:2] == ("chap", "2")


def test_ja_index_reading():
    assert shims.index_reading("/nonexistent", ["ja"], None)[0] == "ja"
    assert shims.index_reading("/nonexistent", ["ja"], "pt_md")[0] == "pt_md"
