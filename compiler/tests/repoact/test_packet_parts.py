"""End matter and subsidiary headings do not extend the act's numbering."""
import pytest
from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('unit', ['l:au-brisbane', 'l:au-moreton-bay'])
@pytest.mark.parametrize('title', ['Key', 'Key to abbreviations in list of amendments',
                                   'List of amendments', '1 Index to Endnotes'])
def test_consolidation(unit, title):
    tail = '## Endnotes\nEndnotes\n' + title + '\nDate to which amendments incorporated\nPart 1 Preliminary'
    rows, _ = _nodes('## 1 Title\nText.\n## 2 Term\nAct.\n## Schedule 4 Dictionary\nTerm means body.\n\n' + tail,
                     unit, lang='en')
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1] == tail
    assert rows[-2][1].endswith('Term means body.')


@pytest.mark.parametrize('title', ['## Endnotes\nKey', '## Endnotes\nEndnotes\nOn the day provided'])
def test_incomplete_back_matter(title):
    rows, _ = _nodes('## 1 Title\nText.\n## 2 Term\nAct.\n' + title, 'l:au-brisbane', lang='en')
    assert rows[-1][0]['kind'] != 'note'


@pytest.mark.parametrize('middle', ['SECTION III - BUSINESS RELATIONSHIPS WITH CITY',
                                    'SECTION HI -- BUSINESS RELATIONSHIPS WITH CITY',
                                    'SECTION III - INCOME OR COMPENSATION TO'])
def test_disclosure_parts(middle):
    headings = ['SECTION I - GENERAL INFORMATION', 'SECTION II DISCLOSURE OF OWNERSHIP INTERESTS', middle,
                'SECnON IV -- DISCLOSURE OF SUBCONTRACTORS', 'SECTION V ~ CERTIFICATIONS',
                'SECTION VI -- CERTIFICATIONS FOR FEDERALLY FUNDED MATTERS',
                'SECTION VII-- ACKNOWLEDGMENTS, CONTRACT INCORPORATION']
    form = ('CITY OF CHICAGO\nECONOMIC DISCLOSURE STATEMENT AND AFFIDAVIT\n' +
            ''.join(s + '\nAnswer.\n' for s in headings))
    rows, _ = _nodes('ORDINANCE\nBE IT ORDAINED BY THE CITY COUNCIL OF THE CITY OF CHICAGO:\n'
                     'SECTION 1. Title 17 of the Municipal Code of Chicago is amended.\n'
                     'SECTION 2. This Ordinance takes effect after its passage and due publication.\n'
                     'Address: Parcel 1\nCITY OF CHICAGO\nAPPLICATION FOR AN AMENDMENT\n'
                     'SECTION I - GENERAL INFORMATION\nMatter.\n' + form + form, 'l:us-il-local', lang='en')
    assert sum(n['kind'] == 'provision' for n, _ in rows) == 2
    labels = [(n['label_raw'], s.splitlines()[0]) for n, s in rows
              if n['kind'] == 'annex' and s.startswith('SEC')]
    assert labels == [(' '.join(s.replace('--', ' ').split()[:2]), s) for s in headings] * 2


@pytest.mark.parametrize('article', ['مادة -{}-', 'مادة – {} –', 'المادة ({})'])
@pytest.mark.parametrize('head', ['الباب الأول', 'الفصل الاول'])
def test_subsidiary_article_captions(article, head):
    from .test_signature_forms import BH, MIN, DATE
    labels = ['النظام الداخلي لجمعية', head, *(article.format(i) for i in (1, 2, 3)),
              'الباب الثاني', article.format(5), 'ماد ة - 6 -', article.format(7)]
    rows, _ = _nodes(BH + MIN + DATE + '\nعقد تأسيس جمعية\n\nالشروط\n\n' +
                     '\n\nنص\n\n'.join(labels) + '\n\nمادة -3- من القانون', 'n:bh', lang='ar')
    assert sum(n['kind'] == 'provision' for n, _ in rows) == 2
    parts = [(n.get('label_raw'), s.splitlines()[0]) for n, s in rows if n['kind'] == 'annex']
    assert parts[0] == (None, 'عقد تأسيس جمعية')
    assert parts[1:] == [(s, s) for s in labels]


def test_subsidiary_citations_without_series():
    from .test_signature_forms import BH, MIN, DATE
    rows, _ = _nodes(BH + MIN + DATE + '\nعقد تأسيس جمعية\n\nالباب الأول\nمادة -1-\nنص\n'
                     'مادة -2- من القانون\nمادة -3-\nنص', 'n:bh', lang='ar')
    assert sum(n['kind'] == 'annex' for n, _ in rows) == 1


def _applied(body):
    from .test_manx import NOTE, read
    return read('Text.\nMADE 22 May 2012\nSigned\n' + NOTE + '\nAnnex\n' + body)


_FORM = 'COUNCIL DECISION 2012/35/CFSP\nHAS ADOPTED THIS DECISION:\n'
_CLOSE = 'Done at Brussels, 23 January 2012.\nFor the Council\nThe President\nSigned'


@pytest.mark.parametrize('one', ['1', 'I', 'l'])
@pytest.mark.parametrize('two', ['Article  2', 'Article 2'])
def test_attached_instrument(one, two):
    rows = _applied(_FORM + 'Article ' + one + '\nThe following is inserted:\nArticle 3b\n'
                    'Article 2 shall apply.\n' + two + '\nIn force.\n' + _CLOSE + '\n8\nANNEX\nList\nANNEX II\nMore.')
    assert len([n for n, _ in rows if n['kind'] == 'provision']) == 3
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'annex' and n.get('label_raw')] == [
        'Article ' + one, two, 'ANNEX', 'ANNEX II']
    assert any(t.startswith('Article ' + one) and 'Article 3b' in t for _, t in rows)
    assert any(n['kind'] == 'furniture' and t == _CLOSE for n, t in rows)


def test_several_attached():
    body = _FORM + 'Article 1\nText\nArticle 2\nFinal\n' + _CLOSE
    rows = _applied(body + '\nANNEX I\nEntries\n' + body)
    assert sum(n.get('label_raw') == 'Article 1' for n, _ in rows) == 2
    assert sum(t == _CLOSE for n, t in rows) == 2
    assert sum(t.startswith('COUNCIL DECISION') for n, t in rows) >= 1


@pytest.mark.parametrize('form,close', [('', _CLOSE), (_FORM, ''), (_FORM, 'Done at Brussels, in duplicate.'),
                                        (_FORM, 'Done at Brussels, 23 January 2012.\nFor the purposes of Article 1')])
def test_no_independent_attachment(form, close):
    rows = _applied(form + 'Article 1\nText\nArticle 2\nFinal\n' + close)
    assert not any(n.get('label_raw') == 'Article 1' for n, _ in rows)
