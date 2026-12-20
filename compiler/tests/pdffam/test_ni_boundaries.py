"""FLAG-60149: short statutory rules, nisr/2026/150 and 156 layouts."""
from compiler.frontends.pdffam.adapter import build


RULE = """STATUTORY RULES OF NORTHERN IRELAND
2026 No. 150
The Department makes the following Order:
Citation and commencement
1. This Order may be cited as the Example Order.
Amendment to the Example Order
2. The Annex shall be amended in accordance with the Schedule.
Sealed with the Official Seal of the Department.
SCHEDULE
Article 2
Amendment of the Annex
1.—(1) The following words are inserted.
EXPLANATORY NOTE
(This note is not part of the Order)
Article 1 introduces the change.
Article 2 amends the rules.
"""


def layout(text):
    data = text.encode()
    root, _ = build(data, [(1, 0, len(data))])
    return [(c.kind, c.label, data[slice(*c.span())].decode()) for c in root.children]


def test_schedule_reference_and_explanations():
    rows = layout(RULE)
    assert [l for k, l, s in rows if k == "provision"] == ["1.", "2."]
    assert [k for k, l, s in rows if s.startswith("Amendment to")] == ["heading"]
    assert [k for k, l, s in rows if s.startswith("Sealed")] == ["signature"]
    assert [k for k, l, s in rows if "Article 2\n" in s] == ["annex"]
    assert [k for k, l, s in rows if "Article 1 introduces" in s] == ["note"]


def test_regulation_reference_in_note():
    text = RULE.split("1. This")[0].replace("Order", "Regulations") + """1.—(1) These Regulations may be cited as the Example Regulations.
Revocation
2. The other Regulations are revoked.
Sealed with the Official Seal of the Department.
EXPLANATORY NOTE
(This note is not part of the Regulations)
Regulation 2 revokes the other Regulations."""
    rows = layout(text)
    assert [l for k, l, s in rows if k == "provision"] == ["1.", "2."]
    assert rows[-1][0] == "note"


def test_unconfirmed_schedule_is_not_rewritten():
    for s in (RULE.replace("Article 2\n", "Article 9\n"), RULE.replace("2. The", "4. The"),
              RULE.replace("NORTHERN IRELAND", "OTHER"), RULE.replace("not part", "part")):
        assert not any(k == "note" and "Article 1 introduces" in t for k, l, t in layout(s))


def test_page_end_references_outside_enacted_words():
    from compiler.frontends.pdffam.adapter import enacted_spans
    ref = '(a) Formerly the Department of Example\n(b) S.R. 2016 No. 97\n'
    for continuation in ('', 'and its Appendix.\n'):
        for called in (False, True):
            t = RULE.replace('Department makes', 'Department(a) makes' if called else 'Department makes')
            t = t.replace('Annex shall', 'Annex(b) shall').replace('Sealed', ref + continuation + 'Sealed').encode()
            end = t.index(ref.encode()) + len(ref)
            root, _ = build(t, [(1, 0, end), (2, end, len(t))])
            p = next(n for n in root.children if n.label == '2.')
            words = b''.join(t[a:b] for _, a, b in enacted_spans(p, t, 'x'))
            assert (b'Formerly' not in words) == called
            if continuation:
                assert b'Appendix' in words
            if called:
                assert any(n.kind == 'editorial' and n.span() == (end - len(ref), end - 1)
                           for n in p.children + root.children)
