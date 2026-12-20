import pytest
extract = pytest.importorskip('compiler.frontends.pl_prov.effects').extract


def test_repeal_range():
    e, = extract('uchyla się art. 4–6.')['effects']
    assert e['action'] == 'repeal'
    assert all(n in str(e['targets']) for n in ('4', '6'))


def test_renumber_subject():
    e, = extract('art. 4 otrzymuje oznaczenie art. 6.')['effects']
    assert e['action'] == 'renumber'
    assert e['targets'][0] == [('art.', '4')]


def test_instruction_inside_replacement():
    e, = extract('art. 3 otrzymuje brzmienie: „Art. 3. uchyla się art. 5.”')['effects']
    assert e['action'] == 'substitute' and e['targets'] == [[('art.', '3')]]
