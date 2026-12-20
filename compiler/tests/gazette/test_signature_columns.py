"""Signature boundaries and mixed-column text must survive as separate source spans."""
import pytest

from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec


LV = ('---\nlanguage: lv\n---\n<div class="docContent">\n'
      '<p class="lik_noteik">Ministru kabineta noteikumi Nr. 91</p>'
      '<p class="lik_dat">Datums</p><h3 align="CENTER">Virsraksts</h3>'
      '<p class="lik_izd">Izdoti<br>pamats</p>')
SIG = '<p class="lik_paraksts">Ministrs</p>'


@pytest.mark.parametrize('sep', ['', '\n\n'])
def test_lv_mixed_markup(sep):
    pars = ['<p>1. Saturs.</p>', '<p>2. Saturs.</p>']
    h = '<h4>I. Daļa</h4>'
    appendix = '<p>Pielikums</p><table><tr><td>1.</td></tr></table>'
    out = rows(LV + sep.join([h, *pars, SIG, SIG, appendix]) + '</div>')
    assert [s for k, s in out if k == 'signature'] == [SIG, SIG]
    assert ('heading', h) in out and ('heading', '<h3 align="CENTER">Virsraksts</h3>') in out
    assert [s for k, s in out if k == 'provision'] == pars
    assert any(k == 'annex' and s.startswith(appendix) for k, s in out)


def test_lv_amendment_and_signature():
    text = '<p>Izdarīt grozījumus:</p><p>"1. Saturs."</p>'
    out = rows(LV + text + SIG + '<div style="clear:both;"></div></div>')
    assert ('signature', SIG) in out
    assert [s for k, s in out if k == 'provision'] == [text]


VN = '# NGHỊ ĐỊNH\n\nĐiều 1. Quy định\n\nĐiều 2. Thi hành.\n'


@pytest.mark.parametrize('sig', ['TM. CHÍNH PHỦ\nTHỦ TƯỚNG', 'TM. CHÍNH PHỦ\nKT. THỦ TƯỚNG\nPHÓ THỦ TƯỚNG',
                                 'KT. BỘ TRƯỞNG\nTHỨ TRƯỞNG', 'BỘ TRƯỞNG', 'KT. THỐNG ĐỐC\nPHÓ THỐNG ĐỐC'])
def test_vn_signing_block(sig):
    block = sig + '\n\nA B C'
    out = rows(VN + block + '\n\n22\nQUY ĐỊNH\nTài liệu')
    assert ('signature', block) in out
    assert ('provision', 'Điều 2. Thi hành.') in out
    assert out[-1] == ('note', '22\nQUY ĐỊNH\nTài liệu')


def test_vn_multiple_blocks_preserve_annex():
    block = 'BỘ TRƯỞNG\nA B C'
    out = rows(VN + block + '\nĐiều 3. Thi hành.\n' + block + '\nPhụ lục I\nTài liệu')
    assert out.count(('signature', block)) == 2
    assert ('annex', 'Phụ lục I\nTài liệu') in out


def test_no_signature_for_vn_references():
    assert not any(k == 'signature' for k, _ in rows(VN + 'a) BỘ TRƯỞNG\nBỘ TRƯỞNG\nquy định chi tiết.'))


BG = ('# Gesetz\n\n- Fundstelle: BGBl. I\n\n## Text\n\n'
      'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')


@pytest.mark.parametrize('first, second, gap', [('Artikel 1', 'Artikel 2', '\nText.   '), ('§1', '§2', '      ')])
def test_mixed_column_body_and_lead(first, second, gap):
    lead = 'Auf Grund ...        Das Gesetz wird'
    text = 'Rechte und Pflichten\nSatz.'
    data = (BG + lead + '\n' + first + gap + text + '\n' + second + '\nText.').encode()
    b, _ = bundle([(rec('sample'), data)])
    all_pass(b)
    assert ('provision', first) in rows(data.decode())
    assert [data[a:e].decode() for n in b.rows('node') if n['kind'] == 'note' and n['quality'] == 'parse_partial'
            for _, a, e, *_ in n['segments']] == [lead, (gap + text).strip()]


def test_lead_ends_at_next_mixed_page():
    lead = '<!-- Seite 1 -->\nInhaltsübersicht\nText.'
    page = '<!-- Seite 2 -->\nAuf Grund des Gesetzes      Die Änderungen'
    out = rows(BG + lead + '\n\n' + page + '\n§1\nText.\n§2\nEnde.')
    assert ('note', lead) in out and ('note', page) in out


def test_lv_number_in_quoted_amendment_is_not_a_new_point():
    text = '<p>1. Izdarīt grozījumus:</p><p>"1. Saturs.</p><p>2. Saturs."</p>'
    last = '<p>2. Saturs.</p>'
    out = rows(LV + text + last + SIG + '</div>')
    assert [s for k, s in out if k == 'provision'] == [text, last]


def test_vn_annex_signature():
    sig = 'KT. BỘ TRƯỞNG\nTHỨ TRƯỞNG\nA B C'
    out = rows(VN + 'Phụ lục I\nTài liệu\n' + sig)
    assert out[-2:] == [('annex', 'Phụ lục I\nTài liệu'), ('signature', sig)]
