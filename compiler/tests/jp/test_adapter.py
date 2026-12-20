"""Synthetic cases for the JP file adapter (P5): roles, labels, supplementary origin, annex labels."""
import pytest

from jp_git import adapter as A

ART = "第一条　この法律は、公布の日から施行する。\n\n２　前項の規定は、適用しない。\n".encode()
SUPPL = "# 附　則　（平成一一年八月一三日法律第一二五号）\n\n第一条　この法律は、施行する。\n".encode()
ORIG = "# 附　則\n\nこの法律は、公布の日から施行する。\n".encode()


def test_roles():
    assert A.file_role("act/1898/014/art-001.md") == "art"
    assert A.file_role("act/1898/014/suppl/h11-125.md") == "suppl"
    assert A.file_role("act/1898/014/suppl/original.md") == "suppl"
    assert A.file_role("act/1898/014/appdx/table-1.md") == "annex"
    assert A.file_role("act/1898/014/main-appdx/x.md") == "annex"
    assert A.file_role("act/1898/014/title.md") == "title"


def test_law_of():
    assert A.law_of("act/1898/014/art-001.md") == "act/1898/014"
    assert A.law_of("act/1898/014/suppl/h11-125.md") == "act/1898/014"
    assert A.law_of("act/1898/014/appdx/table-1.md") == "act/1898/014"


def test_article_label():
    root, info = A.parse(ART, "act/1898/014/art-001.md")
    assert info["role"] == "art" and info["label"] == "第一条"


def test_supplementary_carried_origin():
    root, info = A.parse(SUPPL, "act/1898/014/suppl/h11-125.md")
    box = root.ch[0]
    assert box.kind == "carried"
    assert info["origin"] == "supplementary_of_amending_act"
    assert box.ext["carried_from"] == "（平成一一年八月一三日法律第一二五号）"
    assert box.label == "附　則　（平成一一年八月一三日法律第一二五号）"   # printed spacing kept


def test_supplementary_original_origin():
    root, info = A.parse(ORIG, "act/1898/014/suppl/original.md")
    box = root.ch[0]
    assert box.kind == "division" and info["origin"] == "original"
    assert "carried_from" not in box.ext


@pytest.mark.parametrize("head,label", [
    ("別表第一（第二条関係）", "別表第一"),
    ("別表第一の二（第一条の二、第二条の二関係）", "別表第一の二"),
    ("（別表）第一号表（第四十八条関係）", "（別表）第一号表"),
    ("第一号表ノ二（第三条関係）", "第一号表ノ二"),
    ("図一　標準手錠", "図一"),
    ("別表第一〔第２条、第３条関係〕", "別表第一"),
    ("別表第二（一）　支所（第百十八条関係）", "別表第二（一）"),
    ("別表", "別表"),
    ("（別表）", "（別表）"),
    ("付録（第二条関係）", "付録"),
])
def test_annex_label(head, label):
    assert A._annex_label(head) == label


def test_annex_heading_full_kept():
    root, info = A.parse("# 別表第一（第二条関係）\n\n| 一 | 二 |\n".encode(), "act/1898/014/appdx/table-1.md")
    assert info["label"] == "別表第一"
    assert info["heading_full"] == "別表第一（第二条関係）"


def test_unknown_file_kind_is_unparsed():
    root, info = A.parse(b"x\n", "act/1898/014/notes.txt")
    assert info.get("unparsed") == 1
    assert root.ch[0].kind == "unparsed"


def test_article_words_before_paragraph():
    from glcv import checks, keys
    from glcv.bundle import Bundle
    from jp_git.run_bundle import finish
    for data, role in [(ART, 'lead_in'), ('第一条\n\n２　本文。\n'.encode(), None)]:
        out = {}
        A.emit(out, 'act/1898/014/art-001.md', data, keys, 'test', 'current', 'act/1898/014')
        b = finish(Bundle({'key_spec': keys.REF_SPEC}, out, out.pop('_blobs')))
        ix = checks.Index(b)
        p, = [n for n in ix.nodes if n['kind'] == 'provision']
        assert checks.c02_roles(ix)['ok']
        assert p['segments'][0][-1] == role
        assert checks.c03_inside_parent(ix)['ok'] and checks.c03_replay(ix)['ok']
        assert checks.c04_keys_consistent(ix)['ok']


SUPPL_ANNEX = ("# 附　則　（平成一七年一一月七日法律第一一三号）\n\n"
               "（人事院規則への委任）\n\n第十六条　附則第二条から前条までに定めるもののほか、人事院規則で定める。\n\n"
               "附則別表第一\n\n　職務の級の切替表（附則第六条関係）\n\n| 旧級 | 新級 |\n|---|---|\n| １級 | １級 |\n\n"
               "別表第二備考の規定は、附則第三条の場合に準用する。この場合において、読み替えるものとする。\n\n"
               "附則別表第二（附則第七条、第八条関係）\n\nイ　行政職俸給表（一）の適用を受ける職員\n\n"
               "（施行期日）\n\n第十七条　この法律は、公布の日から施行する。\n").encode()


def test_supplementary_annex_split():
    root, info = A.parse(SUPPL_ANNEX, "act/1950/095/suppl/h17-113.md")
    box = root.ch[0]
    kinds = [(c.kind, c.label) for c in box.ch]
    assert ("annex", "附則別表第一") in kinds and ("annex", "附則別表第二") in kinds
    provs = [c for c in box.ch if c.kind == "provision"]
    assert [p.label for p in provs] == ["第十六条", "第十七条"]
    a1 = next(c for c in box.ch if c.label == "附則別表第一")
    assert a1.ch[0].kind == "heading" and any(c.kind == "table" for c in A._walk(a1))
    # the sentence starting 別表第二備考 is text inside the first annex, not a heading
    assert sum(1 for c in box.ch if c.kind == "annex") == 2
    p16 = provs[0]
    assert p16.e < a1.s
    a2 = next(c for c in box.ch if c.label == "附則別表第二")
    assert a2.ext["heading_full"] == "附則別表第二（附則第七条、第八条関係）"
    assert provs[1].s > a2.e
    assert box.ch[-2].kind == "heading" and box.ch[-2].ext == {"caption": True}   # caption back at the top


def test_cell_column_kept_with_blank_cell():
    data = "別表第一\n\n|  | 甲 | 乙 |\n|---|---|---|\n| 一 |  | 丙 |\n".encode()
    root, info = A.parse(data, "act/1898/014/appdx/table-1.md")
    rows = [n for n in A._walk(root) if n.kind == "row"]
    assert [c.ext["col"] for c in rows[0].ch] == [2, 3]
    assert [c.ext["col"] for c in rows[1].ch] == [1, 3]
