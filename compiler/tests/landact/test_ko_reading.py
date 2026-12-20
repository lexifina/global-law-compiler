# -*- coding: utf-8 -*-
"""Korean local units: the index (META line_shim null) holds 제N조 provisions read from '## 제N조(...)' headings
that the shared engine does not classify; the adapter reads them the same way (shim 'ko'), scoped by index_reading."""
import pyarrow as pa
import pyarrow.parquet as pq

from compiler.tests.landact.test_adapter import adapter, bundle, rec, all_pass
from compiler.frontends.landact import shims

KO = ("---\ntitle: 포항시 예시 조례\nfetched: 2026-12-14T14:51:58Z\n---\n\n# 포항시 예시 조례\n\n"
      "[시행 2023. 8. 2.] [경상북도포항시조례 제2091호, 2023. 8. 2., 일부개정]\n\n"
      "## 제1조(목적)\n\n제1조(목적) 이 조례는 목적을 정한다.\n\n"
      "## 제2조(명칭)\n\n제2조(명칭) ① 명칭은 귀비고로 한다.\n② 위치는 포항시로 한다.\n\n"
      "## 제2조의2(위치)\n\n제2조의2(위치) 위치는 제1조에 따른다.\n").encode()


def test_ko_headings_read_as_articles_only_with_the_reading():
    b0, [(_, st0)] = bundle([(rec("ko0"), KO)])
    p0 = [n["ext"]["path"] for n in b0.rows("node") if n["kind"] == "provision"]
    assert p0 == [["art:1"], ["art:2"], ["art:2-2"]], p0     # engine alone: none; marker_layout reads them
    b, [(_, st)] = bundle([(rec("ko", line_shim="ko"), KO)])
    p = [n["ext"]["path"] for n in b.rows("node") if n["kind"] == "provision"]
    assert p == [["art:1"], ["art:2"], ["art:2-2"]], p
    all_pass(b)


def _index(tmp_path, labels):
    pq.write_table(pa.table({"label_raw": labels}), str(tmp_path / "provisions.parquet"))
    return str(tmp_path)


def test_index_reading_scoped(tmp_path):
    d = _index(tmp_path, [None, "제1조", "제2조", "제2조의2", "부칙"])
    k, why = shims.index_reading(d, ["ko"], None)
    assert k == "ko" and "3 of 4" in why
    assert shims.index_reading(d, ["en"], None)[0] is None          # not a Korean unit
    assert shims.index_reading(d, ["ko"], "pt_md")[0] == "pt_md"     # a recorded reading wins
    (tmp_path / "x").mkdir()
    d3 = _index(tmp_path / "x", ["Article 1", "Article 2", "제1조"])
    assert shims.index_reading(d3, ["ko"], None)[0] is None          # labels do not show the reading


KO_ADD = KO + ("\n## 부           칙\n\n이 조례는 공포한 날부터 시행한다.\n\n"
               "## 부칙(조례제2406호,2026.6.29.)\n\n## 제1조(시행일)\n\n이 조례는 공포한 날부터 시행한다.\n\n"
               "## 제2조(경과조치)\n\n종전의 규정에 따른다.\n").encode()


def test_ko_addenda_are_blocks_and_keep_their_articles():
    """L20b ko.py: each '## 부칙' line opens sch:N; its own 제N조 articles are provisions inside the block
    (sch:2/art:1, sch:2/art:2), not provisions of the act's body."""
    b, [(_, st)] = bundle([(rec("koadd", line_shim="ko"), KO_ADD)])
    nodes = b.rows("node")
    p = [n["ext"]["path"] for n in nodes if n["kind"] == "provision"]
    assert p == [["art:1"], ["art:2"], ["art:2-2"], ["sch:2", "art:1"], ["sch:2", "art:2"]], p
    a = [n["ext"]["path"] for n in nodes if n["kind"] == "annex"]
    assert a == [["sch:1"], ["sch:2"]], a
    assert st["annexes"] == 2 and st["provisions"] == 5
    all_pass(b)


def test_ko_addenda_line_is_not_read_without_the_reading():
    b, [(_, st)] = bundle([(rec("koadd0"), KO_ADD)])
    assert not [n for n in b.rows("node") if n["kind"] == "annex"]
