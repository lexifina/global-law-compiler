"""Bound equality comparisons, not wall time, on a same-version replay."""
def test_sibling_detection_scales():
    from compiler.ids.resolver import _rebuild
    class Word(str):
        comparisons = 0
        __hash__ = str.__hash__
        def __eq__(self, other):
            Word.comparisons += 1
            return str.__eq__(self, other)
    n = 256
    def occ(i):
        return dict(node=str(i), address=f'art:{i}', pexpr=Word(str(i)))
    plan, free, todo = _rebuild({str(i):occ(i) for i in range(n)},[occ(i) for i in range(n)])
    assert not free and not todo and len(plan)==n
    assert all(x['outcome']=='kept' for x in plan.values())
    assert Word.comparisons < 32*n
