"""Qualified steps within one structural title, not two child levels."""
from compiler.tests.fmx.test_adapter import _build
from compiler.frontends.fmx import labels
from compiler.tests.shared.absorb import scan_tree


def test_qualified_step():
    titles = [('Category III. Part 1', '\u00a0– Caption'),
              ('Test Nos 1 and\u00a02', ': Free shutting down'),
              ('Test No 3', ': Opening'),
              ('Appendices 1 to 6', ''),
              ('EASA Form 15a, 15c and 15d', ' — Certificate'),
              ('Categories O1/O2', ''), ('Categories O3/O4', ''),
              *((f'UNION GENERAL EXPORT AUTHORISATION No EU00{i}', '\n(referred to in point (d))') for i in range(1, 9)),
              ('Category III. Part 2', ' – Caption'),
              ('Group 4, T9', ' (soil):'),
              ('Group 4, T5 and T6', ' (surface water)'),
              ('Group 5, T11 (soil) and T13', ' (surface water):'),
              ('Note H (Table 3.1)', ':'),
              ('Note H (Table 3.2)', ':')]
    xml = ''.join('<GR.SEQ><TITLE><TI><P><HT TYPE="EXPANDED">' + s + end +
                  '</HT></P></TI></TITLE><P>Text</P></GR.SEQ>' for s, end in titles)
    b, _ = _build(('<ACT>' + xml + '</ACT>').encode())
    rows = list(b.rows('node'))
    divs = [r for r in rows if r['kind'] == 'division']
    assert [d.get('label_raw') for d in divs] == [s for s, _ in titles], [d.get('label_raw') for d in divs]
    for d, (s, _) in zip(divs, titles, strict=True):
        assert d['label_source'] == 'text'
        h, a, z, _ = d['segments'][0]
        assert s.encode() in b.blobs.get(h)[a:z]
        assert labels.roundtrip_ok(s, labels.canon(s))
    assert not [h for h in scan_tree(rows, b.blobs.get) if h.cls == 'dup_label']


def test_step_stops_before_caption():
    for prefix, rest in [('Note H', ' (Table of contents)'), ('Note H', '\n(Table 3.1)'),
                         ('Group 4', ', T9 is assigned first'), ('Group 4', ', Terms'),
                         ('Category III', '. Part 2BIS caption'), ('Category III', '.\nPart 1')]:
        assert labels.heading_label(prefix + rest) == prefix
        assert not labels.free_heading(prefix + rest)


def test_printed_series_and_trailing_form_numbers():
    for text, code in [('ANNEXI', 'ANNEXI'),
                       ('First instalment (Q2-2024)', 'First instalment'),
                       ('Certificate — EASA FORM 53B', 'EASA FORM 53B'),
                       ('Groups of information in Table D', 'Table D'),
                       ('Second instalment (Q3 2024)', 'Second instalment'),
                       ('WATER METERS (MI-001)', 'MI-001'),
                       ('GROUPS OF INFORMATION IN TABLE NM1 – Storage', 'TABLE NM1'),
                       ('Airworthiness Review Certificate – EASA Form 15c', 'EASA Form 15c'),
                       ('Certificate — EASA Form 1 referred to in Annex I', 'EASA Form 1')]:
        assert labels.heading_label(text) == code
        assert not labels.free_heading(text)
    for text in ('Test procedure', 'Categories of products', 'EASA Form requirements',
                 'Instructions for the use of the statement – EASA Form 52',
                 'Appendices 1 to 6 are replaced', 'ANNEXI applies', 'Group of experts',
                 'Second instalment of the payment', 'UNION GENERAL EXPORT AUTHORISATION No …'):
        assert labels.heading_label(text) is None


def test_embedded_note_is_not_part_of_the_number():
    xml = b'''<ACT><GR.SEQ><TITLE><TI><NP><NO.P>5.3.5.<NOTE TYPE="FOOTNOTE">
       <P>This section is applicable to new types.</P></NOTE></NO.P><TXT>Type VI test</TXT>
       </NP></TI></TITLE><P>Body</P></GR.SEQ></ACT>'''
    b, _ = _build(xml)
    div, = (r for r in b.rows('node') if r['kind'] == 'division')
    assert div.get('label_raw') == '5.3.5.'
    h, = (r for r in b.rows('node') if r['kind'] == 'heading')
    blob, a, z, _ = h['segments'][0]
    assert b'This section' in b.blobs.get(blob)[a:z]


def test_spaced_column_codes_require_the_matching_table():
    titles = [('J. OR', ' Organic'), ('J. CO', ' in conversion to organic'),
              ('J.\u00a0TO', ' Time spent outdoor'), ('J.TH', ' Type of housing'),
              ('A.', ' EU regulations'), ('J.', '\nEU regulations')]
    xml = ''.join('<GR.SEQ><TITLE><TI><P><HT TYPE="ITALIC">' + s + rest +
                  '</HT></P></TI></TITLE><P>Text</P></GR.SEQ>' for s, rest in titles)
    b, _ = _build(('<ACT><GR.SEQ><TITLE><TI><P>GROUPS OF INFORMATION IN TABLE J</P>'
                   '</TI></TITLE>' + xml + '</GR.SEQ></ACT>').encode())
    rows = list(b.rows('node'))
    divs = [r for r in rows if r['kind'] == 'division']
    assert [d.get('label_raw') for d in divs] == ['TABLE J', *(s for s, _ in titles)]
    assert all(d['label_source'] == 'text' for d in divs)
    assert not [h for h in scan_tree(rows, b.blobs.get) if h.cls == 'dup_label']
    assert labels.heading_label('J. EU regulations') == 'J.'
