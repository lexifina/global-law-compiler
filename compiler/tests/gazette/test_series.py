from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_jorf_boundaries import HEADER, PAIR


def fm(cc):
    return f'---\njurisdiction: {cc}\n---\n'


def test_prefatory_chapter():
    s = HEADER + 'Décrète :\n\nChapitre Ier\n\nDispositions générales\n\n## Article 1\n\nCorps.'
    assert ('heading', 'Chapitre Ier\n\nDispositions générales') in rows(s)


def test_series_in_annex():
    s = PAIR + '## Article Annexe\n\nANNEXE I\n\nTexte.\n\nANNEXE II\n\nAutre.'
    assert ('annex', 'ANNEXE II\n\nAutre.') in rows(s)


def test_signed_appendices():
    s = PAIR + 'En foi de quoi, les délégations ont signé.\n\nFait à Bâle.\n\nANNEXE I\n\nA.\n\nANNEXE II\n\nB.'
    assert sum(k == 'annex' for k, _ in rows(s)) == 2
    assert any(k == 'signature' and t.startswith('En foi') and 'ANNEXE' not in t for k,t in rows(s))


def test_chapter_series():
    s = PAIR + 'Chapitre Ier\n\nPrincipe\n\nA.\n\nChapitre II\n\nDomaine\n\nB.'
    assert ('heading', 'Chapitre II\n\nDomaine') in rows(s)


def test_section_at_end():
    s = fm('CG') + 'Article 10. Texte.\nSection 1 : De la section administrative,\narchives et documentation\nArticle 11. Suite.'
    assert any(k == 'heading' and t.startswith('Section 1') for k,t in rows(s))


def test_mx_peer():
    s = fm('MX') + 'Artículo 1.- Uno.\n\nTÍTULO PRIMERO\nPRINCIPIOS\nCAPÍTULO I\nArtículo 2.- Dos.'
    assert ('heading', 'TÍTULO PRIMERO\nPRINCIPIOS') in rows(s)


def test_mx_sole():
    s = fm('MX') + 'Se dispone:\n\n  ARTÍCULO \nÚNICO.- Se aprueba el decreto.'
    assert any(k == 'provision' and t.strip().startswith('ARTÍCULO') for k,t in rows(s))


def test_long_page_list():
    s = '---\njurisdiction: GY\npage_extraction:\n' + '- OCR\n'*100 + '---\nPART 6 —- APPROVED METHODS\n6.1 GENERAL\nFirst.\nPART 6 —- IMPLEMENTING RULES\nNext.'
    assert sum(k == 'heading' and t.startswith('PART') for k,t in rows(s)) == 2
    assert not any(k == 'provision' and 'OCR' in t for k,t in rows(s))
