"""Numbered markdown headings that open provisions (F1, wave 2). Bodies are excerpts of land-act documents
that the 2,000-document sample at 8e037c0d held as one provision, or whose next provision heading sat inside
the provision before it; the controls are excerpts whose inner headings are not provisions."""
import pytest
from .test_ordinals import read


def provisions(rows):
    return [(l, s.split('\n')[0]) for k, l, s in rows if k == 'provision']


# l:me-niksic/acts/regulation/2026/585.md: three articles held as one provision
NIKSIC = ('585.\nНа основу члана 2 Закона о локалним комуналним таксама, Скупштина општине донијела је\nОДЛУКУ\n'
          'о измјенама Одлуке о локалним комуналним таксама\n'
          '## Члан 1\nУ Одлуци о локалним комуналним таксама члан 9 мијења се и гласи:\n'
          '„Висина локалне комуналне таксе утврђује се према зонама.”\n'
          '## Члан 2\nУ таксеној тарифи, Тарифни бр. 1 и 2 мијењају се и гласе:\n- I и II зона 13,00;\n'
          '## Члан 3\nОва одлука ступа на снагу осмог дана од дана објављивања.')


def test_whole_act_cyrillic_articles():
    rows = read('l:me-niksic', NIKSIC)
    assert provisions(rows) == [('Члан 1', '## Члан 1'), ('Члан 2', '## Члан 2'), ('Члан 3', '## Члан 3')]
    assert [s.split('\n')[0] for k, _, s in rows if k == 'preamble'] == ['585.']


# l:sk-poprad/acts/dodatok/2010/1-2010-f946c410b28b.md
POPRAD = ('Doplnok č. 1/2010 zo dňa 29. 9. 2010, ktorým sa vyhlasuje zmena\n\n'
          'Mestské zastupiteľstvo mesta Poprad vydáva tento doplnok.\n\n\n'
          '## Článok 1\n\nČlánok 1\n\n1. Vyhlasuje sa zmena a doplnok záväznej časti Územného plánu.\n\n'
          '## Článok 2\n\nČlánok 2\n\nDokumentácia je uložená na Mestskom úrade.\n\n'
          '## Článok 3\n\nČlánok 3\n\nTento doplnok nadobúda účinnosť 15. dňom od vyvesenia.')


def test_whole_act_clanok():
    assert [l for l, _ in provisions(read('l:sk-poprad', POPRAD))] == ['Článok 1', 'Článok 2', 'Článok 3']


# s:ms-montserrat/acts/act/1921/10.01-local-constables-act.md: the print layout caption / '## N.' / 'N. text'
# belongs to the corroborated readers (series.paired_sections); this module does not read it
MONTSERRAT = ('Short title\n\n## 1.\n          1. This Act may be cited as the Local Constables Act.\n'
              '     Interpretation\n\n## 2.\n          2. In this Act—\n'
              '     “local constable” means a constable appointed and acting under this Act.\n')


def test_print_layout_left_to_corroborated_readers():
    from compiler.frontends.common import md_split
    assert md_split.whole(MONTSERRAT.split('\n'), 0, lambda t: False) is None


# l:de-meersburg/acts/ortsrecht/2003/70bcd66b627e05c3.md: roman sections, sub-numbered 'IX.I.' stays inside
MEERSBURG = ('Stadt Meersburg,\nHaus- und Badeordnung\n\n## I. Zweckbestimmung\nDie Haus- und Badeordnung dient der '
             'Sicherheit.\n\n## II. Allgemeines\nDie Badeordnung ist verbindlich.\n\n'
             '## III. Besondere Bestimmungen für den Saunabereich\nIm Saunabereich gilt:\n\n## III.I. Allgemeines\n'
             'Ruhe ist zu wahren.\n\n## IV. Inkrafttreten\nDiese Ordnung tritt am 1. Mai 2003 in Kraft.')


