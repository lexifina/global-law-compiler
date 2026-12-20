"""DE (FX6): numbers wrapped to a line start continue the sentence; a form feed is a page break and the OCR page
head after it is furniture (FLAG-20333)."""
import pytest
from compiler.frontends.courts import adapter, ident


def nodes(tmp_path, text, court='de-bgh'):
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = ('Titel\n\n' + text).encode()
    adapter.emit(out, court, row, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    # one row per segment; a paragraph continued over a page break (FX12) shows its label on its first segment only
    return [(n['kind'], None if j else n.get('label_raw'), raw[a:b].decode()) for n in out['node']
            if n['segments'][0][1] > 0 and n['kind'] in ('paragraph', 'furniture')
            for j, (_, a, b, *_) in enumerate(n['segments'])]


def labels(got):
    return [m for k, m, _ in got if k == 'paragraph' and m]


@pytest.mark.parametrize('wrapped', [
    'in Höhe von\n    3.000 € verurteilt.', 'des europäischen Patents\n    1 746 444 (Streitpatent).',
    'die Berufung gegen das Urteil der\n    12. Zivilkammer zurückgewiesen.', 'NJW 2004,\n    148; Urteil.',
    'Die Fälle (vgl. bzw.\n    21 Abs. 2) sind gleich.', 'die Merkmale\n    (3) und (7) annähernd.'])
def test_wrapped_number_continues(tmp_path, wrapped):
    text = '9         Der Senat hat ' + wrapped + '\n\n10        Die Revision hat Erfolg.'
    got = nodes(tmp_path, text)
    assert labels(got) == ['9', '10']
    assert any(wrapped in s for k, _, s in got if k == 'paragraph')


@pytest.mark.parametrize('prev', ['Der Senat hat entschieden.', 'Der Text endet ohne Punkt', 'Es folgt:'])
def test_margin_number_still_opens(tmp_path, prev):
    got = nodes(tmp_path, '8         ' + prev + '\n12        Die Revision hat Erfolg.')
    assert labels(got) == ['8', '12']


def test_numbered_point_after_sentence_still_opens(tmp_path):
    got = nodes(tmp_path, '1. Die Revision wird verworfen.\n2. Der Angeklagte trägt die Kosten.')
    assert labels(got) == ['1.', '2.']


def test_number_after_page_break_is_no_label(tmp_path):
    text = ('3         Er wurde wegen\n\n                    - 10 -\n\n'
            '13 Einzelfreiheitsstrafen verurteilt.\n\n4         Die Revision hat Erfolg.')
    got = nodes(tmp_path, text)
    assert labels(got) == ['3', '4']
    assert ('furniture', None, '- 10 -') in got


def test_new_margin_number_after_page_break_keeps_label(tmp_path):
    text = '3         Er wurde verurteilt.\n\n                    - 10 -\n\n4         Die Revision hat Erfolg.'
    assert labels(nodes(tmp_path, text)) == ['3', '4']


def test_form_feed_page_number_is_furniture(tmp_path):
    got = nodes(tmp_path, 'Er hat dies gesagt.\n\x0c73\n\nDer Senat hat entschieden.')
    assert ('furniture', None, '73') in got
    assert labels(got) == []


def test_form_feed_page_head_debris_leaves_the_paragraph(tmp_path):
    text = 'Es fehlt an dem Merkmal der\n\x0ctt nu tu\n.\n\nIrrtumserregung. Dem Beamten blieb es verborgen.'
    got = nodes(tmp_path, text)
    assert not any('\x0c' in s or 'tt nu tu' in s for k, _, s in got if k == 'paragraph')
    assert ('paragraph', None, 'Es fehlt an dem Merkmal der') in got
    assert any(k == 'furniture' and 'tt nu tu' in s for k, _, s in got)


def test_form_feed_text_line_stays_paragraph(tmp_path):
    got = nodes(tmp_path, 'Als das Kind\n\x0ceinem Auftrag ihres Onkels folgend kam, sprach er.')
    assert [k for k, _, _ in got] == ['paragraph', 'paragraph']
    assert got[1][2].startswith('einem Auftrag')



@pytest.mark.parametrize('text,want', [
    ('Von Rechts wegen\n\x0cGründe:\n\n1. Der Antrag ist unzulässig.', ['1.']),
    ('Er trägt vor,\n\n                    -8-\n\nIII. Revision des Angeklagten.', ['III.']),
    ('In der Strafsache\ngegen\n1. den Kaufmann A,\n2. den Händler B,', ['1.', '2.'])])
def test_units_kept(tmp_path, text, want):
    assert labels(nodes(tmp_path, text)) == want


def test_bare_page_number_mid_sentence_is_furniture(tmp_path):
    text = ('1         Die Klausel lautet: Nach Ablauf erlischt nicht das\n\n3\n\nAngebot, sondern nur die Bindung.'
            '\n\n2         Die Beklagte nahm an.')
    got = nodes(tmp_path, text)
    assert ('furniture', None, '3') in got
    assert labels(got) == ['1', '2']


def test_margin_number_alone_is_kept(tmp_path):
    got = nodes(tmp_path, 'Tatbestand\n\n1\n\nDie Klägerin ist Inhaberin.\n\n2\n\nDie Beklagte bestreitet das.')
    assert labels(got) == ['1', '2']


@pytest.mark.parametrize('formula', ['für Recht erkannts', 'für Recht erkannt =', 'für Recht erkannt; | u u'])
def test_ocr_operative_formula(tmp_path, formula):
    out = {}
    raw = ('In der Strafsache\n\nhat der Senat\n' + formula + '\n\nDie Revision wird verworfen.\n\nGründe:\n\nText.').encode()
    adapter.emit(out, 'de-bgh', dict(decision_id='doc', source='snapshot commit ' + 'a' * 40), 'doc.txt', raw,
                 ident.Minter(str(tmp_path / 'r')), 'test')
    kinds = [(n['kind'], raw[n['segments'][0][1]:n['segments'][0][2]].decode()) for n in out['node']]
    assert any(k == 'operative_part' and x.startswith(formula) for k, x in kinds)
    assert ('heading', formula) in kinds


def test_repeated_margin_number_inside_hyphenated_word(tmp_path):
    got = nodes(tmp_path, '3         Am Tag wurde der Brief übermit-\n3   telt. Dieser lautet so.\n\n4         Weiter.')
    assert labels(got) == ['3', '4']


@pytest.mark.parametrize('formula,reasons', [('Tir Recht erkannt:', 'Gründezs'), ('für! Recht erkannt! -- “ ” on .', 'Gründe;'),
                                             ('beschlossen;', 'Gründe:')])
def test_ocr_section_openers(tmp_path, formula, reasons):
    out = {}
    raw = ('In der Strafsache\n\nhat der Senat\n' + formula + '\n\nDie Revision wird verworfen.\n\n' + reasons +
           '\n\nDas Landgericht hat verurteilt.').encode()
    adapter.emit(out, 'de-bgh', dict(decision_id='doc', source='snapshot commit ' + 'a' * 40), 'doc.txt', raw,
                 ident.Minter(str(tmp_path / 'r')), 'test')
    kinds = [n['kind'] for n in out['node']]
    assert 'operative_part' in kinds and 'reasoning' in kinds
    heads = [raw[n['segments'][0][1]:n['segments'][0][2]].decode() for n in out['node'] if n['kind'] == 'heading']
    assert reasons in heads


@pytest.mark.parametrize('formula', ['am 17. Januar 2019 einstimmig be-\nschlossen:', 'Tür Recht erkannts', 'für Recht erkanntr',
                                     '29. Oktober 1980 einstimmig beschlossen;'])
def test_more_operative_variants(tmp_path, formula):
    out = {}
    raw = ('BESCHLUSS\n\nDer Senat hat ' + formula + '\n\nDie Revision wird verworfen.\n\nGründe:\n\nDas Landgericht.').encode()
    adapter.emit(out, 'de-bgh', dict(decision_id='doc', source='snapshot commit ' + 'a' * 40), 'doc.txt', raw,
                 ident.Minter(str(tmp_path / 'r')), 'test')
    kinds = [n['kind'] for n in out['node']]
    assert 'operative_part' in kinds and 'reasoning' in kinds


@pytest.mark.parametrize("formula", ["für kecht erkannt: |", "für echt erkannt:", "erkannt: : ."])
def test_ocr_recht_variants(tmp_path, formula):
    out = {}
    raw = ("Urkundsbeamter der Geschäftsstelle,\n\n" + formula + "\n\nDie Revision wird verworfen.\n\nGründe:\n\nDas Landgericht.").encode()
    adapter.emit(out, "de-bgh", dict(decision_id="doc", source="snapshot commit " + "a" * 40), "doc.txt", raw,
                 ident.Minter(str(tmp_path / "r")), "test")
    assert "operative_part" in [n["kind"] for n in out["node"]]


@pytest.mark.parametrize("formula", ["für decht erkannt:", "Xecht erkannt;", "für Recht erkanntı", "für: Recht erkannt:",
                                     "£Zür Recht erkannt:", "für Recht erkanntis", "am 20. April 1988 einstimmig be-\n\nschlossen:"])
def test_fuzzy_operative_lines(tmp_path, formula):
    out = {}
    raw = ("Urkundsbeamter der Geschäftsstelle,\n\n" + formula + "\n\nDie Revision wird verworfen.\n\nGründe:\n\nDas Landgericht.").encode()
    adapter.emit(out, "de-bgh", dict(decision_id="doc", source="snapshot commit " + "a" * 40), "doc.txt", raw,
                 ident.Minter(str(tmp_path / "r")), "test")
    assert "operative_part" in [n["kind"] for n in out["node"]]


@pytest.mark.parametrize("line", ["zu Unrecht erkannt.", "Die Strafkammer hat dies verkannt:", "wie das Gericht anerkannt:"])
def test_prose_erkannt_is_no_formula(tmp_path, line):
    out = {}
    raw = ("Gründe:\n\nDas Landgericht hat\n" + line + "\n\nWeiter.").encode()
    adapter.emit(out, "de-bgh", dict(decision_id="doc", source="snapshot commit " + "a" * 40), "doc.txt", raw,
                 ident.Minter(str(tmp_path / "r")), "test")
    assert "operative_part" not in [n["kind"] for n in out["node"]]
