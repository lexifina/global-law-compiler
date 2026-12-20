"""FLAG-10174: a line after an unread (textless) page does not silently continue the open article.
EN and FR, each with and without a gap; without a gap the carry is unchanged."""
import pytest
A = pytest.importorskip("compiler.frontends.pdffam.adapter")
X = pytest.importorskip("compiler.frontends.pdffam.extract")
from compiler.tests.pdffam.test_extract import make_pdf

EN = [["ACT 5 OF 2020", "Article 3. Scope.", "This Act applies to all persons."],
      ["Short heading", "Text that follows the heading.", "Article 4. Entry into force.", "It applies now."]]
FR = [["LOI 12", "Article 3. Champ.", "La présente loi s'applique."],
      ["Dispositions finales", "Le texte qui suit.", "Article 4. Entrée en vigueur.", "Elle entre en vigueur."]]


def tree(pages):
    x = X.extract(make_pdf(pages))
    root, st = A.build(x["text"], x["page_map"])
    return x["text"], root, st


def flat(n, out=None):
    out = [] if out is None else out
    out.append(n)
    for c in n.children:
        flat(c, out)
    return out


def words(t, n):
    s, e = n.span()
    return t[s:e].decode()


@pytest.mark.parametrize("pages", [EN, FR])
def test_no_gap_carries(pages):
    t, root, st = tree(pages)
    ns = flat(root)
    assert not [n for n in ns if n.kind == "unparsed"]
    prov = [n for n in ns if n.kind == "provision"]
    assert [n.label for n in prov] == ["3.", "4."] or len(prov) == 2
    assert pages[1][0] in words(t, prov[0])


@pytest.mark.parametrize("pages", [EN, FR])
def test_gap_holds_unparsed(pages):
    t, root, st = tree([pages[0], None, pages[1]])
    ns = flat(root)
    prov = [n for n in ns if n.kind == "provision"]
    assert len(prov) == 2
    assert pages[1][0] not in words(t, prov[0])
    up = [n for n in ns if n.kind == "unparsed"]
    assert len(up) == 1 and up[0].ext["reason"] == "after_unread_page"
    assert words(t, up[0]).startswith(pages[1][0]) and pages[1][1] in words(t, up[0])
    assert "Article 4" in words(t, prov[1]) and "Article 4" not in words(t, up[0])


def test_gap_before_heading_unchanged():
    p = [["ACT 5 OF 2020", "Article 3. Scope.", "This Act applies."], None,
         ["Article 4. Entry into force.", "It applies now."]]
    t, root, st = tree(p)
    ns = flat(root)
    assert not [n for n in ns if n.kind == "unparsed"]
    assert len([n for n in ns if n.kind == "provision"]) == 2
