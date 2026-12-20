"""Irish closing after the last schedule; Indonesian years of cited laws are no page numbers (FX1c, 18 Dec 2026)."""
from .test_adapter import rec, all_pass
from .test_corekeys import build
from .test_ie_fx2 import FRONT, emit, texts


def test_seal_signer_and_note_after_the_last_schedule_leave_it():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nThe Minister, in exercise of the powers conferred on him, hereby orders as follows:\n\n'
                    '## 1.\n\n1. This Order may be cited as the Test Order, 1990.\n\n## 2.\n\n'
                    '2. The roads in the Schedule are specified.\n\nSCHEDULE\n\nThe road from Naas to Kilcullen.\n\n'
                    'The road from Athy to Carlow.\n\n'
                    'GIVEN under my Official Seal, this 22nd day of February, 1990.\n\nMICHAEL SMITH,\n\nMinister for Test.\n\n'
                    'EXPLANATORY NOTE.\n\nThis Order specifies roads.\n')
    rows = emit(text)
    ann = texts(rows, text, 'annex')
    assert len(ann) == 1 and ann[0].rstrip().endswith('Athy to Carlow.')
    assert any(t.startswith('GIVEN under my Official Seal') and t.rstrip().endswith('Minister for Test.')
               for t in texts(rows, text, 'furniture'))
    assert any(t.startswith('EXPLANATORY NOTE.') for t in texts(rows, text, 'note'))


def test_a_form_dated_with_blanks_stays_in_the_schedule():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nThe Minister, in exercise of the powers conferred on him, hereby orders as follows:\n\n'
                    '## 1.\n\n1. This Order may be cited as the Test Order, 1990.\n\n## 2.\n\n'
                    '2. An application shall be in the form in the Schedule.\n\nSCHEDULE\n\nFORM OF APPLICATION\n\n'
                    'Name of applicant:\n\nDated this ........ day of ........, 19....\n\nSignature:\n')
    rows = emit(text)
    ann = texts(rows, text, 'annex')
    assert len(ann) == 1 and ann[0].rstrip().endswith('Signature:')


ID_FRONT = '---\ntitle: "Peraturan Daerah Nomor 5 Tahun 2016"\njurisdiction: "ID"\n---\n'


def test_a_year_of_a_cited_law_laid_out_alone_is_no_page_number():
    words = lambda *w: '\n\n'.join(w)
    text = ID_FRONT + ('BUPATI GROBOGAN\n\nPERATURAN DAERAH KABUPATEN GROBOGAN\nNOMOR 5 TAHUN 2016\n\nTENTANG DESA\n\n'
                       'MEMUTUSKAN:\n\nMenetapkan : PERATURAN DAERAH TENTANG DESA.\n\nBAB I\n\nKETENTUAN UMUM\n\n'
                       '## Pasal 1\n\nPeraturan Daerah ini berpedoman pada:\n'
                       'a. ' + words('Undang-Undang', 'Nomor', '6', 'Tahun', '2014', 'tentang', 'Desa;') + '\n'
                       'b. ' + words('Undang-Undang', 'Nomor', '9', 'Tahun', '2015', 'tentang', 'Perubahan', 'Kedua;') + '\n'
                       'c. ' + words('Undang-Undang', 'Nomor', '11', 'Tahun', '2016', 'tentang', 'Pengampunan', 'Pajak;') + '\n'
                       'd. Peraturan Pemerintah Nomor 43 Tahun\n\n\n-2-\n\n\n2014 tentang Peraturan Pelaksanaan.\n\n'
                       '## Pasal 2\n\nPeraturan Daerah ini mulai berlaku pada tanggal diundangkan.\n')
    b, _ = build([(rec('acts/perda/2016/5', unit='l:id-grobogan'), text.encode())])
    all_pass(b)
    furn = [t.strip() for t in texts(list(b.rows('node')), text, 'furniture')]
    assert not {'2014', '2015', '2016'} & set(furn)
