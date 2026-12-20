"""Publisher fields must not narrow the existing substantive introduction."""
from compiler.tests.gazette.test_absorption import rows, FILED
from compiler.tests.gazette.test_jorf_boundaries import HEADER


def test_register_with_preserved_introduction():
    lead = ('[Federal Register Volume 62]\n\nAGENCY: Research Office\n\nACTION: Final rule.\n\n'
            'SUMMARY: Amendments.\n\nSUPPLEMENTARY INFORMATION: This is the discussion.\n\n'
            'List of Subjects in 38 CFR Part 3\n\nResearch.\n\n'
            'For the reasons set forth in the preamble, the following changes are made:\n\n')
    part = 'PART 3--AWARDS'
    sub = 'Subpart A--Eligibility'
    out = rows(lead + part + '\n\n' + sub + '\n\n    1. The authority citation for part 3 continues to read as follows:\n\n'
               '    Authority: 38 U.S.C. 501.\n\n    2. Section 3.811 is revised to read as follows:\n\n'
               'Sec. 3.811  Eligibility.\n\n    The rule applies.\n\n' + FILED + '\n')
    assert ('heading', part) in out and ('heading', sub) in out
    assert any('List of Subjects' in s and k == 'preamble' for k, s in out)


def test_printed_treaty_title_in_linear_text():
    text = '# Gesetz\n\nBundesgesetzblatt\n\nArtikel 1\n\nDas Abkommen wird veröffentlicht.\n\n'
    title = 'Abkommen\nzwischen den Staaten\nüber die Zusammenarbeit'
    out = rows(text + title + '\n\nArtikel 2\n\nDie Regelung gilt.\n')
    assert any(s.startswith(title) and k in ('heading', 'note', 'preamble') for k, s in out)


def test_single_title_in_wrapper():
    title = 'TITRE Ier\n\nDEROULEMENT DE LA PROCEDURE'
    body = 'La procédure comprend les étapes suivantes :\n\n1. La demande doit être déposée.\n\n'
    out = rows(HEADER + '## Article 1\n\nDébut.\n\n## Article\n\n' + title + '\n\n' + body + '## Article 2\n\nFin.')
    assert any(k == 'heading' and s.endswith(title) for k, s in out)
    assert any(k == 'provision' and s.startswith('La procédure') for k, s in out)


def test_plain_section_and_paragraph():
    from compiler.frontends.gazette.adapter import caption_runs
    title = ['Section 2', '', 'Arbitrage']
    body = 'En cas de désaccord, la règle suivante est applicable. ' * 12
    c = dict(a=0, b=5, head_role='division_heading', context=[], path=['lead'])
    out = caption_runs(title + ['', body], [c], 'FR')
    assert len(out) == 2 and out[1]['a'] == 4


def test_tail_section_leaves_text_out_of_caption():
    from compiler.frontends.gazette.adapter import caption_runs
    title = ['Section 2', '', 'Arbitrage']
    body = 'En cas de désaccord, la règle suivante est applicable. ' * 12
    c = dict(a=0, b=5, context=[], path=['art:1'])
    out = caption_runs(title + ['', body, '## Article 2'], [c], 'FR')
    assert len(out) == 2 and out[1]['a'] == 4


def test_stacked_captions_after_book_and_after_wrapper():
    from compiler.frontends.gazette.adapter import heading_spans
    for first, count in (('## LIVRE Ier : PRINCIPES', 3), ('## Article', 2)):
        raw = (first + '\n\n### TITRE Ier : RÈGLES\n\n#### Chapitre unique').encode()
        spans = heading_spans(raw, (0, len(raw)))
        assert len(spans) == count and raw[spans[-1][0]:].startswith(b'#### Chapitre')


def test_short_article_between_captions_is_not_another_caption():
    from compiler.frontends.gazette.adapter import split_gap
    raw = ('#### Article R. 4363-3\n\nLa règle est applicable.\n\n'
           '## TITRE VII : PRINCIPES\n\n### Chapitre Ier : Règles').encode()
    lead, body, tail = split_gap(raw, (0, len(raw)))
    assert body and raw[body[0]:body[1]].startswith(b'La ')
    assert lead and tail and raw[tail[0]:].startswith(b'## TITRE')


def test_peer_sections_without_subtitles():
    from compiler.frontends.gazette.adapter import caption_runs
    body = 'Exception faite des règles de protection, la règle suivante est applicable. ' * 10
    c = dict(a=0, b=8, context=[], path=['art:1'])
    out = caption_runs(['Section 2', '', body, '', 'Section 3', '', body, ''], [c], 'FR')
    assert [x['a'] for x in out] == [0, 2, 4, 6]


def test_wrapper_only_enacting_formula_before_articles():
    for enact in ('Arrête:', 'Décrètent :', 'Décide :'):
        body = '## Article\n\n' + enact
        out = rows(HEADER + 'Vu les textes,\n\n' + body + '\n\n## Article 1\n\nCorps.\n\n## Article 2\n\nFin.')
        assert ('preamble', body) in out


def test_bare_wrapper_before_closing_does_not_claim_closing_date():
    t = 'Fait à Paris, le 31 mars 2003.'
    out = rows(HEADER + '## Article 1\n\nCorps.\n\n## Article 2\n\nFin.\n\n## Article\n\n---\n\n' + t)
    assert ('signature', t) in out
    assert not any(t in s for k, s in out if k == 'provision')
