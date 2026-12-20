"""Number runs corroborated by the displays and the closing record."""
import pytest
from .test_shared_boundaries import _nodes


def read(text, unit='n:lv', lang='lv'):
    rows, _ = _nodes(text, unit=unit, lang=lang)
    return [(n['kind'], n.get('label_raw'), t) for n, t in rows]


def test_display_parts_and_exhibits():
    rows = read('Vienojas:\nI DAĻA\n1.pants\nPrincipi\nSaturs.\nII DAĻA\n'
                '2. pants\nSaturs.\n3. pants\nSaturs.\n1. pielikums\nTabula.\n'
                '2. pielikums\nPiemērs.\n______________\n¹ Piezīme.')
    assert [k for k, _, _ in rows] == ['preamble', 'heading', 'provision', 'heading',
                                       'provision', 'provision', 'annex', 'annex', 'note']
    assert [l for k, l, _ in rows if k == 'provision'] == ['1.pants', '2. pants', '3. pants']
    assert rows[2][-1].endswith('Saturs.') and rows[-2][-1].endswith('Piemērs.')


@pytest.mark.parametrize('end', ['To apliecinot, apakšā parakstījušies pārstāvji.',
                                  'PARAKSTĪTS Rīgā 2024. gada 1. martā.',
                                  'Apliecinot iepriekš minēto, personas parakstīja līgumu.'])
def test_chapter_title_and_execution(end):
    rows = read('I nodaļa\nPrasības\n1. pants\nNorma.\nII nodaļa\nCiti noteikumi\n'
                '2.pants\nNorma.\n' + end + '\nLatvijas Republikas vārdā')
    assert [row[0] for row in rows] == ['heading', 'provision', 'heading', 'provision', 'furniture']
    assert rows[0][-1] == 'I nodaļa\nPrasības' and rows[-1][-1].startswith(end)


@pytest.mark.parametrize('other', ['1. pants', '3.pants', '2. panta noteikumi', '2.pants minēts'])
def test_not_corroborated(other):
    rows = read('Piemērs\n1.pants\nNorma.\n' + other + '\nPiemērs.')
    assert not [l for k, l, _ in rows if k == 'provision' and l]


@pytest.mark.parametrize('sig', ['Leeuwarden, 26 januari 2021,\nA., voorzitter\nB., secretaris.',
                                 'Aldus vastgesteld in de vergadering.\nVoorzitter A.\nSecretaris B.'])
def test_execution_exhibit_and_commentary(sig):
    rows = read('Artikel 1\nInhoud.\nArtikel 2 Citeertitel\nSlot.\n' + sig +
                '\nBijlage 1 Rankingscriteria\n|\nCriterium\nToelichting bij de regeling\nOpmerking.',
                's:nl-fr', 'nl')
    assert [k for k, _, _ in rows][-3:] == ['furniture', 'annex', 'note']
    assert rows[-3][-1] == sig and rows[-2][1] == 'Bijlage 1'


def test_cross_reference_only():
    rows = read('Artikel 1\nInhoud.\nArtikel 2\nBijlage 1 hoort hierbij.\nSlot.', 's:nl-fr', 'nl')
    assert not any(k == 'annex' for k, _, _ in rows)


@pytest.mark.parametrize('labels', [('1', '11', '111'), ('1', '2', '3')])
def test_printed_abbreviations_not_repaired(labels):
    a, b, c = ['Άρθρ.' + x for x in labels]
    rows = read('ΝΟΜΟΣ\n' + a + '.-Αρχή.\nΚΕΦΑΛΑΙΟ Ι ΚΑΝΟΝΕΣ\n' + b +
                '.-Σύμβαση.\n' + c + '.-Τέλος.', 'n:gr', 'el')
    assert [l for k, l, _ in rows if k == 'provision'] == [a, b, c]
    assert [t for k, _, t in rows if k == 'heading'] == ['ΚΕΦΑΛΑΙΟ Ι ΚΑΝΟΝΕΣ']


@pytest.mark.parametrize('text', [
    'Parakstīts 2001.gada 6.decembrī Rīgā divos eksemplāros.',
    'Sastādīts Strasbūrā, 1995. gada 12. oktobrī.',
    'SASTĀDĪTS Kioto tūkstoš deviņi simti deviņdesmit septītā gada jūnijā.',
    'Līgums parakstīts Rīgā 2005.gada 7.novembrī divos oriģināleksemplāros.',
    'TO APLIECINOT zemāk parakstījušies, tam attiecīgi pilnvaroti.',
    'TAM PAR APLIECINĀJUMU, apakšā parakstījušies.',
    'Apliecinot augšminēto, apakšā parakstījušies.',
])
def test_execution_variants(text):
    rows = read('1. pants\nSaturs.\n2. pants\nSaturs.\n' + text)
    assert rows[-1] == ('furniture', None, text)


@pytest.mark.parametrize('text', ['Parakstīts dokuments ir derīgs.', 'Parakstīts Līgums ir derīgs.'])
def test_ordinary_agreement_body(text):
    rows = read('1. pants\nSaturs.\n2. pants\nSaturs.\n' + text)
    assert rows[-1][0] == 'provision' and text in rows[-1][-1]


@pytest.mark.parametrize('text', ['1. pants\n2. pants\nNorma.', '1. pants\nNorma.\n2. pants'])
def test_index_not_series(text):
    assert not [l for k, l, _ in read(text) if k == 'provision' and l]


@pytest.mark.parametrize('tail', ['Άρθρ.1.-Αρχή.', 'Αρχή.\nΆρθρ.2.-Τέλος.'])
def test_abbreviated_not_series(tail):
    rows = read('ΝΟΜΟΣ\nΆρθρ.1.-Αρχή.\n' + tail, 'n:gr', 'el')
    assert not [l for k, l, _ in rows if k == 'provision' and l]


@pytest.mark.parametrize('label,comment', [('BIJLAGE I', 'Toelichting Openstellingsbesluit GLB'),
                                           ('Bijlage 1', 'Toelichting Investeringslijst GLB'),
                                           ('Bijlage 1', 'Toelichting behorende bij de regeling')])
def test_numbered_exhibits_with_titled_note(label, comment):
    rows = read('Artikel 1\nInhoud.\nArtikel 2\nSlot.\nAldus vastgesteld in de vergadering.\n'
                'Voorzitter A.\nSecretaris B.\n' + label + ' - Tabel\nEerste tabel.\n'
                'Bijlage 2: Criteria\nBijlage 3 bevat een verwijzing.\n' + comment + '\nUitleg.',
                's:nl-fr', 'nl')
    assert [k for k, _, _ in rows][-4:] == ['furniture', 'annex', 'annex', 'note']
    assert [l for k, l, _ in rows if k == 'annex'] == [label, 'Bijlage 2']
