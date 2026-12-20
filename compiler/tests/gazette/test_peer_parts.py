"""Register parts may restart instruction numbering and introduce replacement titles."""
from compiler.tests.gazette.test_absorption import LEAD, PART, AUTH, FILED, rows
from compiler.tests.gazette.test_printed_addresses import labels
from compiler.frontends.gazette.adapter import layout


def test_joint_document():
    first = (PART + AUTH + '2. Section 21.1 is revised to read as follows:\n\n'
             '**§ 21.1**\n\n**Scope.**\n\n(a) Contents.\n\n')
    text = LEAD + first + first.replace('21', '32') + FILED
    out = rows(text)
    for part in ('21', '32'):
        assert ('provision', f'2. Section {part}.1 is revised to read as follows:') in out
        assert ('quote', f'§ {part}.1') in labels(text)
    owners = [c.get('quoted_by') for c in layout(text)[3] if c.get('quoted_by')]
    assert owners == [['part:21', 'amend:2'], ['part:32', 'amend:2']]


def test_caption_under_subpart():
    text = (LEAD + PART + AUTH + '**§ 21.1**\n\n**Scope.**\n\n(a) Contents.\n\n'
            '## Subpart B—Fees\n\n## Payments\n\n**§ 21.2**\n\n**Application.**\n\n(a) More.\n\n' + FILED)
    assert ('heading', '## Subpart B—Fees') in rows(text)
    assert ('heading', '## Payments') in rows(text)


def test_sfar_instruction():
    cue = '2. Amend SFAR 30 by revising sections 2 and 3(a) to read as follows:'
    cap = '## Special Federal Aviation Regulation 30—Rules'
    text = (LEAD + PART + AUTH + cue + '\n\n' + cap + '\n\nSection 2. Definitions —Defined here.\n\n'
            'Section 3. Requirements—\n\n(a) Text.\n\n' + FILED)
    out = rows(text)
    assert ('provision', cue) in out
    assert ('heading', cap) in out
    assert ('quote', 'Section 2. Definitions —Defined here.') in out


def test_manual_replacement():
    from compiler.frontends.gazette.adapter import register_peers, _chunk
    lines = ['    2. Chapter 6 of the Manual is amended by adding a',
             'part to read as', 'follows:', '', 'CHAPTER 6--SPECIAL PROGRAMS', '', '6.1 Text.']
    path = ['part:1', 'amend:2']
    chunks = register_peers(lines, [_chunk(path, 0, len(lines))])
    assert [(c['a'], c['b']) for c in chunks] == [(0, 4), (4, 5), (5, 7)]
    assert chunks[1]['head_role'] == 'division_heading'
    assert chunks[2]['quoted_by'] == path
