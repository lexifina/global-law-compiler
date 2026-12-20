"""Terminal notes and exhibits must remain distinguishable from other text."""
import pytest


@pytest.mark.parametrize('source,marker,kind', [
    pytest.param('# Sec. 744-906. - Signs.\n\nA. Permits.\n\n1. Permit required.\n\n'
                 '(G.O. 10, 2019, § 1)\n', '(G.O.', 'note', id='FLAG-10261',
                 marks=pytest.mark.xfail(reason='FLAG-10261', raises=AssertionError)),
    pytest.param('# Ordinance\n\nSECTION 1. Purpose.\n\nSee Exhibit A.\n\n'
                 'SECTION 2. Effective date.\n\nEffective now.\n\n'
                 'INTRODUCED AND READ by the Council today.\n\n'
                 'Exhibit A: Parcel plan\n\nLot boundary.\n',
                 'Exhibit A:', 'annex', id='FLAG-10262',
                 marks=pytest.mark.xfail(reason='FLAG-10262', raises=AssertionError)),
])
def test_terminal_owner(source, marker, kind):
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repoact.adapter')
    lines, _, _, _, chunks, _ = adapter.layout(source, None)
    for i, line in enumerate(lines):
        if line.startswith(marker):
            expected = kind
        elif line.startswith(('See Exhibit', '1. Permit')):
            expected = 'provision'
        else:
            continue
        got = [adapter._kind(c['path']) for c in chunks
                if c['a'] <= i < c['b']]
        if expected == 'provision' and got != [expected]:
            pytest.fail('body control changed')
        assert got == [expected]
    if sum(line.startswith(marker) for line in lines) != 1:
        pytest.fail('missing or duplicate marker')