def test_whole_act_roman_sections():
    p = provisions(read('l:de-meersburg', MEERSBURG))
    assert [l for l, _ in p] == ['I', 'II', 'III', 'IV']


# l:py-asuncion/acts/ordenanza/2024/132.md: the heading of article 6 inside article 5
ASUNCION = ('ORDENANZA N° 132/24\n\nLA JUNTA MUNICIPAL DE LA CIUDAD DE ASUNCION\n\nORDENA:\n\n'
            '## Art. 4° -\nEstablecer las tasas conforme a la Ley N° 3.966/10 Orgánica Municipal.\n\n'
            '## Art. 5° -\nQuedan comprendidas escuelas, colegios y universidades privadas, depósitos y afines.\n'
            '## Art, 6° -\nQuedan comprendidas las industrias en general.\n\n'
            '## Art. 7° -\nLas empresas que presten servicios dentro del Municipio de Asunción.')


def test_missed_heading_continues_count():
    labels = [l for l, _ in provisions(read('l:py-asuncion', ASUNCION))]
    assert [l.rstrip('°') for l in labels[-4:]] == ['Art. 4', 'Art. 5', 'Art, 6', 'Art. 7']


@pytest.mark.parametrize('six', ['## Art, 9° -', '## Art,    6° -', '## Art, 6° de la Ley'])
def test_uncorroborated_heading_stays(six):
    # out of count, a padded print marker, a reference read on in lower case
    labels = [l for l, _ in provisions(read('l:py-asuncion', ASUNCION.replace('## Art, 6° -', six)))]
    assert len(labels) == len(provisions(read('l:py-asuncion', ASUNCION))) - 1


# l:br-balneario-arroio-do-silva/acts/decreto/2021/177.md: '## § 1' are paragraphs of article 1
BR = ('Decreto n° 177, de 02 de agosto de 2021.\n\nD E C R E T A:\n\n## Art. 1\nFica instituído o programa.\n'
      '## § 1\nO programa será coordenado pela Secretaria.\n## § 2\nOs recursos serão próprios.\n'
      '## Art. 2\nEste Decreto entra em vigor na data de sua publicação.')


def test_paragraph_headings_stay_in_article():
    assert [l for l, _ in provisions(read('l:br-balneario-arroio-do-silva', BR))] == ['Art. 1', 'Art. 2']


# l:de-bad-bevensen/acts/satzung/2020/10fbe1807e11.md: a quoted new § 3a inside an amending article
BEVENSEN = ('Satzung zur Änderung der Satzung\n\n## Artikel 1\nDie Satzung wird wie folgt geändert:\n\n'
            '## Artikel 2\nNach § 3 wird folgender § 3a eingefügt:\n\n## § 3a\nBesonderer wirtschaftlicher Vorteil.\n\n'
            '## Artikel 3\nDiese Satzung tritt am Tage nach ihrer Bekanntmachung in Kraft.')


def test_quoted_section_stays_in_amending_article():
    assert [l for l, _ in provisions(read('l:de-bad-bevensen', BEVENSEN))] == ['Artikel 1', 'Artikel 2', 'Artikel 3']


@pytest.mark.parametrize('body', [
    # a promulgating law followed by the law it enacts, both counting from 1, without an annex line
    '## 1-modda. Qonun qabul qilinsin.\n\n## 2-modda. Kuchga kiradi.\n\n## 1-modda. Maqsad\nMatn.\n\n## 2-modda. Qonunchilik\nMatn.',
    # one numbered heading is no count
    'THE CORPORATION OF THE CITY OF BRAMPTON\n\n## Section 1\nThe by-law is amended.',
    # chapters are divisions, not provisions
    '## Chapter 1\nGeneral.\n\n## Chapter 2\nSpecial.',
    # page numbers carry no stop
    'Text of the act.\n\n## 72\n\nMore text.\n\n## 73\n\nEnd.',
])
def test_no_count_no_split(body):
    rows = read('l:xx-example', body)
    assert len([k for k, _, _ in rows if k == 'provision']) <= 1
