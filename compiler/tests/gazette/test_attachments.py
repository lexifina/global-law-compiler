"""Printed Register directions and Cabinet attachments separated by signatures."""
import pytest
from compiler.frontends.gazette.adapter import subpart_tails, jorf_parts, _chunk
from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_printed_addresses import labels
from compiler.tests.gazette.test_signature_columns import LV, SIG
from compiler.tests.gazette.test_jorf_boundaries import HEADER


@pytest.mark.parametrize('head', ['## Subpart V—Submission', '## Subpart I—[Amended]', '## Subpart V—Maryland'])
@pytest.mark.parametrize('auth', [False, True])
def test_subpart_instruction_after_part(head, auth):
    lines = ['Sec. 21.1 Text.', '', '## PART 21—REGULATIONS', '']
    if auth:
        lines += ['1. The authority citation for part 21 continues to read as follows:', '', 'Authority: 10 USC 2.', '']
    i = len(lines)
    lines += [head, '', '2. Section 21.3 is amended by revising paragraph (f) to read as', 'follows:', '', 'Sec. 21.3 Other.']
    out = subpart_tails(lines, [_chunk(['sec:21.1'], 0, 1), _chunk(['sec:21.3'], i+5, i+6)])
    assert any(c['a'] == i and c['b'] == i+2 and c.get('head_role') for c in out)
    assert any(c['a'] == i+2 and c['b'] == i+5 and not c.get('head_role') for c in out)
    assert all(c['b'] <= nxt['a'] for c, nxt in zip(out, out[1:]))


@pytest.mark.parametrize('join', ['', '\n\n'])
def test_signed_attachments(join):
    def app(label):
        return ('<p align="RIGHT">' + label + 'Pielikums<br>\nMinistru kabineta noteikumiem</p>'
                '<table><tr><td><p>Pielikums ir teksts</p></td></tr></table>')
    first, second, last = (app(mark) for mark in ('', '2. ', '3. '))
    text = LV + join.join(['<p>1. Teksts.</p>', SIG, SIG, first, SIG, second, SIG, last]) + '</div>'
    out = rows(text)
    assert [s for k, s in out if k == 'signature'] == [SIG] * 4
    assert [s for k, s in out if k == 'annex'] == [first, second, last]
    assert [lab for k, lab in labels(text) if k == 'annex'] == [None, '2.', '3.']


def test_marginal_reference_not_an_attachment():
    gap = '<p>Pielikums ir teksts</p><p align="RIGHT">Pielikums<br>atsauce</p>'
    text = LV + '<p>1. Teksts.</p>' + SIG + gap + SIG + '</div>'
    assert ('note', gap) in rows(text)


@pytest.mark.parametrize('action', ['décide :', 'Arrête :'])
def test_after_decision(action):
    s = (HEADER + '## Article\n\nLe Conseil,\n\nVu les observations ;\n\n' + action +
         '\n\n## Article 1\n\nDisposition.\n\n## Article 2\n\nFin.\n\n## Article\n\nDélibéré.')
    assert ('provision', '## Article 1\n\nDisposition.') in rows(s)
    assert ('provision', 'Article 1') in labels(s)


def test_after_title():
    s = (HEADER + '## TITRE Ier : PRINCIPES\n\n### Article 1\n\nTexte.\n\n'
         '## TITRE II : RÈGLES\n\n### Article\n\nArt. 2. - Texte.\n\n'
         '## TITRE III : FIN\n\n### Article\n\nArt. 7. - Fin.\n\n## Article Annexe\n\nPièce.')
    assert ('provision', '### Article 1\n\nTexte.') in rows(s)
    assert ('provision', 'Article 1') in labels(s)


@pytest.mark.parametrize('verb, mark', [('continues to be read', '1.'), ('continues to read', 'Par. 4.')])
def test_authority_instruction(verb, mark):
    from compiler.tests.gazette.test_absorption import LEAD, PART, FILED
    s = LEAD + PART + mark + ' The authority citation for part 21 ' + verb + ' as follows:\n\n'
    s += '## Authority:\n\n10 USC 2.\n\n2. Section 21.3 is removed.\n\n' + FILED
    assert ('heading', PART.strip()) in rows(s)
    assert ('provision', mark) in labels(s)


def test_first_in_decision_introduction():
    lines = ['## Article', '', 'Le Conseil constitutionnel décide :', '', '## Article 1', '',
             'Disposition.', '', '## Article 2', '', 'Fin.']
    out = jorf_parts(lines, 0, [_chunk(['pre'], 0, 7), _chunk(['art:2'], 8, len(lines))])
    assert any(c['a'] == 4 and c['b'] == 7 and c.get('label_raw') == 'Article 1' for c in out)
    assert out[-1]['path'] == ['art:2']


def test_no_new_address_within_unsplit_annex():
    lines = ['## Article Annexe', '', '## TITRE Ier : PRINCIPES', '', '### Article 1', '', 'Texte.']
    # In a flat schedule without a separate series, retain attachment ownership.
    out = jorf_parts(lines, 0, [_chunk(['text'], 0, len(lines))])
    assert len(out) == 1 and out[0]['path'][-1].startswith('ann:')


def test_signed_attachment_of_building_standard():
    app = ('<p align="RIGHT">Pielikums<br>\nLatvijas būvnormatīvam LBN 100-18<br>'
           '(apstiprināts ar Ministru kabineta<br>noteikumiem)</p>')
    text = LV + '<p>1. Teksts.</p>' + SIG + app + SIG + '</div>'
    assert ('annex', app) in rows(text)
