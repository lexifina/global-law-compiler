"""Vietnamese designations (B1.3, verify5 .3): 'Điều N.' articles, 'Chương' / 'Mục' / 'Phần' structure and
'Phụ lục' annexes are boundaries; in-text references ('Điều 4 như sau:', 'Điều 9 Nghị định này;',
'Điều này thì', 'Chương II của Luật') are not. Synthetic text shaped like held Công báo acts, plus the held
files themselves when the stage copy is present."""
import os
import re

import pytest

from compiler.tests.gazette.test_adapter import bundle, rec, all_pass, adapter   # noqa: F401
from compiler.frontends.gazette.desig import classify_line, starts_heading

VN = ("---\ntitle: Luật sửa đổi, bổ sung một số điều của Luật Quản lý thuế\nkind: law\nlanguage: vi\n---\n"
      "# LUẬT SỬA ĐỔI, BỔ SUNG MỘT SỐ ĐIỀU CỦA LUẬT QUẢN LÝ THUẾ\n\n"
      "Căn cứ Hiến pháp nước Cộng hòa xã hội chủ nghĩa Việt Nam;\n\n"
      "## Điều 1.\n\nSửa đổi, bổ sung một số điều của Luật Quản lý thuế:\n\n"
      "1. Điều 4 được sửa đổi, bổ sung như sau:\n"
      "Điều 4 như sau:\n"
      "Điều 9 Nghị định này;\n"
      "Trường hợp quy định tại Điều này thì áp dụng.\n"
      "biện pháp quy định tại Mục 4 Chương X của Luật này;\n\n"
      "## Điều 2.\n\nLuật này có hiệu lực thi hành từ ngày 01 tháng 7 năm 2013.\n").encode()

VN_CH = ("---\ntitle: Nghị định quy định chi tiết\nkind: decree\nlanguage: vi\n---\n# NGHỊ ĐỊNH\n\n"
         "Chương I\n\nQUY ĐỊNH CHUNG\n\nMục 1\n\nPHẠM VI\n\n"
         "Điều 1. Phạm vi điều chỉnh\n\nNghị định này quy định chi tiết.\n\n"
         "Điều 2. Đối tượng áp dụng\n\nCơ quan, tổ chức.\n\n"
         "Chương II\n\nTỔ CHỨC THỰC HIỆN\n\n"
         "Điều 3. Hiệu lực thi hành\n\nNghị định này có hiệu lực theo Điều 2 của Nghị định này.\n").encode()


@pytest.mark.parametrize("line,want", [
    ("## Điều 1.", True), ("Điều 2. Hiệu lực", True), ("## Điều 5 Hiệu lực", True), ("Chương II", True),
    ("CHƯƠNG I QUY ĐỊNH CHUNG", True), ("Mục 1", True), ("Phụ lục I", True),
    ("Điều 4 như sau:", False), ("Điều 9 Nghị định này;", False), ("Chương II của Luật", False),
    ("Mục 1.1 abc", False), ("Phụ lục I ban hành kèm", False)])
def test_vn_heading_lines(line, want):
    c = classify_line(line)
    assert c is not None
    assert bool(starts_heading(line, c)) is want


@pytest.mark.parametrize("line", ["Điều này thì", "PHẦN VĂN BẢN", "MỤC LỤC"])
def test_vn_not_designations(line):
    assert classify_line(line) is None


def test_vn_articles_split_and_references_stay():
    b, [(tid, st)] = bundle([(rec("vn1", unit="2:vn-congbao-acts"), VN)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [p["ext"]["path"] for p in prov] == [["art:1"], ["art:2"]]
    assert st["provisions"] == 2 and not st["whole_text"]
    all_pass(b)


def test_vn_chapters_and_sections_are_context():
    b, [(tid, st)] = bundle([(rec("vn2", unit="2:vn-congbao-secondary"), VN_CH)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [p["ext"]["path"][-1] for p in prov] == ["art:1", "art:2", "art:3"]
    assert st["provisions"] == 3 and st["divisions"] >= 2
    all_pass(b)


def test_other_languages_unchanged():
    c = classify_line("Article 5. Objet")
    assert c[0] == "art" and starts_heading("Article 5. Objet", c)


HELD = "stage/src/data/lint/nat2/corpora/"


@pytest.mark.parametrize("rel,unit", [
    ("vietnam-congbao-acts-law/acts/luat/2012/21-2012-qh13.md", "2:vn-congbao-acts"),
    ("vietnam-congbao-secondary-law/acts/nghi-dinh/2014/121-2014-nd-cp.md", "2:vn-congbao-secondary")])
def test_vn_held_files_not_collapsed(rel, unit):
    p = os.path.join(os.environ.get("GLC_GAZETTE_ROOT", "."), HELD, rel)
    if not os.path.exists(p):
        pytest.skip("held stage copy absent")
    data = open(p, "rb").read()
    want = len(re.findall(r"(?m)^#*\s*Điều \d+[a-zđ]?\.", data.decode()))
    b, [(tid, st)] = bundle([(rec(os.path.basename(rel)[:-3], unit=unit, path=rel), data)])
    assert want >= 2 and st["provisions"] >= want
    all_pass(b)


VN_ANN = ("---\ntitle: Thông tư quy định mẫu văn bản\nkind: circular\nlanguage: vi\n---\n# THÔNG TƯ\n\n"
          "## Điều 1. Phạm vi điều chỉnh\n\nThông tư này quy định mẫu văn bản theo mẫu phiếu trong\n"
          "Phụ lục II.\n\n## Điều 2. Hiệu lực thi hành\n\nThông tư này có hiệu lực.\n\nBỘ TRƯỞNG\n\n"
          "Phụ lục\nMẪU VĂN BẢN\n\nMẫu số 01\n\nQUYẾT ĐỊNH\n\n## Điều 1. Phê duyệt đề án ........\n\n"
          "## Điều 2. Quyết định này có hiệu lực kể từ ngày ký.\n").encode()


def test_vn_plain_annex_head_keeps_forms_inside():
    """A plain 'Phụ lục' line after a blank line opens the annex; the sample decision in the form
    ('## Điều 1.' again) stays in the annex; 'trong\\nPhụ lục II.' (a wrapped reference) does not open one."""
    b, [(tid, st)] = bundle([(rec("vn3", unit="2:vn-congbao-secondary"), VN_ANN)])
    nodes = b.rows("node")
    prov = [n["ext"]["path"] for n in nodes if n["kind"] == "provision"]
    assert prov == [["art:1"], ["art:2"]]
    assert st["annexes"] == 1
    all_pass(b)


def test_continued_issue_annex_heads_open_annexes():
    # a continued issue that holds annexes only: each plain annex head after a blank line opens an annex and
    # the sample-form articles inside stay in the annex (no provisions are made of them)
    from compiler.frontends.gazette.split import split_text
    lines = ["(Tiếp theo Công báo số 999 + 1000)", "", "Phụ lục III", "MẪU VĂN BẢN", "", "## Điều 1. Mẫu",
             "nội dung", "## Điều 2. Mẫu", "nội dung", "## Điều 3. Mẫu", "", "Phụ lục 1", "nội dung"]
    r = split_text(lines, md_only=True)
    assert r is not None
    heads = [c["path"][0].split(":")[0] for c in r]
    assert "art" not in heads and heads.count("ann") == 2
