"""pdffam-labels@9 (B1.7 spots #21 and #29 of glc-verify5 at 400b5b8): a three-line running head (page number,
act title, act number) is furniture on every line; Roman-numbered division heads ("ІІІ. Порядок роботи Групи",
Cyrillic look-alike letters) between numbered sections are divisions, not the closing lines of a section."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import adapter
from compiler.frontends.pdffam.labels import roman_head


def _build(pages):
    pm, off = [], 0
    for k, p in enumerate(pages, 1):
        pm.append([k, off, off + len(p.encode())])
        off += len(p.encode())
    return adapter.build("".join(pages).encode(), pm)


def _walk(n, out):
    for c in n.children:
        out.append(c)
        _walk(c, out)
    return out


def _text(lines, b):
    return [b[s:e].decode() for s, e in lines]


def test_three_line_running_head_is_furniture():
    head = "%d | Page\nTHE EXAMPLE AUTHORITIES ACT, 2020.\n(EXAMPLE ACT NO. XXXVI OF 2020)\n"
    pages = []
    for k in range(1, 6):
        pages.append(head % k + "%d.\nTitle %d.---The Authority may keep money in any\ntreasury or bank in such manner\n"
                     "as may be prescribed by the Board and\nfor such purposes as it thinks fit.\n" % (k, k))
    b = "".join(pages).encode()
    root, st = _build(pages)
    furn = [t for n in _walk(root, []) if n.kind == "furniture" for t in _text(n.lines, b)]
    assert sum("ACT NO. XXXVI" in t for t in furn) >= 4
    for n in _walk(root, []):
        if n.kind == "provision":
            assert not any("ACT NO." in t for t in _text(n.lines, b))


def test_roman_head_reads_cyrillic_letters():
    assert roman_head("ІІІ. Порядок роботи Групи") == "III"
    assert roman_head("II. GENERAL PROVISIONS") == "II"
    assert roman_head("Х. Прикінцеві положення") == "X"
    assert roman_head("I. the") is None and roman_head("V. 12") is None and roman_head("IV. Something;") is None


def test_roman_division_heads_between_numbered_sections():
    pages = ["НАКАЗ\nПро затвердження Положення\nІ. Загальні положення\n1. Це Положення визначає порядок.\n"
             "2. Група є дорадчим органом.\nІІ. Утворення Групи\n3. Групу утворює Міністерство.\n"
             "4. До складу Групи входять фахівці.\nІІІ. Порядок роботи Групи\n5. Засідання проводяться щомісяця.\n"
             "6. Рішення приймаються більшістю.\n"]
    b = pages[0].encode()
    root, st = _build(pages)
    divs = [n for n in _walk(root, []) if n.kind == "division"]
    assert [d.label for d in divs] == ["I", "II", "III"] and st.get("roman_heads") == 3
    for n in _walk(root, []):
        if n.kind == "provision":
            assert not any("Порядок роботи" in t for t in _text(n.lines, b))


def test_lone_roman_line_is_not_a_division():
    pages = ["ACT\n1. This Act may be cited.\n2. Definitions apply.\nI. Something happens here\n3. Final.\n"]
    root, st = _build(pages)
    assert not [n for n in _walk(root, []) if n.kind == "division"]
