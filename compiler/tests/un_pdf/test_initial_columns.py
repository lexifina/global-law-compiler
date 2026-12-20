from compiler.frontends.un_pdf import adapter


def test_note_at_stream_start_does_not_hide_mixed_first_heading():
    for chapter, label in [('Capítulo', 'ARTÍCULO'), ('Chapter', 'ARTICLE'), ('Chapitre', 'ARTICLE')]:
        for mixed in (True, False):
            lines = ['Convention', (chapter + ' I').ljust(60) + (label + ' 2' if mixed else ''),
                     'Introduction', (label + ' 1').ljust(54) + ('Other column' if mixed else ''),
                     'Definitions']
            lines.extend(f'{label} {i}\nPlain text.' for i in range(3 if mixed else 2, 12))
            data = '\n'.join(lines).encode()
            parts = adapter.plan(data, [(1, 0, len(data))])
            assert b''.join(data[s:e] for _, s, e, _, _ in parts) == data
            for token, want in [('Convention', 'note'), ('Definitions', 'unparsed' if mixed else 'provision'),
                                (label + ' 3', 'provision')]:
                pos = data.index(token.encode())
                assert [k for k, s, e, _, _ in parts if s <= pos < e] == [want], (chapter, mixed, token)


def test_second_line_title_and_restart():
    for chapter, title, label in [('Chapter', "GENERAL 'PROVISIONS", 'ARTICLE'),
                                  ('Chapitre', 'DISPOSITIONS GÉNÉRALES', 'ARTICLE'),
                                  ('Capítulo', 'DISPOSICIONES GENERALES', 'ARTÍCULO')]:
        for mixed in (False, True):
            lines = ['Convention', chapter + ' I', title.ljust(60) + (label + ' 2' if mixed else ''),
                     (label + ' 1').ljust(54) + ('Other column' if mixed else ''), 'Definitions']
            lines.extend(f'{label} {i}\nPlain text.' for i in range(3 if mixed else 2, 12))
            data = '\n'.join(lines).encode()
            parts = adapter.plan(data, [(1, 0, len(data))])
            assert b''.join(data[s:e] for _, s, e, _, _ in parts) == data
            assert [info[1] for k, _, _, info, _ in parts if k == 'provision'] == list(range(3 if mixed else 1, 12))
            if mixed:
                pos = data.index(b'Definitions')
                assert [(k, info) for k, s, e, info, _ in parts if s <= pos < e] == [('unparsed', 'column_interleave')]


def test_lone_label_inside_two_columns_is_not_a_restart():
    pair = 'Text on left'.ljust(60) + 'Text on right'
    lines = ['Convention', 'Chapter I', 'GENERAL PROVISIONS'.ljust(60) + 'ARTICLE 2',
             'ARTICLE 1'.ljust(60) + 'Other column', *([pair] * 6), 'ARTICLE 3',
             'Left title'.ljust(60) + 'ARTICLE 4', *([pair] * 6)]
    lines.extend(f'ARTICLE {i}\nPlain text.' for i in range(5, 15))
    data = '\n'.join(lines).encode()
    parts = adapter.plan(data, [(1, 0, len(data))])
    assert [info[1] for k, _, _, info, _ in parts if k == 'provision'] == list(range(5, 15))


def test_french_spelled_ordinal_and_spaced_caption():
    for mixed in (False, True):
        lines = ['Convention', '               Chapitre premier', '',
                 '         DISPOSITIONS GENERALES'.ljust(69) + ('ARTICLE 2' if mixed else ''),
                 '                ARTICLE PREMIER'.ljust(63) + ('Obligations générales' if mixed else ''),
                 'Définition du terme']
        lines.extend(f'ARTICLE {i}\nSuite du texte.' for i in range(3 if mixed else 2, 12))
        data = '\n'.join(lines).encode()
        parts = adapter.plan(data, [(1, 0, len(data))])
        assert [t[1] for k, _, _, t, _ in parts if k == 'provision'] == list(range(3 if mixed else 1, 12))
        if mixed:
            pos = data.index('Obligations générales'.encode())
            assert [(k, t) for k, s, e, t, _ in parts if s <= pos < e] == [('unparsed', 'column_interleave')]


def test_right_only_article_below_chapter():
    for indent in (12, 70):
        lines = ['Convention', '               Chapitre I', ' ' * indent + 'ARTICLE 1',
                 '      MESURES ADMINISTRATIVES'.ljust(56) + ('Autre texte' if indent == 70 else '')]
        lines.extend(f'ARTICLE {i}\nSuite du texte.' for i in range(2, 12))
        data = '\n'.join(lines).encode()
        parts = adapter.plan(data, [(1, 0, len(data))])
        pos = data.index(b'ARTICLE 1')
        assert [k for k, s, e, _, _ in parts if s <= pos < e] == ['unparsed' if indent == 70 else 'provision']
