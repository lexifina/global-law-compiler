import pytest
from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_jorf_boundaries import BG, FOLIO, PAIR
from compiler.tests.gazette.test_series import fm


@pytest.mark.parametrize('column', ['Inhalt', 'In h a 1 t'])
def test_noisy_joint_print_mark(column):
    mast = ('274                     Bundesgesetzblatt, Jahrgang 1970, Teil I\n'
            'B u n desgesf"tzb Ia tt\nTeil II\nNr. 11, ausgegeben am 14. März 1970')
    r = rows(BG + '<!-- Seite 1 -->\n' + mast + f'\nTag    {column}      Seite\n1.1.70 Gesetz\nEintrag.')
    assert any(k == 'furniture' and 'Teil II' in t for k,t in r)


def test_column_division():
    r = rows(BG + '§ 14\nSatz.\n§ 15\nÜberwachung\nAbschnitt 3\nDer Steuerschuldner ...\n§ 16\nSatz.')
    assert ('heading','Abschnitt 3') in r
    assert ('provision','§ 15\nÜberwachung') in r


def test_mid_page_date():
    closing = 'Berlin, den 3. April 2008\nDer Bundesminister'
    r = rows(BG + 'Bekanntmachung\nBestimmung.\n' + closing + '\n' + FOLIO + '\nWeitere Bekanntmachung.')
    assert ('signature', closing) in r


def test_notice_after_mixed_page():
    following = 'Bekanntmachung\ndes Abkommens\nüber Zusammenarbeit\nVom 25. Oktober 1989\nDas Abkommen ...'
    r = rows(BG + 'Artikel 1\nSatz.\nArtikel 2\nFin.\n' + FOLIO + '\nRest.\n' + following)
    assert any(k == 'note' and t == following for k,t in r)


def test_after_contents():
    s = ('# Gesetz\n\n- Fundstelle: BGBl.\n\n## Text\n\nText: Seite 1.\n\n<!-- Seite 1 -->\n481\n'
         'Bundesgesetzblatt\nTeil I\n1961 Ausgegeben zu Bonn am 1. Juli 1961 Nr. 32\nTag    {column}      Seite\n'
         '1.1.61 Gesetz\nGesetz über das Recht\nVom 3. Juni 1961\n'
         'Der Bundestag hat das folgende Gesetz be-\nschlossen:\nArtikel 1\nText.\nArtikel 2\nSatz.')
    assert any(k == 'preamble' and 'Der Bundestag' in t for k,t in rows(s))


def test_place_dates_around_body():
    r = rows(fm('CG') + 'Article 1. Premier.\nArticle 2. Texte.\nFait à Brazzaville, le 17 août 2011\nSignature')
    assert any(k == 'signature' and 'Fait à' in t for k,t in r)
    r = rows(PAIR + '## Article Annexe\n\nContenu.\n\nDélibéré à Paris, le 8 juin 2011\n\nSignature')
    assert any(k == 'signature' and 'Délibéré' in t for k,t in r)
