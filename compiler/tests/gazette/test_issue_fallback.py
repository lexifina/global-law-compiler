"""Single-block fallbacks: evidence has to be on the page."""
import pytest
from compiler.tests.gazette.test_absorption import rows, bundle, rec, all_pass
from compiler.tests.gazette.test_jorf_boundaries import HEADER, PAIR


@pytest.mark.parametrize('mast', [
    'Bundesgesetzblatt\nTeil II\nNr. 27, ausgegeben am 4.Juli 1980',
    'Bundesgesetzblatt ”\n\nTeil I\n\n1961 Ausgegeben zu Bonn am 1. Juli 1961 Nr. 32',
    'Bundesgesetzblatt\nTeil I          Z 1997 A\n1966 Ausg·egeben zu Bonn am 16. August 1966 Nr. 36',
    'Bundesgesetzblatt\n\nTeil I Z21998A\n\n1969 Ausgegeben zu Bonn am 16. August 1969 Nr. 52',
])
@pytest.mark.parametrize('columns', [True, False])
def test_issue_before_contents(mast, columns):
    note = 'columns interleaved.' if columns else 'Text: Seite 1.'
    text = ('# Gesetz\n\n- Fundstelle: BGBl.\n\n## Text\n\n' + note + '\n\n<!-- Seite 1 -->\n481\n' + mast +
            '\nTag    Inhalt      Seite\n1.1.69 Gesetz\nVerordnung\nauf Grund der §§ 4 und 5.')
    out = rows(text)
    assert any(k == 'furniture' and mast in t and 'Gesetz' not in t for k, t in out)
    assert any('Verordnung' in t and k == 'provision' for k, t in out)


def test_mention_alone_not_a_title_sheet():
    text = '# Gesetz\n\nFundstelle:\nBundesgesetzblatt\nTeil II\nNr. 7\nTag Inhalt Seite\nText.'
    assert not any(k == 'furniture' for k, t in rows(text))


@pytest.mark.parametrize('label', ['Article 1', 'Article 1er', 'Article unique'])
def test_only_number_before_attached_schedule(label):
    text = HEADER + 'Le Conseil,\n\nDécide :\n\n## ' + label + '\n\nDispositions.\n\n## Article Annexe\n\nTableau.'
    out = rows(text)
    assert ('provision', '## ' + label + '\n\nDispositions.') in out
    assert ('annex', '## Article Annexe\n\nTableau.') in out
    assert any('Décide :' in t and k == 'preamble' for k, t in out)


def test_empty_publisher_article_and_actual_label():
    data = (HEADER + 'Arrête :\n\n## Article\n\nArt. 7. - Le délai est prolongé.\n\n## Article Annexe\n\nTableau.').encode()
    b, _ = bundle([(rec('sample'), data)])
    all_pass(b)
    assert [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'provision'] == ['Art. 7.']


@pytest.mark.parametrize('caption', ['ANNEXE II', 'ANNEXE', 'ANNEXE III (*)'])
def test_publisher_wrapper_introducing_annex(caption):
    block = '## Article\n\n' + caption + '\n\nPrescriptions.'
    assert ('annex', block) in rows(PAIR + block)


def test_enumeration_in_following_article():
    article = 'Điều 8. Phương pháp\n1. Điểm.\n2. Xếp loại như sau:\na) Nội dung.'
    out = rows('# NGHỊ ĐỊNH\n## Điều 7. Phạm vi\nNội dung.\n' + article + '\n## Điều 9. Quy định\nNội dung.')
    assert ('provision', article) in out
