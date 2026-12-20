"""Interleaved subdivision and section displays in municipal local laws."""
import pytest

from .test_verify3_fdb1c89 import _lay, _owner
from .test_repoact import all_pass, bundle, rec


SRC = ("## Part 2 Protection\nDivision 1 Advisory Committee\n\n## Section 5\n5 Advisory Committee\n\nA.\n\n"
       "## Section 6\n6 Procedure\n\nB.\n\nDivision 2 Control of\nprotected vegetation\n\n"
       "Subdivision 1 Application\n\n## Section 7\n7 Application\n\nC.\n\n"
       "Subdivision 2 Exceptions\n\n## Section 8\n8 Exceptions\n\nD.\n\n"
       "Division 3 Approval\n\n## Section 9\n9 Approval\n\nE.\n\n"
       "## Part 3 Offences\n\n## Section 10\n10 Fines\n\nF.\n")


def test_division_transitions():
    lines, cs = _lay(SRC)
    assert _owner(lines, cs, 'Division 2') == []
    assert _owner(lines, cs, 'Subdivision 2') == []
    assert [c['context'] for c in cs] == [
        ['part:2', 'div:1'], ['part:2', 'div:1'], ['part:2', 'div:2', 'subdiv:1'],
        ['part:2', 'div:2', 'subdiv:2'], ['part:2', 'div:3'], ['part:3']]


def test_individual_displays():
    data = SRC.encode()
    b, _ = bundle([(rec('local'), data)])
    all_pass(b)
    assert [data[s:e].decode() for n in b.rows('node') if n['kind'] == 'heading'
            for _, s, e, _ in n['segments']] == [
        '## Part 2 Protection', 'Division 1 Advisory Committee', 'Division 2 Control of\nprotected vegetation',
        'Subdivision 1 Application', 'Subdivision 2 Exceptions', 'Division 3 Approval', '## Part 3 Offences']


BARE = ("## Part 2 Protection\n\n## Section 18\n18 Register\n\n(1) A.\n\nDivision 5 Effect of approval\n"
        "18A Change of category following development\napproval\n\n(1) If—\n\n(a) A.\n\n"
        "## Part 3 Permits\n\n## Section 19\n19 Permits\n\n(1) B.\n")


def test_missing_section_markup():
    lines, cs = _lay(BARE)
    assert _owner(lines, cs, 'Division 5') == []
    assert _owner(lines, cs, '18A') == [('provision', ['sec:18a'])]
    assert cs[1]['context'] == ['part:2', 'div:5']
    assert cs[2]['context'] == ['part:3']
    b, _ = bundle([(rec('bare'), BARE.encode())])
    all_pass(b)


@pytest.mark.parametrize('ref', [
    'Division 2 of the Act', 'Division 2 Further reading.', 'Division 2 Penalties\n(1) A.',
    'Division 2 Requirements for\nnew cases apply.', 'insert—\n\n“Division 2 Changes',
    'insert “\n\nDivision 2 Changes', 'Subdivision 1 Without parent', 'Division 1-10 candidate means',
])
def test_no_running_reference(ref):
    lines, cs = _lay('## Part 2 Application\n\n## Section 1\n1 Intro\n\nA.\n\n' + ref +
                     '\n\n## Section 2\n2 Nature\n\nB.\n')
    assert len(cs) == 2 and cs[-1]['context'] == ['part:2']
    assert _owner(lines, cs, ref.splitlines()[0]) == [('provision', ['sec:1'])]


@pytest.mark.parametrize('edit', [
    ('18A', '17A'), ('Section 19', 'Section 21'), ('(1) If—', 'For example:'),
    ('Division 5', 'insert—\n\n## Part 2A Insertion\nDivision 5'),
])
def test_no_quoted_insert_or_unconfirmed_number(edit):
    _, cs = _lay(BARE.replace(*edit))
    assert len(cs) == 2


def test_repeated_printed_part():
    # A second Part 2 with a new title: retain the printed number both times.
    data = SRC.replace('Part 3 Offences', 'Part 2 Offences\n\nDivision 1 Overview').encode()
    b, _ = bundle([(rec('part'), data)])
    all_pass(b)
    assert [n['ext']['step'] for n in b.rows('node') if n['kind'] == 'division'][-2:] == ['part:2', 'div:1']
