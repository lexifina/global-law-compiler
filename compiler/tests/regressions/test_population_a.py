"""Population regression controls. Requires the UK holding and its numbered-unit index."""
def _one(act):
    from compiler.frontends.clml import run
    from pathlib import Path
    from unittest import SkipTest
    for base in (run.CORPUS, run.INDEX):
        root = Path(base).absolute()
        if any(d.is_symlink() or (d/'SEALED.md').exists() for d in (*reversed(root.parents), root)):
            raise SkipTest('restricted holding or index')
        if not root.is_dir():
            raise SkipTest('requires mounted UK holding and index')
    b, stats = run.build([act], run.manifest(), run.index_acts(), 'test')
    assert stats[0]['sha_ok']
    return b, stats[0]


def test_p1_table_numbering():
    from glcv.checks import Index, c03_counts
    b, row = _one('uksi/2015/503')
    assert row['stated'] == 10 == row['provisions']
    assert c03_counts(Index(b))['ok']


def test_p1_list_markup():
    _, row = _one('uksi/2008/1599')
    assert row['unparsed'] == 0


def test_p1_numbered_crosswalk():
    from glcv.checks import Index, c08_index
    b, _ = _one('uksi/2012/344')
    assert c08_index(Index(b))['ok']
