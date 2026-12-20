"""B1 repair tests (verify3 on 305106b): signature blocks, page-headed rule books with reserved
sections, articles inside a division's heading gap, title-file full texts, tax titles. Synthetic texts."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.repo_prov import adapter, ownership   # noqa: E402
from compiler.frontends.repo_prov import ids as keys          # noqa: E402


def _emit(text):
    rec = dict(unit="t:xx", act="a", path="a.md", work="w:t:xx/a", expression="current", holding="t:xx",
               licence="test", retrieved_from="file:a.md")
    one = {}
    tid, st = adapter.emit(one, rec, text.encode(), keys, "dev")
    A = text.encode()
    return st, [(n, A[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in one["node"]]


DOTS = "." * 40
IDAPA = ("# IDAPA 99.01.01 - Rules for Tests\n\nTable of Contents\n\n"
         f"000. Legal Authority. {DOTS} 3\n002. (Reserved) {DOTS} 3\n004. -- 009. (Reserved) {DOTS} 3\n\n"
         "Section 000 Page 3\n\n000. LEGAL AUTHORITY.\nThese rules are made under Section 1.\n\n"
         "001. SCOPE.\nThese rules apply to tests.\n\n002. (RESERVED)\n003. ADMINISTRATIVE APPEALS.\n"
         "An applicant may appeal.\n\nSection 003 Page 4\n\n004. -- 009. (RESERVED)\n\n"
         "010. DEFINITIONS.\n01. Board. The board.\n\nSection 010 Page 5\n\n011. -- 999. (RESERVED)\n")


def test_page_headed_rule_book_counts_sections_not_reserved():
    st, nodes = _emit(IDAPA)
    prov = [n for n, _ in nodes if n["kind"] == "provision" and n["state_printed"] != "reserved"]
    res = [n for n, _ in nodes if n.get("state_printed") == "reserved"]
    assert st["provisions"] == 4 == len(prov)
    assert [n["label_raw"] for n in prov] == ["000.", "001.", "003.", "010."]
    assert st["reserved"] == 3 == len(res)
    assert [n["label_raw"] for n in res] == ["002.", "004. -- 009.", "011. -- 999."]
    assert all("provision_candidate" in n["ext"] for n in prov)
    # contents lines with dotted leaders stay in the preamble, never a section
    pre = [t for n, t in nodes if n["kind"] == "preamble"]
    assert pre and DOTS in pre[0]


BE = ("# Arrete test\n\n### CHAPITRE III. - Des taxes\n\nArt. 182.\nLe texte de l'article 182 est assez long "
      "pour ne pas etre une mention.\n\nArt. 183.\nLe texte de l'article 183.\n\n"
      "### CHAPITRE IV. - (Abroge)\n\nArt. 183quater1. (Voir NOTES.) (Abroge) <AR 1999-05-03/38, art. 14>\n\n"
      "Art. 183quater2. (Voir NOTES.) (Abroge) <AR 1999-05-03/38, art. 14>\n\n"
      "### CHAPITRE V. - Dispositions finales\n\nArt. 184.\nLe present arrete entre en vigueur.\n")


def test_articles_in_division_gap_are_provisions():
    st, nodes = _emit(BE)
    labels = [n.get("label_raw") for n, _ in nodes if n["kind"] == "provision"]
    assert "Art. 183quater1." in labels and "Art. 183quater2." in labels
    gp = [n for n, _ in nodes if n.get("ext", {}).get("path_source") == "division_gap"]
    assert len(gp) == 2 and all(n["ext"]["path"][-1].startswith("art:183quater") for n in gp)
    heads = [t for n, t in nodes if n["kind"] == "heading"]
    assert any(t.startswith("### CHAPITRE IV") and "183quater" not in t for t in heads)
    assert st["provisions"] == len(labels)


def test_signature_block_is_not_a_provision():
    _, nodes = _emit("# Act\n\n## Article 1\n\nText one.\n\n## Article 2\n\nText two.\n")
    assert adapter._kind(["sig"]) == "signature" and adapter._kind(["end-1"]) == "signature"
    assert adapter._kind(["art:1"]) == "provision"


def test_no_minted_provision_key():
    _, nodes = _emit(BE)
    assert not any("provision_key" in n for n, _ in nodes)
    assert all(not str(n.get("provision_key", "")).startswith("p:") for n, _ in nodes)


def test_tax_title_is_emitted_with_flag():
    g = ownership.Guard(["t:xx"])
    assert g(dict(unit="t:xx", path="a", title="Value Added Tax Act"), b"x") == (
        "emit", {"tax_profile_candidate": True, "rule": "tax_title"})
    assert g(dict(unit="t:xx", path="a", title="Marriage Act"), b"x") == ("emit", {})
