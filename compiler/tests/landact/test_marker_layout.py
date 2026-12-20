# -*- coding: utf-8 -*-
"""marker_layout: numbered article lines the engine splitter does not open (too few '#' lines for markdown,
or markers it does not classify) are read as provisions instead of one whole-text node (B1.3 screen, 16 Dec).
Each case mirrors the layout of a held unit flagged by the marker screen on b1r6."""
import pytest

from compiler.tests.landact.test_adapter import bundle, rec, all_pass
from compiler.frontends.common import marker_screen as MS

FM = "---\ntitle: T\nfetched: 2026-12-14T14:51:58Z\n---\n\n"
CASES = {
    # l:br-governador-valadares lei 885/1961, l:br-ouro-preto: '## Art.1º' over a '- text' body
    "br_gv": ("# LEI Nº 885\n\nA Câmara Municipal decreta:\n\n## Art.1º\n\n- Fica o Prefeito autorizado a doar o terreno.\n\n"
              "## Art. 2º\n\n- Revogam-se as disposições em contrário, nos termos do Art. 1º.\n",
              ["art:1", "art:2"]),
    # 2:vn-vbpl-snapshot 131-2003-nd-cp: '## Điều N. text' inline
    "vn_md": ("# NGHỊ ĐỊNH\n\nCHÍNH PHỦ NGHỊ ĐỊNH:\n\n## Điều 1. Nay thành lập thị trấn.\n\n"
              "## Điều 2. Nghị định này có hiệu lực thi hành sau 15 ngày.\n\n## Điều 3. Chủ tịch ủy ban nhân dân tỉnh chịu trách nhiệm thi hành.\n",
              ["art:1", "art:2", "art:3"]),
    # 2:vn-tvpl-archive: plain 'Điều N. caption' lines, no '#'
    "vn_plain": ("QUYẾT ĐỊNH:\n\nĐiều 1. Phạm vi, đối tượng áp dụng\n\nQuyết định này áp dụng.\n\nĐiều 2. Mức phụ cấp\n\n"
                 "Mức phụ cấp là 0,2.\n", ["art:1", "art:2"]),
    # l:ba-banja-luka 28-1317, rs units: '## Члан N.' over a separate body
    "sr": ("# ОДЛУКА\n\n## Члан 1.\n\nОвом одлуком утврђује се накнада.\n\n## Члан 2.\n\nОва одлука ступа на снагу.\n",
           ["art:1", "art:2"]),
    # l:ar-general-acha: '## Artículo 1º:' headings
    "ar": ("# ORDENANZA 49\n\nEL CONCEJO DELIBERANTE SANCIONA:\n\n## Artículo 1º:\n\nApruébase el convenio.\n\n"
           "## Artículo 2º:\n\nComuníquese.\n", ["art:1", "art:2"]),
}


@pytest.mark.parametrize("name", sorted(CASES))
def test_numbered_lines_open_provisions(name):
    text, want = CASES[name]
    data = (FM + text).encode()
    b, [(_, st)] = bundle([(rec("ml_" + name), data)])
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [n["ext"]["path"][0] for n in provs] == want
    spans = [(s[1], s[2], n["kind"]) for n in b.rows("node") for s in (n.get("segments") or [])]
    by = {}
    for f in MS.screen(data, spans):
        by.setdefault(f.node, []).append(f.marker)
    assert not any(MS.collapsed(m) for m in by.values())   # no node holds two numbered articles
    all_pass(b)


def test_citation_at_line_start_and_no_markers():
    data = (FM + "# LEI\n\nArt. 1º Fica criado o fundo previsto no\n"
            "Art. 3 da Lei 10, conforme o regulamento.\n").encode()
    b, [(_, st)] = bundle([(rec("ml_cit"), data)])
    assert st["provisions"] <= 1                         # one article: 'Art. 3 da Lei' is a wrapped citation
    data2 = (FM + "# AVISO\n\nTexto sem artigos numerados.\n\nOutro parágrafo.\n").encode()
    b2, [(_, st2)] = bundle([(rec("ml_none"), data2)])
    assert st2["provisions"] <= 1
    all_pass(b)
    all_pass(b2)
