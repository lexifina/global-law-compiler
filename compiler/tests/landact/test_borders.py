"""Terminal offices, chapter runs, and facing-text witnesses."""
import pytest
from compiler.tests.landact.test_display import parts


@pytest.mark.parametrize('close', [
    'Przewodniczący Rady\n\nXx Yyy',
    'Przewodnicząca Rady Gminy\n\nXxx Yyy',
    ' ' * 77 + 'Przewodniczący Rady\n' + ' ' * 75 + 'Miejskiej\n' + ' ' * 75 + 'Xxx Yyy',
    'Vila do Mar, SC, 1 de junho de 2020.\n\nXXX YYYY\n\nPrefeito Municipal',
    'Vila do Mar – SC em 1 de junho de 2020.\n\nXXX YYYY\nPrefeita Municipal',
    'Publique-se.\n\nXXX YYYY\n\nPREFEITO MUNICIPAL',
])
def test_signoff(close):
    p = parts('# Law\n\n## § 1.\nText.\n\n## § 2.\nAplica.\n\n' + close)
    assert any(k == 'furniture' and x.startswith(close.strip().split('\n')[0]) for k, x in p)


def test_role_in_sentence():
    p = parts('# Law\n\n## § 1.\nWykonuje zadania.\n\nPrzewodniczący Rady\nprzedstawia raport.\n\n## § 2.\nTekst.')
    assert any(k == 'provision' and 'przedstawia' in x for k, x in p)


@pytest.mark.parametrize('head', ['Rozdział 1.\nUstalenia ogólne.', 'Rozdział 2\n2\nZasady udzielenia\nobniżek godzin',
                                  'Rozdział IV\nPrzepisy końcowe:', '4. Protokoły kontroli'])
def test_polish_chapter(head):
    p = parts('# Law\n\n## § 1.\n19. Ustala się.\n20. Sprawa.\n' + head + '\n\n## § 2.\nTekst.')
    assert ('heading', head) in p


def test_no_citation_heading():
    p = parts('# Law\n\n## § 1.\nTraci moc uchwała Nr XXIX/101/03\n\nRady Gminy w sprawie.\n## § 2.\nTekst.')
    assert not any(k == 'heading' and 'Traci' in x for k, x in p)


def test_appendix_run():
    p = parts('# Regulation\n\n## Pasal 1\nText.\n\n## Pasal 2\nKepala.\n\n' + '\n\n'.join(
        'LAMPIRAN ' + a + ' : PERATURAN BUPATI\nNOMOR : 1 TAHUN 2000\nTabel.' for a in ('I', 'II')))
    assert sum(k == 'annex' for k, x in p) == 2


def test_list_not_appendix():
    p = parts('# Regulation\n\n## Pasal 1\nText.\n\n## Pasal 2\nTerdiri dari\nLAMPIRAN I : Daftar.\nLAMPIRAN II : Tabel.')
    assert not any(k == 'annex' for k, _ in p)


def test_columns_in_print_issue():
    text = ('Zasady przyznawania świadczeń i opłat'.ljust(63) + 'wartość świadczenia nie przekracza\n') * 32
    p = parts('# Journal\n\n## § 1.\nUstala się.\n' + text + '## § 2.\nTraci moc uchwała'.ljust(70) + '§ 6. Tracą moc uchwały.\n')
    assert any(k == 'unparsed' and '§ 6.' in x for k, x in p)
    assert not any(k == 'provision' and 'wartość' in x for k, x in p)


@pytest.mark.parametrize('word', ['Artigo Unico', 'Artigo único', 'Artigo unico'])
def test_sole_marked_after_decree(word):
    p = parts('# Decreto\n\nDECRETO Nº 1\nObjeto da lei.\n\nHei por bem ordenar o seguinte:\n\n' + word + '. Entra em vigor.')
    assert ('provision', word + '. Entra em vigor.') in p
    assert ('enacting_words', 'Hei por bem ordenar o seguinte:') in p
    assert any(k == 'preamble' and 'Objeto da lei' in x for k, x in p)


def test_not_a_sole_article():
    p = parts('# Decreto\n\nArtigo único da Lei anterior modificado.\n\nContinua.')
    assert not any(k == 'enacting_words' for k, _ in p)


@pytest.mark.parametrize('close', [
    'GIVEN under my Official Seal, this 1st day of June, 2000.\nOffice.',
    'GIVEN under the Official Seal of the Minister for Health,\n1 July 2000.\nOffice.',
    'KT. BỘ TRƯỞNG\nTHỨ TRƯỞNG\nOffice', 'TM. CHÍNH PHỦ\nTHỦ TƯỚNG\nOffice',
    'Nơi nhận:\n- Chính phủ;\nOffice', 'Ausgefertigt:\nAmt, den 6. Januar 2000',
    'Ditetapkan di Kota\npada tanggal 1 Juli 2000\nOffice',
    'Diundangkan di Kota\npada tanggal 1 Juli 2000\nOffice',
    'Przewodniczący Rady\n\nmgr Xxx Yyy',
    'Przewodniczący Rady Gminy\nXxx Yyy\n\nZałącznik Nr 1 do uchwały\n' + 'X.\n'*25,
])
def test_office(close):
    p = parts('# Law\n\n## § 1.\nText.\n\n## § 2.\nAplica.\n\n' + close)
    assert any(k == 'furniture' and x.startswith(close.split('\n')[0]) for k, x in p)


def test_seal_followed_by_note():
    p = parts('# Law\n\n## § 1.\nText.\n## § 2.\nApplies.\nGIVEN under my Official Seal, this 1 May 2000.\nOffice.\n\nEXPLANATORY NOTE\nNot part of the order.')
    assert ('heading', 'EXPLANATORY NOTE') in p and ('note', 'Not part of the order.') in p


def test_seal_reference():
    p = parts('# Law\n\n## § 1.\nText.\n## § 2.\nThis is\nGIVEN under clause 12.\nAusgefertigt ist das Papier.')
    assert any(k == 'provision' and 'Ausgefertigt' in x and 'GIVEN' in x for k, x in p)


def test_multiple_titles_after_wrapping():
    p = parts('# Law\n\n## § 1.\n19. Ustala się\nw mieście.\n20. Sprawa.\n4. Protokoły kontroli\n## § 2.\nTekst.\nRozdział 2.\nUstalenia.\nI.            Zasady ogólne.\n## § 3.\nTekst.')
    assert sum(k == 'heading' and x.startswith(('4.', 'Rozdział')) for k, x in p) == 2
