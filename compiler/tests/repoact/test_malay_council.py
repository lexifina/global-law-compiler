"""Two by-law page layouts: stacked marginalia or preposed titles."""
import pytest
from .test_shared_boundaries import _nodes


UNIT = 'l:my-seberang-perai'
FIRST = 'Seperti berikut:\n\nBahagian I\n\nPERMULAAN\n\nTajuk ringkas\n\n## Rule 1.\n\n1.\n'
SECOND = '\n\n## Rule 2.\n\n2.\n'


@pytest.mark.parametrize('date', ['Bertarikh pada 18hb Ogos, 1975.', 'Dibuat pada 22 Mei 2020',
                                  'Diperbuat pada 29hb April 1993.\nDisahkan pada 20 Mei 1993.'])
def test_parts_and_execution(date):
    text = (FIRST + '(1) Peruntukan.\n\nLarangan kenderaan\nmotor' + SECOND +
            'Tamat.\n\nJadual Pertama\n[Perenggan 4]\nFI\n\nJadual Kedua\nBorang 1\n'
            'Bertarikh pada ..... hari\n\n' + date)
    nn, stats = _nodes(text, UNIT, lang='ms')
    assert stats['provisions'] == 2 and stats['annexes'] == 2
    assert [s for n, s in nn if n['kind'] == 'heading'] == [
        'Bahagian I\n\nPERMULAAN', 'Tajuk ringkas', 'Larangan kenderaan\nmotor']
    assert [n['label_raw'] for n, _ in nn if n['kind'] == 'annex'] == ['Jadual Pertama', 'Jadual Kedua']
    assert [s for n, s in nn if n['kind'] == 'furniture'] == [date]


def test_marginalia_after_repeated_number():
    text = ('Seperti berikut:\n\n## Rule 1.\n\n1.\nNama,\npemakaian\n\nPeruntukan.' +
            SECOND + 'Kuasa\nuntuk\nmeng-\nkompaun\n\n(1) Yang Dipertua.')
    nn, stats = _nodes(text, UNIT, lang='ms')
    assert stats['provisions'] == 2
    assert [s for n, s in nn if n['kind'] == 'heading'] == [
        'Nama,\npemakaian', 'Kuasa\nuntuk\nmeng-\nkompaun']
    assert [len(n['segments']) for n, _ in nn if n['kind'] == 'provision'] == [2, 2]


def test_reference_not_schedule_or_caption():
    text = FIRST + 'Adalah menjadi satu kesalahan bagi sesiapa\nyang menjalankan perniagaan.' + SECOND
    text += 'Jadual “A” Undang-undang Kecil ini.\nBertarikh pada .... hari.'
    nn, _ = _nodes(text, UNIT, lang='ms')
    assert len([s for n, s in nn if n['kind'] == 'heading']) == 2
    assert not any(n['kind'] in ('annex', 'furniture') for n, _ in nn)
    other, _ = _nodes(text + '\nBertarikh pada 18hb Ogos 1975.', 'l:my-other', lang='ms')
    assert not any(n['kind'] in ('annex', 'furniture', 'heading') for n, _ in other)


def test_nominal_relative_clause_in_part_title():
    text = FIRST + 'Peruntukan.\n\nBahagian II\n\nKOMPAUN\n\nKesalahan yang boleh dikompaun'
    nn, _ = _nodes(text + SECOND + 'Tamat.', UNIT, lang='ms')
    assert [s for n, s in nn if n['kind'] == 'heading'][-2:] == [
        'Bahagian II\n\nKOMPAUN', 'Kesalahan yang boleh dikompaun']
