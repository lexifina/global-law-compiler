"""Indonesian preamble over several pages: page numbers and the running letterhead are furniture beside the
preamble, never inside it or under it (FX16, 18 Dec 2026; FX2 272b28f5 redone without breaking C02)."""
from .test_adapter import rec, all_pass
from .test_corekeys import build
from .test_ie_fx2 import texts

ID_FRONT = '---\ntitle: "Peraturan Pemerintah Nomor 27 Tahun 1992"\njurisdiction: "ID"\n---\n'
BODY = ('\n\nMEMUTUSKAN:\n\nMenetapkan : PERATURAN PEMERINTAH TENTANG PENYERTAAN MODAL.\n\nBAB I\n\nKETENTUAN UMUM\n\n'
        '## Pasal 1\n\nNegara melakukan penyertaan modal ke dalam modal saham perusahaan.\n\n'
        '## Pasal 2\n\nPeraturan Pemerintah ini mulai berlaku pada tanggal diundangkan.\n')


def tree(text, unit='2:id-state-secretariat-national-regulations'):
    b, _ = build([(rec('acts/peraturan-pemerintah/1992/pp-27-1992', unit=unit), text.encode())])
    all_pass(b)                      # C02_content_model and C02_roles included
    return list(b.rows('node'))


def pages(head):
    return ID_FRONT + head + (
        'PERATURAN PEMERINTAH REPUBLIK INDONESIA\nNOMOR 27 TAHUN 1992\n\nTENTANG\n\nPENYERTAAN MODAL\n\n'
        'DENGAN RAHMAT TUHAN YANG MAHA ESA\n\nPRESIDEN REPUBLIK INDONESIA,\n\n'
        'Menimbang : a. bahwa dalam rangka memperkuat struktur permodalan perusahaan perseroan\n'
        'perlu melakukan penyertaan modal negara;\n\n\n-2-\n\n\n'
        'b. bahwa berdasarkan pertimbangan sebagaimana dimaksud dalam huruf a perlu menetapkan\n'
        'Peraturan Pemerintah tentang Penyertaan Modal;\n\n'
        'Mengingat : 1. Pasal 5 ayat (2) Undang-Undang Dasar 1945;\n\n'
        'SK No 124955 A\n\n                    FRESIDEN\n                REPUBLIK INDONESIA\n\n-3-\n\n'
        '2. Undang-Undang Nomor 9 Tahun 1969 tentang Bentuk-bentuk Usaha Negara;\n\n'
        '                    PRESIDEN\n                REPUBLIK INDONESIA\n\n-4-\n\n'
        '3. Undang-Undang Nomor 1 Tahun 1995 tentang Perseroan Terbatas;' + BODY)


def test_page_numbers_and_letterhead_in_the_preamble_are_furniture_beside_it():
    text = pages('SALINAN\n\n                    PRESIDEN\n                REPUBLIK INDONESIA\n\n')
    rows = tree(text)
    furn = [' '.join(t.split()) for t in texts(rows, text, 'furniture')]
    assert {'-2-', '-3-', '-4-', 'SK No 124955 A FRESIDEN REPUBLIK INDONESIA',
            'PRESIDEN REPUBLIK INDONESIA'} <= set(furn), furn
    [pre] = [n for n in rows if n['kind'] == 'preamble']
    words = texts(rows, text, 'preamble')[0]
    assert '-2-' not in words and 'FRESIDEN' not in words and 'SK No' not in words
    assert 'perlu melakukan penyertaan modal negara;' in words and '3. Undang-Undang Nomor 1 Tahun 1995' in words
    assert all(s[3] is None for s in pre['segments']) and len(pre['segments']) == 4
    # the page lines hang beside the preamble, never under it (a preamble is a container)
    assert not [n for n in rows if n.get('parent_key') == pre['node_key']]
    # the letterhead heading the first page stays the head of the preamble, as printed
    assert words.lstrip().startswith('SALINAN') and 'PRESIDEN\n                REPUBLIK INDONESIA\n\nPERATURAN' in words


def test_the_first_page_letterhead_without_a_copy_stamp_stays_in_the_preamble():
    text = pages('                    PRESIDEN\n                REPUBLIK INDONESIA\n\n')
    rows = tree(text)
    assert texts(rows, text, 'preamble')[0].lstrip().startswith('PRESIDEN')
    assert 'REPUBLIK INDONESIA' not in [t.strip() for t in texts(rows, text, 'furniture')]


def test_a_year_of_a_cited_law_alone_on_its_line_stays_in_the_preamble():
    w = lambda *x: '\n\n'.join(x)
    text = ID_FRONT + ('BUPATI GROBOGAN\n\nPERATURAN DAERAH KABUPATEN GROBOGAN\nNOMOR 5 TAHUN 2016\n\nTENTANG DESA\n\n'
                       'Mengingat : 1. ' + w('Undang-Undang', 'Nomor', '6', 'Tahun', '2014', 'tentang', 'Desa;') + '\n'
                       '2. ' + w('Undang-Undang', 'Nomor', '9', 'Tahun', '2015', 'tentang', 'Perubahan;') + '\n'
                       '3. Peraturan Pemerintah Nomor 43 Tahun\n\n\n-2-\n\n\n2014 tentang Peraturan Pelaksanaan;' + BODY)
    rows = tree(text, unit='l:id-grobogan')
    furn = [t.strip() for t in texts(rows, text, 'furniture')]
    assert '-2-' in furn and not {'2014', '2015'} & set(furn)


def test_the_first_page_number_heading_the_preamble_is_furniture_before_it():
    text = pages('-1-\n\n')
    rows = tree(text)
    furn = [t.strip() for t in texts(rows, text, 'furniture')]
    assert furn[:1] == ['-1-'] and '-2-' in furn
    assert texts(rows, text, 'preamble')[0].lstrip().startswith('PERATURAN PEMERINTAH')
