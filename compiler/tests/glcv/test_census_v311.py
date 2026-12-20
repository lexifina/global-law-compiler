"""census-v3.11 (ACC4): the four ruled false alarms are listed, not routed, and only in their narrow form."""
import pytest

from compiler.tests.glcv import census_v3 as C


@pytest.fixture(autouse=True)
def _all_rulings():
    saved = set(C.RULINGS)
    C.RULINGS.clear()
    C.RULINGS.update("abcd")       # the held rulings b, c, d are tested in their narrow form too
    yield
    C.RULINGS.clear()
    C.RULINGS.update(saved)


def _tree(src: bytes, child_ext=None, child_end_extra=b""):
    a = src.index(b"Art. 2.")
    c = src.index(b"Art. 5.")
    ce = src.index(b"\nArt. 3.") + 1
    b = ce
    rows = [
        {"tree_id": "t", "node_key": "r", "kind": "act", "segments": [["S", 0, len(src)]], "ext": {}},
        {"tree_id": "t", "node_key": "a", "parent_key": "r", "kind": "provision", "label_raw": "Art. 2",
         "label_source": "text", "segments": [["S", a, ce]], "ext": {}},
        {"tree_id": "t", "node_key": "c", "parent_key": "a", "kind": "provision", "label_raw": "Art. 5",
         "label_source": "text", "segments": [["S", c, ce]], "ext": child_ext or {}},
        {"tree_id": "t", "node_key": "b", "parent_key": "r", "kind": "provision", "label_raw": "Art. 3",
         "label_source": "text", "segments": [["S", b, len(src)]], "ext": {}},
    ]
    return rows, (lambda sha: src if sha == "S" else None)


SRC = ("Art. 2. L'article 5 de la loi est remplacé par ce qui suit : «\n"
       "Art. 5. Le ministre fixe les règles de la procédure.».\n"
       "Art. 3. Le présent arrêté entre en vigueur le jour de sa publication.\n").encode()
SRC_TAIL = ("Art. 2. L'article 5 de la loi est remplacé par ce qui suit : «\n"
            "Art. 5. Le ministre fixe les règles de la procédure.» Le ministre fixe aussi les délais.\n"
            "Art. 3. Le présent arrêté entre en vigueur le jour de sa publication.\n").encode()
QUOTED = {"scope": ["art:2", "quote:_1"]}


def _classes(rows, blob):
    _doc, leads = C.check_tree(rows, blob)
    return {l[0] for l in leads}


def test_quote_held_by_quoted_children_is_listed():
    cls = _classes(*_tree(SRC, QUOTED))
    assert "quote_unclosed_held" in cls and "quote_unclosed" not in cls
    assert not C.gating("quote_unclosed_held")


def test_quote_without_quoted_role_still_routes():
    assert "quote_unclosed" in _classes(*_tree(SRC, {}))


def test_unquoted_text_after_the_close_still_routes():
    assert "quote_unclosed" in _classes(*_tree(SRC_TAIL, QUOTED))


def test_table_blocks():
    flat = "Art. 2. Les crédits sont modifiés comme suit :\n\nCE\n\nCO\n\n+ 45\n\n+ 45\n\n45\n\n45\n\nDO 17 12\n\nSuite du texte de l'article qui continue.\n"
    tl = C.table_lines(flat.encode())
    b = flat.encode()
    assert b.index(b"+ 45") in tl and b.index(b"CE") in tl
    assert b.index(b"Suite du texte") not in tl and 0 not in tl
    piped = "Texte.\n\n|\n\n4144\n\n|\n\nGVK en GOK\n\n|\n"
    assert piped.encode().index(b"4144") in C.table_lines(piped.encode())
    page = "Le texte continue ici sans table aucune.\n\n12\n\nMONITEUR BELGE\n\nEt le texte reprend ensuite normalement.\n"
    assert not C.table_lines(page.encode())


def test_signer_initials():
    assert C.signer_initial_line("C. DUPONT", "Le Ministre de la Justice,")
    assert C.signer_initial_line("L. VAN DEN BOSSCHE.", None)
    assert C.signer_initial_line("L. ONKELINX; M. LEBRUN; E. DI RUPO", None)
    assert not C.signer_initial_line("V. DISPOSITIONS FINALES", "Le présent arrêté entre en vigueur le 1er janvier 2000.")
    assert not C.signer_initial_line("II. BUREAU", None)
    assert not C.signer_initial_line("C. DUPONT", "Art. 5. Le ministre fixe les règles.")
    assert not C.signer_initial_line("L. MICHEL. Pour la consultation du tableau, voir image", None)


def test_publisher_index_needs_the_index():
    root = {"ext": {"act": "code/x", "file": "code/x/art-001.md"}}
    node = {"label_raw": "Art. 1", "label_source": "publisher_markup", "ext": {"label_from": "readme"}}
    saved = list(C.PUBINDEX)
    C.PUBINDEX.clear()
    try:
        assert not C.publisher_index_label(root, node, b"text")      # no held index given: never exempt
    finally:
        C.PUBINDEX.extend(saved)
    node2 = dict(node, label_source="text")
    assert not C.publisher_index_label(root, node2, b"text")


SRC_HOST_KEEPS = ("Art. 2. Les articles 21bis et 21ter sont insérés comme suit : \u00ab\n"
                  "Art. 21bis. Il est émis un timbre.\n"
                  "Art. 5. Il est émis un feuillet.\u00bb.\n"
                  "Art. 3. Le présent arrêté entre en vigueur le jour de sa publication.\n").encode()


def test_quoted_text_kept_in_the_host_still_routes():
    rows, blob = _tree(SRC_HOST_KEEPS, QUOTED)
    assert "quote_unclosed" in _classes(rows, blob)


def test_vertical_watermark_is_no_table():
    wm = "Art. 4. Revogam-se as disposições em contrário.\n\nD\noc\n\num\nen\n\nto\na\n\nss\nin\n\n10\n33\n\n10\n75\n\n52\n59\n\nB\n64\n"
    assert not C.table_lines(wm.encode())
    frag = "Texte.\n\noc\n\num\n\nen\n\n12\n\nto\n\n13\n\nss\n\nin\n"
    assert not C.table_lines(frag.encode())


def test_article_after_closing_quote_without_space():
    assert C._INLINE.search("si cette embauche intervient avant le 31 mars 2023 \u00bb Art.4. L'article 10, \u00a7 1er")


def test_inline_article_on_a_one_line_provision():
    src = ("Art. 3. A l'article 7, les mots « trente » sont remplacés par « quarante » Art.4. L'article 10 est abrogé.\n"
           "Art. 5. Le présent arrêté entre en vigueur le jour de sa publication.\n").encode()
    e = src.index(b"\n") + 1
    rows = [{"tree_id": "t", "node_key": "r", "kind": "act", "segments": [["S", 0, len(src)]], "ext": {}},
            {"tree_id": "t", "node_key": "a", "parent_key": "r", "kind": "provision", "label_raw": "Art. 3",
             "label_source": "text", "segments": [["S", 0, e]], "ext": {}},
            {"tree_id": "t", "node_key": "b", "parent_key": "r", "kind": "provision", "label_raw": "Art. 5",
             "label_source": "text", "segments": [["S", e, len(src)]], "ext": {}}]
    assert "designation_inline" in _classes(rows, lambda sha: src if sha == "S" else None)


def test_default_enables_only_ruling_a():
    C.RULINGS.clear()
    C.RULINGS.add("a")
    cls = _classes(*_tree(SRC, QUOTED))
    assert "quote_unclosed" in cls and "quote_unclosed_held" not in cls
