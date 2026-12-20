"""Numbered bylaw rubrics, decimal echoes, and material inside schedules."""
from .test_shared_boundaries import _nodes


def read(text, unit='l:nz-wellington'):
    rows, _ = _nodes(text, unit=unit, lang='en', path='acts/bylaw/test.md')
    return [(n, '\n'.join(text.encode()[a:b].decode() for _, a, b, _ in n['segments']))
            for n, _ in rows]


def only(rows, kind):
    return [s for n, s in rows if n['kind'] == kind]


PARK = ('## 1. Bylaw administration\n## Paragraph 1.1\n1.1 This applies.\n'
        '## 2. Definitions\nPlace means a public place.\n## 3. Activities\nNo person shall:\n'
        '## Paragraph 3.1\n3.1 Enter.\n')
NAV = ('## 1. Preliminary provisions\n## Paragraph 1.1\n1.1 Title\nThis applies.\n'
       '(Explanation: See the\nformer bylaws.)\n## 2. General\n'
       '## Paragraph 2.1\n2.1 Conduct of\nvessels\n## Paragraph 2.1.1\n2.1.1 No person may enter.\n')


def test_numbered_display_chapeau_and_definitions():
    r = read(PARK)
    assert only(r, 'heading') == ['## 1. Bylaw administration', '## 2. Definitions', '## 3. Activities']
    assert only(r, 'paragraph') == ['Place means a public place.', 'No person shall:']
    assert [n['label_raw'] for n, s in r if n['kind'] == 'heading'] == ['1.', '2.', '3.']
    assert only(r, 'provision')[0].endswith('This applies.')


def test_interleaved_margin_continues_after_gap():
    r = read(PARK.rstrip().rsplit('3.1 Enter.', 1)[0] + '3.1 Carry café'.ljust(68) +
             'Food and\n     over the\n' + ' '*68 + 'drink\n     bridge.\n'
             '## Paragraph 3.2\n3.2 Return.')
    assert only(r, 'heading')[-1] == 'Food and\ndrink'
    p = only(r, 'provision')[1]
    assert 'café' in p and 'drink' not in p and p.endswith('bridge.')


def test_repeat_address_is_not_a_repeat_echo():
    r = read(PARK + '## Paragraph 3.1\n3.1 Leave.')
    twins = [n for n, _ in r if n.get('label_raw') == 'Paragraph 3.1']
    assert len(twins) == 2 and all(n['ext']['identity_pending'] == 'address_collision' for n in twins)


def test_caption_note_and_bare_successor():
    r = read(NAV + '\n2.1.2 No person may leave.\n## Paragraph 2.2\n2.2 Application\nPart C of Schedule 3.')
    assert only(r, 'note') == ['(Explanation: See the\nformer bylaws.)']
    assert 'Conduct of\nvessels' in only(r, 'heading')
    assert only(r, 'provision')[-2] == '2.1.2 No person may leave.'
    assert only(r, 'provision')[-1].endswith('Part C of Schedule 3.')
    assert [n['ext']['path'] for n, s in r if n.get('label_raw') == '2.1.2'] == [['par:2.1.2']]


def test_reference_not_a_successor_and_other_editions():
    t = NAV + '2.1.2 of this Part; and\n2.1.5 Subject to the above.'
    for unit in ['l:nz-wellington', 'l:nz-other']:
        r = read(t, unit)
        assert only(r, 'provision')[-1].endswith('2.1.2 of this Part; and\n2.1.5 Subject to the above.')
        if unit != 'l:nz-wellington':
            assert 'Conduct of\nvessels' not in only(r, 'heading')


def test_schedule_parts_and_subheadings():
    r = read(NAV + '## Schedule 3 – Restricted use areas including access\nlanes and reserved areas\n'
             'Part A – Lanes\n\nWest Bay,\nHarbour\nAll that area of water.\n'
             'Part B – Reserved areas\n\nThe following areas may be used.')
    assert only(r, 'annex') == ['## Schedule 3 – Restricted use areas including access\nlanes and reserved areas']
    assert only(r, 'heading')[-3:] == ['Part A – Lanes', 'West Bay,\nHarbour', 'Part B – Reserved areas']
    assert only(r, 'paragraph')[-1] == 'The following areas may be used.'


def test_schedule_notes_checklist_and_table():
    r = read(NAV + '## Schedule 4 – Hot work permit\nHOT WORK PERMIT\nConditions:\n1. Clean.\n'
             '2. Inspect.\n\n* File copy.\nSignature:\n## Schedule 5 – Tracks\nPart A - Tracks\n'
             'Note: See table.\n\nSTATIONS\n“A” 42 10.\n')
    assert only(r, 'note')[-2:] == ['* File copy.', 'Note: See table.']
    assert '1. Clean.' in only(r, 'paragraph') and '2. Inspect.' in only(r, 'paragraph')
    assert only(r, 'heading')[-1] == 'STATIONS'


def test_legacy_opening_requires_matching_line_and_count():
    from compiler.frontends.repoact.run import index_row
    st = dict(provisions=2, bylaw_opening=14)
    def explanation(line=14, n=3):
        rows = [dict(path=['pre'], line_start=line), {}, {}]
        return index_row('l:nz-wellington', 'a', 'w', n, st, legacy=rows).get('explanation')
    assert explanation() and not explanation(15) and not explanation(n=4)


def test_schedule_display_not_a_second_copy_of_its_body():
    from compiler.frontends.repoact.census import physical
    text = NAV + '## Schedule 6 – Narrow Channel\nThe western boundary\n(a) West.\n(b) North.'
    r = read(text)
    assert not physical([n for n, _ in r], r[0][0]['segments'][0][0], text.encode())
    assert only(r, 'annex') == ['## Schedule 6 – Narrow Channel']
    assert only(r, 'paragraph')[-2:] == ['(a) West.', '(b) North.']


def test_parenthesized_subclauses_and_return_to_outer_column():
    r = read(PARK + '      (1)    Enter the\n             reserve;\n      (2)    Stay.\n      Except at night.')
    assert only(r, 'paragraph')[-2:] == ['(1)    Enter the\n             reserve;', '(2)    Stay.']
    assert only(r, 'provision')[-1].endswith('Except at night.')
    r = read(NAV + '     (a)   a vessel;\n     (b)   or either:\n           (i)    first\n           (ii)   second.')
    assert only(r, 'paragraph')[-2:] == ['(a)   a vessel;', '(b)   or either:']
    assert only(r, 'subparagraph') == ['(i)    first', '(ii)   second.']
