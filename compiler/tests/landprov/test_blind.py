"""Tests for the path-blind designation reader and the coarse-file reconciliation (F2A landing family).
The reader sees only the file's bytes, never its path or index label."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blind

def lab(s):
    return blind.first_label(s.encode("utf-8"))

def test_cjk_article():
    assert lab("第十六条\u3000民族自治地方的人民代表大会中") == "art:16"
    assert lab("第一百零二条　本法自公布之日起施行。") == "art:102"
    assert lab("第二十条之一　新增") == "art:20-1"

def test_cjk_amending_item():
    assert lab("三、将第十条修改为：“国家保护承包方”") == "pt:3"
    assert lab("十二、删去第五条。") == "pt:12"

def test_latvian():
    assert lab("4. Uzdot nozaru ministrijām iecelt") == "pt:4"
    assert lab("3. pants. Bīstamo iekārtu reģistrācija") == "art:3"
    assert lab("12.1 Pašvaldība nodrošina") == "pt:12.1"
    assert lab("2. Īss projekta satura izklāsts") == "pt:2"

def test_spanish():
    assert lab("Artículo 1º—El objetivo del presente reglamento") == "art:1"
    assert lab("Artículo 56.—En el caso de situaciones") == "art:56"
    assert lab("Artículo 8°- El médico") == "art:8"
    assert lab("ARTÍCULO 12.—Ejecución") == "art:12"
    assert lab("Transitorio I.—A partir de la publicación") == "trans:1"

def test_markdown_and_blank_lines():
    assert lab("\n\n## Artículo 3.—Objeto\ntexto") == "art:3"
    assert lab("**5.** Noteikumi stājas spēkā") == "pt:5"

def test_none():
    assert lab("PRESIDENCIA DE LA REPÚBLICA") is None
    assert lab("全国人民代表大会常务委员会关于批准") is None
    assert lab("") is None
    assert lab("1993. gada 3. februārī Rīgā") is None   # a date, not a designation

def test_compare_classes():
    assert blind.compare("art:16", "art:16") == "exact"
    assert blind.compare("pt:004", "pt:4") == "norm"
    assert blind.compare("pt:4", "art:4") == "norm"
    assert blind.compare("art:5", "art:6") == "other"
    assert blind.compare("art:5", None) == "none"
    assert blind.compare("pre", "art:1") == "nonprov"
    assert blind.compare("text", None) == "nonprov"

def test_inner_count():
    s = "Artículo 1º—Uno.\nArtículo 2º—Dos.\nsigue el texto\nArtículo 3.—Tres."
    assert blind.inner_labels(s.encode()) == ["art:1", "art:2", "art:3"]
    s2 = "第一条　总则\n第二条　适用\n（一）项目"
    assert blind.inner_labels(s2.encode()) == ["art:1", "art:2"]

def test_reconcile_row():
    r = blind.reconcile_file(rows=1, data="Artículo 1º—Uno.\nArtículo 2º—Dos.".encode(), tree_provisions=1)
    assert r["inner"] == 2 and r["cls"] == "coarse"
    r = blind.reconcile_file(rows=1, data="Artículo 1º—Uno.".encode(), tree_provisions=1)
    assert r["cls"] == "one"
    r = blind.reconcile_file(rows=2, data="texto".encode(), tree_provisions=2)
    assert r["cls"] == "rows_without_marks"
    r = blind.reconcile_file(rows=1, data="Artículo 1º—Uno.".encode(), tree_provisions=0)
    assert r["cls"] == "tree_short"

def test_more_forms():
    assert lab("第四十三条国家建立粮食风险基金") == "art:43"
    assert lab("Artículo 12 Nombramiento") == "art:12"
    assert lab("Artículo segundo.—De conformidad") == "art:2"
    assert lab("Article 7") == "art:7"
    assert lab("27. punkts") == "pt:27"
    assert lab("1. pielikums") == "ann:1"
    assert lab("2.tabula") is None          # a table caption is not a provision
    assert lab("3. klases jurists |") is None  # a table row


def test_coarse_kind():
    from blind import coarse_kind
    assert coarse_kind("pt:6", ["pt:6", "pt:1", "pt:2", "pt:3"]) == "nested"
    assert coarse_kind("pt:3", ["pt:3", "pt:4", "pt:5"]) == "swallowed"
    assert coarse_kind("disp-transitorias", ["trans:1", "trans:2"]) == "grouped"
    assert coarse_kind("pre", ["chap:1", "chap:2", "chap:1"]) == "toc"
