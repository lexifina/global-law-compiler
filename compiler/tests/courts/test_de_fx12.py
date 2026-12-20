"""DE (FX12, TRIAGE2 classes at e5d9ccc4): a paragraph continued over a page break is one node; a blank line inside
a printed sentence does not cut it; OCR openers of the reasons and the operative part; division numbers held alone."""
from compiler.frontends.courts import adapter, ident


def tree(tmp_path, text, court='de-bgh'):
    out = {}
    raw = text.encode()
    adapter.emit(out, court, dict(decision_id='doc', source='snapshot commit ' + 'a' * 40), 'doc.txt', raw,
                 ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], n.get('label_raw'), [raw[a:b].decode() for _, a, b, *_ in n['segments']])
            for n in out['node'][1:] if raw[n['segments'][0][1]:n['segments'][0][2]].decode() not in MAST]


MAST = ("BUNDESGERICHTSHOF", "BESCHLUSS", "in dem Rechtsstreit")
HEAD = 'BUNDESGERICHTSHOF\n\nBESCHLUSS\n\nin dem Rechtsstreit\n\n'


def test_paragraph_over_page_folio_is_one_node(tmp_path):
    got = tree(tmp_path, HEAD + 'Gründe\n\n6        Die Klägerin hat vorgetragen, diese Einrichtungen\n\n- 4 -\n\n'
               'seien als unzulässige Abschalteinrichtungen anzusehen.\n\n7        Das Berufungsgericht hat Zu-\n\n'
               '-5-\n\nsammenhang verneint.')
    paras = [(m, s) for k, m, s in got if k == 'paragraph']
    assert paras == [('6', ['6        Die Klägerin hat vorgetragen, diese Einrichtungen',
                            'seien als unzulässige Abschalteinrichtungen anzusehen.']),
                     ('7', ['7        Das Berufungsgericht hat Zu-', 'sammenhang verneint.'])]
    assert ('furniture', None, ['- 4 -']) in got and ('furniture', None, ['-5-']) in got


def test_false_label_after_folio_is_text(tmp_path):
    got = tree(tmp_path, HEAD + 'Gründe\n\n9        Das sind Schutzgesetze im Sinne des\n\n- 5 -\n\n'
               '§ 823 Abs. 2 BGB, die das Interesse schützen.')
    assert [(m, s[-1]) for k, m, s in got if k == 'paragraph'] == [('9', '§ 823 Abs. 2 BGB, die das Interesse schützen.')]


def test_unit_after_folio_stays_a_unit(tmp_path):
    got = tree(tmp_path, HEAD + 'Gründe\n\nDie Revisionen werden verworfen>\n\n- 3 -\n\nII. Die Revision des Angeklagten.')
    assert [m for k, m, s in got if k == 'paragraph'] == [None, 'II.']


def test_blank_line_inside_sentence_glued(tmp_path):
    got = tree(tmp_path, HEAD + 'für Recht erkannt:\n\nAuf die Revision des Angeklagten wird das Urteil\n\n'
               'des Landgerichts Karlsruhe vom\n\n12. Juni 1969, soweit er verurteilt ist, aufgehoben.\n\nVon Rechts wegen')
    assert [s for k, m, s in got if k == 'paragraph'][0] == [
        'Auf die Revision des Angeklagten wird das Urteil\n\ndes Landgerichts Karlsruhe vom\n\n'
        '12. Juni 1969, soweit er verurteilt ist, aufgehoben.']


def test_new_sentence_after_blank_line_stays_cut(tmp_path):
    got = tree(tmp_path, HEAD + 'Gründe:\n\nDie Revision hat Erfolg\n\nDas Landgericht hat den Angeklagten verurteilt.')
    assert len([1 for k, m, s in got if k == 'paragraph']) == 2


def test_ocr_openers(tmp_path):
    got = tree(tmp_path, HEAD + 'für Recht erkanats\n\nDie Revision wird verworfen.\n\nVon Rechts wegen\n\n'
               '\fG_r_ü_n_ d_e\n\nDas Landgericht hat den Angeklagten verurteilt.')
    kinds = [k for k, m, s in got]
    assert 'operative_part' in kinds and 'reasoning' in kinds
    assert ('heading', None, ['G_r_ü_n_ d_e']) in got


def test_reasons_after_von_rechts_wegen(tmp_path):
    reasons = 'Das Landgericht hat den Angeklagten wegen Betruges verurteilt. ' * 8
    got = tree(tmp_path, HEAD + 'für Recht erkannt:\n\nDie Revision wird verworfen.\n\n- Von Rechts wegen -\n\n'
               '2 TLE\n\n' + reasons.strip())
    top = [k for k, m, s in got if k in ('operative_part', 'reasoning')]
    assert top == ['operative_part', 'reasoning']


def test_division_number_alone_heads_division(tmp_path):
    got = tree(tmp_path, HEAD + 'Gründe\n\nI.\n\n1        Mit Beschluss vom 5. März 2015 hat der Senat entschieden.')
    assert ('heading', 'I.', ['I.']) in got
