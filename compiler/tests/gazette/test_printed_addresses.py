"""Printed address survives even when the reader abstains from column order."""
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
from compiler.tests.gazette.test_absorption import LEAD, PART, AUTH, FILED


def labels(text):
    data = text.encode()
    b, _ = bundle([(rec('example'), data)])
    all_pass(b)
    out = []
    for n in b.rows('node'):
        if n['kind'] not in ('provision', 'heading', 'annex', 'quote'):
            continue
        lab = n.get('label_raw')
        _, a, z, _ = n['segments'][0]
        if lab:
            assert n['label_source'] == 'text'
            assert lab.encode() in data[a:z]
        else:
            assert n['label_source'] == 'counted'
        out.append((n['kind'], lab))
    return out


def test_first_column_cells_preserve_spelling():
    header = ('# Gesetz\n\n- Fundstelle: BGBl. I\n\n## Text\n\n'
              'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')
    out = labels(header + 'Artikel 1\nEinleitung\nArt.  2               Fremde Spalte\nArtikel3\nSatz.')
    assert [v for k, v in out if k == 'provision'] == ['Artikel 1', 'Art.  2', 'Artikel3']


def test_section_and_direction_not_file_order():
    out = labels(LEAD + PART + AUTH + '## Subpart C—General\n\n17. Remove section 21.2.\n\n' + FILED)
    for s in ('PART 21', 'Subpart C'):
        assert ('heading', s) in out
    assert [v for k, v in out if k == 'provision'] == ['1.', '17.']


def test_annex_and_chapter_heading():
    out = labels('# Loi\n\n## TITRE IV\n\n### Chapitre III\n\n#### Article 7\n\nTexte.\n\n## Annexe II\n\nTableau.')
    assert ('heading', 'TITRE IV') in out
    assert ('heading', 'Chapitre III') in out
    assert ('annex', 'Annexe II') in out


def test_fallback_year_is_not_a_direction():
    assert ('provision', None) in labels('# Report\n\n2022. Observations are published.')


def test_printed_article_without_wrapper_and_chapter():
    from compiler.frontends.gazette.adapter import _printed
    for kind, path, line, expected in [
        ('provision', ['art:1'], 'Article 1er\n\nObjet.', 'Article 1er'),
        ('provision', ['art:29'], 'Article 29\n\nChamp.', 'Article 29'),
        ('provision', ['art:29'], 'Article 30\n\nChamp.', None),
        ('provision', ['text'], 'Article 30 du règlement.', None),
        ('heading', [], '第二章　总则', '第二章'),
        ('heading', [], '第十条　正文', None),
    ]:
        data = line.encode()
        node = dict(kind=kind, segments=[('h', 0, len(data), 0)], ext={'path': path}, label_source='counted')
        _printed(node, data)
        assert node.get('label_raw') == expected
        assert node['label_source'] == ('text' if expected else 'counted')
