"""A treaty acts on two parallel texts. Do not normalize damaged printed numbers."""
import pytest
from .test_approved_annex import tree


PAGE = '\n\nVol. 1234,1-12345\n\n1999   United Nations -   Treaty Series * Nations Unies - Recueil 23\n\n'
FR = '''Article 1. La convention lie les parties.
Article 2. Les textes font foi.
Article 3. Dispositions finales.

ANNEXE
Article L 1) Les pays peuvent déclarer leur intention.
Article II. 1) Les règles générales sont applicables.
'''+PAGE+'''Article Ill. 1) Dans ce cas les parties peuvent déclarer leur intention.
Article IV. 1) Les licences sont limitées.
Article V. 1) Les dispositions précédentes sont applicables.
Article VI. 1) Toute déclaration prend effet lors du dépôt.

I Les Etats suivants ont fait la déclaration.
'''+PAGE
EN = '''CONVENTION FOR THE PROTECTION OF PUBLIC PROPERTY

The parties have agreed as follows:
Article 1. The parties shall apply this Convention.
Article 2. Both texts shall be authentic.
Article 3. Final provisions.

APPENDIX
Article 1. (1) Each country may declare its intention.
Article II. (1) The general rules shall apply.
'''+PAGE+'''Article IL. (1) In that case the parties may declare their intention.
Article IV. (1) Every licence shall be limited.
Article V. (1) The preceding provisions apply.
Article VI. (1) A notification may be made under
Article I.'
(2) A declaration takes effect upon deposit.

I The following States have made the declaration.
'''+PAGE+'''EN FOI DE QUOI, les parties ont signé.
IN WITNESS WHEREOF, the parties have signed.
DONE at the place of deposit.

RESERVATIONS AND DECLARA-
TIONS MADE UPON SIGNATURE

The following reservations were deposited.
'''


def test_parallel_cover_and_reset():
    nodes = tree(FR+EN, 'i:un-example')
    covers = [n for n in nodes if n['kind'] == 'annex']
    assert [n['label_raw'] for n in covers] == ['ANNEXE', 'APPENDIX']
    for c, labels in zip(covers, [['L', 'II.', 'Ill.'], ['1.', 'II.', 'IL.']]):
        body = [n for n in nodes if n['parent_key'] == c['node_key']]
        assert [n['kind'] for n in body] == ['heading']+['provision']*6
        assert [n['label_raw'] for n in body[1:]] == ['Article '+i for i in labels+['IV.', 'V.', 'VI.']]
    assert len([n for n in nodes if n['kind']=='furniture' and n['ext'].get('role')=='folio']) == 4
    assert len([n for n in nodes if n['kind']=='note' and n['ext'].get('role')=='footnote']) == 2
    assert len([n for n in nodes if n['kind']=='unparsed' and n['ext'].get('reason')=='parallel_columns']) == 1


@pytest.mark.parametrize('a,b', [('APPENDIX','APPENDIX A shall apply.'), ('ANNEXE','Dans son ANNEXE'),
                                 ('Article IV.', 'Article 27.'), ('EN FOI DE QUOI,', 'Information:'),
                                 ('Article I.\'', 'Article I. (1) A new article.'),
                                 ('United Nations', 'Organization')])
def test_uncertain_end_refused(a,b):
    nodes = tree((FR+EN).replace(a,b), 'i:un-example')
    assert not any(n['kind']=='annex' and n.get('label_raw') in ('APPENDIX', 'ANNEXE') for n in nodes)


def test_premier_and_damaged_page_pair_not_treaty_text():
    first = FR.replace(FR.splitlines()[0], '      Article premier. Les pays auxquels la Convention est applicable constituent\nune union.')
    first = first.replace('Article 2.', 'Article 2. Le texte est authentique.'+PAGE.replace(
        'Vol. 1234,1-', 'Voi. 1234.!-').replace('Unies - Recueil', 'Unes - Recuell'))
    nodes = tree(first+EN, 'i:un-example')
    assert next(n for n in nodes if n['kind'] == 'provision')['label_raw'] == 'Article premier.'
    assert sum(n.get('ext', {}).get('role') == 'folio' for n in nodes) == 6


def test_translation_must_restart_same_treaty():
    nodes = tree(FR+EN.replace('Article 2.', 'Article 21.'), 'i:un-example')
    assert not any(n['kind']=='annex' and n.get('label_raw') in ('APPENDIX', 'ANNEXE') for n in nodes)
