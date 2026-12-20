"""S11 dependency oracle for a rule using an external definition.

ALRC cross-references motivate the example. A reference alone is not a
semantic dependency; the reader supplies the dependency in this test.
"""
from compiler.ids.keys import pexpr_key


def test_citation_stability_does_not_imply_context_stability():
    initial = {'A': 'See the definition in B.', 'B': 'one', 'C': 'other'}
    def bindings(words):
        return tuple((k, pexpr_key(words[k])) for k in ('A', 'B'))
    before = bindings(initial)
    for changed in (dict(initial), dict(initial, C='new'), dict(initial, B='two')):
        after = bindings(changed)
        assert before[0] == after[0]
        assert (before != after) == (initial['B'] != changed['B'])


def test_number_only_change_preserves_words_not_address():
    # Same heading and clause under two printed labels. Leave the choice of
    # provision identity to the resolver, not the expression hash.
    def digest(s):
        return pexpr_key(s.split('. ', 1)[1])
    old = '§ 113. Entry into force\nOn the specified day.'
    new = old.replace('113', '131')
    assert pexpr_key(old) != pexpr_key(new)
    assert digest(old) == digest(new)
    assert digest(new) != digest(new.replace('day', 'date'))


def test_explicit_reliance_in_one_view():
    from compiler.ids.context import review_pairs
    from compiler.ids.registry import Registry
    ledger = Registry()
    def pair(text):
        return ledger.mint('provision', 'first_seen', 'g1'), pexpr_key(text)
    subject, definition, other = map(pair, ('subject', 'original', 'unrelated'))
    changed = definition[0], pexpr_key('replacement')
    assert review_pairs(ledger, subject, [definition], [subject, definition, other]) == ()
    for observations in ([changed], [], [definition, changed]):
        assert review_pairs(ledger, subject, [definition],
                            [subject, other, *observations]) == (definition,)
    # A later return to the old words is not the union of historical views.
    assert review_pairs(ledger, subject, [definition], [subject, definition]) == ()
