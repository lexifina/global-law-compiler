"""UN publication matter is not enacted text. Keep exact bytes and page witnesses."""
from test_un_pdf import _build, _nodes, _checks_ok, page, BODY


def tree(*pages):
    b, stats = _build([('t3', 'a/t3.pdf', b'\f'.join(pages) + b'\f', b'%PDF-t3')])
    _checks_ok(b)
    ns = _nodes(b)
    text = b.blobs[next(iter(b.rows('text')))['text_sha256']]
    leaves = [n for n in ns if n['node_key'] not in {m['parent_key'] for m in ns}]
    spans = sorted((s, e) for n in leaves for _, s, e, _ in n['segments'])
    assert [s for s, _ in spans] + [len(text)] == [0] + [e for _, e in spans]
    for s, e in spans:
        assert text[s:e].strip(), (s, e)
    assert not list(b.rows('notread'))
    assert not stats[0]['unread_pages']
    return [(n, b''.join(text[s:e] for _, s, e, _ in n['segments']).decode().strip()) for n in leaves]


def test_dual_publication_furniture_between_articles():
    leaves = tree(page('Article 1', BODY, '             N- 9101'),
                  page('1954     Nations Unies -   Recuei des Traitds   61', '', '       Article 2', BODY),
                  page('62   United Nations -   Treaty Series    1954', '', '    Article 3', BODY))
    arts = [(n['ext']['page'], t) for n, t in leaves if n['kind'] == 'provision']
    assert arts == [([p, p], f'Article {p}\n{BODY.strip()}') for p in (1, 2, 3)]
    assert all(n['quality'] == 'print_derived' and n['ext']['running']
               for n, _ in leaves if n['kind'] == 'furniture')
    assert sum(n['kind'] == 'furniture' for n, _ in leaves) == 3


def test_continuation_excludes_footer_and_volume_but_not_body_number():
    leaves = tree(page('Article 1', 'Les États conviennent:', '42', BODY, '   Vol. 99, 1-408'),
                  page('  Volume 99, I‑408', '', '    Suite des engagements.', 'Article 2', BODY))
    n, a = next((n, t) for n, t in leaves if n['kind'] == 'provision')
    assert n['ext']['pages_of_segments'] == [[1, 1], [2, 2]]
    assert '42' in a and 'Suite des engagements.' in a and 'Vol' not in a
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == ['Vol. 99, 1-408', 'Volume 99, I‑408']


def test_shallow_removes_series_not_same_line_inside_or_matching_body_edges():
    head = '23   United Nations - Treaty Series * Nations Unies - Recueil des Traitis  1959'
    leaves = tree(page(head, BODY, head, 'Costs of delivery'),
                  *(page('Amounts per year', BODY, 'Costs of delivery') for _ in range(3)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == [head]
    assert sum('Costs of delivery' in t for n, t in leaves if n['kind'] == 'paragraph') == 4
    assert any(head in t for n, t in leaves if n['kind'] == 'paragraph')


def test_repeated_article_heading_and_table_edges_are_not_running_heads():
    leaves = tree(*(page(f'Article {p}', 'Amount payable', BODY, '3000') for p in range(1, 5)))
    assert len(leaves) == 4 and all(n['kind'] == 'provision' and t.endswith('3000') for n, t in leaves)


def test_caption_and_ordinal_before_following_chapter():
    leaves = tree(page('Article 1', BODY, '                       DEUXIÈME     PARTIE', '',
                       '                    RÈGLES COMMUNES', '',
                       '              CHAPITRE I.   SYSTÈME GÉNÉRAL', '    Article 2', BODY))
    assert next(t for n, t in leaves if n['kind'] == 'provision').endswith(BODY.strip())
    assert next(n['kind'] for n, t in leaves if 'DEUXIÈME' in t) == 'heading'
    assert next(n['kind'] for n, t in leaves if 'RÈGLES' in t) == 'heading'


def test_caption_immediately_before_label_across_furniture():
    leaves = tree(page('Article 1', BODY, 'Vol. 123, 1-507'),
                  page('Volume 123, I-507', '', '       EXCHANGE OF DOCUMENTS AND INFORMATION',
                       '                                    Article 2', BODY))
    assert [t for n, t in leaves if n['kind'] == 'heading'] == ['EXCHANGE OF DOCUMENTS AND INFORMATION']
    assert next(n['ext']['page'] for n, _ in leaves if n['kind'] == 'provision') == [1, 1]


def test_uppercase_body_and_same_article_caption_not_detached():
    leaves = tree(page('Article 1', '           GENERAL RULES', BODY, '     each form must bear the words',
                       '                   SUBJECT TO APPROVAL', '      Article 2', BODY,
                       '                      FINAL PROVISIONS'))
    assert all(n['kind'] == 'provision' for n, _ in leaves)


def test_shortened_series_and_registration_imprints():
    heads = ['United Nations - Treaty Series 1951', '48 Nations Unies -Recuei des Traitds',
             'United Nations - Treaty Series * Nations Unies - Recueil des Traitis',
             '1978 United Nations - Treaty Series 1953-1954', 'Volume 2000, 1-22000 67']
    leaves = tree(*(page(h, f'Article {p}', BODY, '             °', '      N 1002')
                    for p, h in enumerate(heads, 1)))
    assert [t for n, t in leaves if n['kind'] == 'provision'] == [
        f'Article {p}\n{BODY.strip()}' for p in range(1, 6)]
    assert all(any(n['kind'] == 'furniture' and h == t for n, t in leaves) for h in heads)


def test_mixed_chapter_before_first_article_is_not_front_matter():
    leaves = tree(page('The Parties have agreed upon the following provisions:',
                       '          Chapter I.               SCOPE OF CONVENTION', '',
                       '      Article 1', BODY, '      Article 2', BODY))
    assert next(n['kind'] for n, t in leaves if 'SCOPE OF CONVENTION' in t) == 'heading'
    assert next(n['kind'] for n, t in leaves if 'Parties' in t) == 'note'


def test_missing_display_number_in_gap_is_not_a_continuation_or_a_guessed_address():
    leaves = tree(page('Article 1', BODY, '         Article', '', '         Annexe', '',
                       'The Annex to this Protocol is an integral part of it.', 'Article 3', BODY))
    assert next(n['kind'] for n, t in leaves if 'Annexe' in t) == 'unparsed'
    assert next(n['ext']['reason_code'] for n, t in leaves if 'Annexe' in t) == 'missing_number'
    assert [n['label_raw'] for n, _ in leaves if n['kind'] == 'provision'] == ['Article 1', 'Article 3']


def test_wrapped_reference_to_article_not_a_display():
    leaves = tree(page('Article 1', BODY, '    with the exception of the preceding Article', '',
                       '         in the event of a dispute.', 'Article 2', BODY))
    assert all(n['kind'] == 'provision' for n, _ in leaves)


def test_plain_folios_filtered_by_the_publication_layout():
    leaves = tree(*(page(f'Article {p}', BODY, f'                         {p + 16}') for p in range(1, 5)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == ['17', '18', '19', '20']
    assert [t for n, t in leaves if n['kind'] == 'provision'] == [
        f'Article {p}\n{BODY.strip()}' for p in range(1, 5)]


def test_folio_after_clause_before_next_display():
    leaves = tree(page('Volume 1200, I-35000', 'Article 1', BODY, '                     187'),
                  page('Volume 1200, I-35000', '    THE RULES ON ANNUAL REPORTING', '',
                       '      Article 2', BODY, '                     188'),
                  page('Volume 1200, I-35000', 'Article 3', BODY, '                     189'))
    assert next(t for n, t in leaves if n['kind'] == 'provision').endswith(BODY.strip())
    assert [t for n, t in leaves if n['kind'] == 'heading'] == ['THE RULES ON ANNUAL REPORTING']


def test_dashed_folio_and_standalone_amount():
    leaves = tree(page('Article 1', BODY, '                         - 45 -'),
                  page('Article 2', BODY, 'Amount payable', '                            1020'))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == ['- 45 -']
    assert any(n['kind'] == 'provision' and t.endswith('1020') for n, t in leaves)


def test_series_broken_glyph_and_folio_range_at_page_tip():
    marks = ['56 United Nations - Treaty Series * Nations Unies - Recueil des Trait~s 1981',
             '1953-1954 Nations Unies - Recuei des Traite\'s 69',
             '82 United Nations - Treaty Series • Nations Unles - Recuell des Trait s',
             'Nations Unies - Recuedi des Traitds 81', 'Vol. 190-1221']
    leaves = tree(*(page(mark, f'Article {i}', BODY,
                         '1 United Nations, Treaty Series, Vol. 111, p. 1.')
                    for i, mark in enumerate(marks, 1)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == marks
    assert len([1 for n, t in leaves if n['kind'] == 'provision' and t.endswith('p. 1.')]) == 5


def test_series_damaged_final_punctuation_is_not_part_of_article():
    tips = ['1952 Nations Unies - Recueil des Trait' + suffix + ' 322'
            for suffix in ('d.:', 'o.s', "',", '!s')]
    leaves = tree(*(page(tip, f'Article {i}', BODY) for i, tip in enumerate(tips, 1)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == tips


def test_archival_print_series_variants_not_treaty_citations():
    tips = ['1938 League of Nations - Treaty Series. 303',
            '1951 Nations Unies - Recueil des Trailds 309',
            '14 United Nations 一 Treaty Series • Nations linies 一 Recueil des Traités 1976',
            '434 United Nations Treaty Series 1972', '156. United Nations - Treaty Series 1951',
            '38 United Nations - Treaty Series, 1949', 'Vol. 956, 1.13694',
            'Vol. 961, 113810', 'Volune 2039, 1-35263', 'Vol. 1021,I 14999', 'Vol. 1025’ 1-15047']
    ref = '2 United Nations, Treaty Series, Volume 15, page 35.'
    leaves = tree(*(page(tip, f'Article {i}', BODY, ref) for i, tip in enumerate(tips, 1)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == tips
    assert sum(n['kind'] == 'provision' and t.endswith(ref) for n, t in leaves) == len(tips)


def test_registration_mark_at_tip_with_punctuation_and_in_body():
    feet = ['No, 397', 'N" 397', 'N0 397', 'No. 397.', 'N- 397.', 'No; 397']
    leaves = tree(*(page(f'Article {i}', foot, BODY, foot) for i, foot in enumerate(feet, 1)))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == feet
    assert all(any(n['kind'] == 'provision' and foot in t for n, t in leaves) for foot in feet)


def test_standalone_volume_is_not_a_volume_and_registration_pair():
    ref = 'Vol. 112345'
    leaves = tree(page('Article 1', BODY, ref), page('Article 2', BODY))
    assert any(n['kind'] == 'provision' and t.endswith(ref) for n, t in leaves)


def test_repeated_registration_with_degraded_type():
    for tip, anchor in [('No S09', 'No. 309'), ('No. 13S', 'No 135'), ('No 2S4', 'No. 254'),
                        ('N * 104', 'N° 104'), ('N o 102', 'No. 102'), ('Na 1177', 'No 1177'),
                        ('Ne 1167', 'No 1167'), ('No. .1172', 'No. 1172')]:
        leaves = tree(page('Article 1', BODY, '    '+tip), page('Article 2', BODY, anchor))
        assert [t for n, t in leaves if n['kind'] == 'furniture'] == [tip, anchor]


def test_different_registration_and_schedule_remain_text():
    leaves = tree(page('Article 1', 'No. S23', BODY, 'No. S23'), page('Article 2', BODY, 'No. 245'))
    assert sum(t.count('No. S23') for n, t in leaves if n['kind'] == 'provision') == 2


def test_short_series_and_split_volume_require_corroboration():
    for tip, anchor in [('Treaty Series 1970', 'United Nations - Treaty Series 1970'),
                        ('Volume 22 70, 1-40442', 'Volume 2270, 1-40442')]:
        leaves = tree(page(tip, 'Article 1', BODY), page(anchor, 'Article 2', BODY))
        assert [t for n, t in leaves if n['kind'] == 'furniture'] == [tip, anchor]
        solo = tree(page('Article 1', BODY), page(tip, 'Article 2', BODY))
        assert not any(n['kind'] == 'furniture' for n, t in solo)


def test_detached_zero_only_over_registration_mark():
    leaves = tree(page('Article 1', BODY, '          0', '         N 1004'),
                  page('Article 2', BODY, '0', '         N 1004'))
    assert [t for n, t in leaves if n['kind'] == 'furniture'] == ['0\n         N 1004', 'N 1004']
    assert [t.endswith('0') for n, t in leaves if n['kind'] == 'provision'] == [False, True]
