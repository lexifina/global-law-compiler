"""Manx statutory documents: distinguish publisher apparatus from operative text."""
import pytest
from .test_shared_boundaries import _nodes


def read(body):
    return _nodes('# Example Order 2022\n\nStatutory Document No. 2022/0001\n'
                  'The Council of Ministers makes the following Order under section 1 of the Act.\n'
                  '1 Title\nThis Order is the Example Order 2022.\n2 Commencement\nIt begins now.\n'
                  '3 Application\n' + body, unit='n:im', lang='en')[0]


NOTE = 'EXPLANATORY NOTE\n(This note is not part of the Order)\nThe effect of this Order is to amend the rules.'


@pytest.mark.parametrize('made', ['ttMADE 25 l 2007', 'MADE  1Ð 2008', 'MADE\n?\n2008'])
@pytest.mark.parametrize('sch', ['', 'SCHEDULE\n1. The boundary.\n'])
def test_ocr_subscription(made, sch):
    rows = read('The text.\n4, Duration\nUntil completed.\n' + sch + made + '\n...\nMinister for Transport\n'
                + NOTE.replace('This', 'Thrs'))
    assert any(n['kind'] == 'note' and text.startswith('EXPLANATORY NOTE') for n, text in rows)
    assert any(n['kind'] == 'furniture' and text.startswith(made) for n, text in rows)
    assert [s for n, s in rows if n['kind'] == 'provision'][-1] == '4, Duration\nUntil completed.'
    assert [s for n, s in rows if n['kind'] == 'annex'] == ([sch.strip()] if sch else [])


@pytest.mark.parametrize('header,page', [
    ('Article 4\nExample Order 2022', 'Page 2 SD No.2022/0001 c'),
    ('Example Order 2022 Regulation 4', 'c SD No. 2022/0001 Page 5')])
def test_running_head_and_footer(header, page):
    t = 'The provisions continue\n\n1 1973 c. 14\n2 SD505/94.\n\n' + header + '\n\n \n' + page
    rows = read(t + '\n\nin this paragraph.\nSigned by authority of the Minister\nMADE 4 JULY 2022\n'
                'Authorised Signatory\n\nExample Order 2022 Explanatory Note\n\nc SD No.2022/0001 Page 7\n\n' + NOTE)
    host = [(n, s) for n, s in rows if n['kind'] == 'provision']
    assert [n.get('label_raw') for n, _ in host] == ['1', '2', '3']
    assert host[-1][1].endswith('continue') and len(host[-1][0]['segments']) == 2
    assert any(n['kind'] == 'furniture' and s.startswith(header) and s.endswith(page) for n, s in rows)
    assert any(n['kind'] == 'note' and s.startswith('1 1973') for n, s in rows)
    assert any(n['kind'] == 'furniture' and s.startswith('Signed by') for n, s in rows)


def test_schedule_and_separate_attachment():
    rows = read('Text.\nMADEOCI  2012\nChief Secretary\nPrice £1.55\n\nSCHEDULE\n[article 3(1)]\n'
                '1. Omit Article 2.\n' + NOTE + '\n\nAnnex\nREGULATION OF THE COUNCIL\nArticle I\nTerms.\n')
    assert len([n for n, s in rows if n['kind'] == 'provision']) == 3
    assert [s.splitlines()[0] for n, s in rows if n['kind'] == 'annex'] == ['SCHEDULE', 'Annex']
    assert any(n['kind'] == 'note' and s == NOTE for n, s in rows)


def test_index_not_preamble_or_provision():
    rows = _nodes('# Fees Order\nIndex\nArticle Page\n1 Title .................... 3\n'
                  'PART 2 – FEES 4\n2 Fees .................... 4\n\nFees Order Article 1\n \n'
                  'c SD No.2022/0001 Page 3\n\nStatutory Document No. 2022/0001\n'
                  'The Council of Ministers makes this Order.\n1 Title\nTitle.\nPART 2 – FEES\n'
                  '2 Fees\nFees.\nMADE 6TH OCTOBER 2022\nChief Secretary\n' + NOTE, unit='n:im', lang='en')[0]
    assert any(n['kind'] == 'note' and 'PART 2 – FEES 4' in s for n, s in rows)
    assert any(n['kind'] == 'heading' and s == 'PART 2 – FEES' for n, s in rows)
    assert [s for n, s in rows if n['kind'] == 'provision'] == ['1 Title\nTitle.', '2 Fees\nFees.']


def test_not_running_head_or_signature():
    rows = read('The article refers to\nArticle 4\nmade by the Minister.\nPage 2 of the Register.\n'
                'The words\nEXPLANATORY NOTE\nare inserted.')
    assert any('Article 4' in s and 'EXPLANATORY NOTE' in s and n['kind'] == 'provision' for n, s in rows)


def test_displaced_counter_at_subscription():
    rows = read('This is the body.\nDuration\nThe Order shall continue until the day specified.\n'
                '4.\nMADE\n2008\nMinister for Transport\n' + NOTE)
    assert [s for n, s in rows if n['kind'] == 'provision'][-1].startswith('Duration\n')
    assert not any('Duration' in s for n, s in rows if n.get('label_raw') == '3')


def test_moved_counters_between_sound_boundaries():
    rows = read('2\n\n4\n(a) end of paragraph.\nNotification of cancellation\n(1) A person shall notify.\n'
                'Erection of signs\n(1) The signs must be up.\n5.\n3\nby the end of the day.\n'
                '6. Further duties\nOther obligations apply.\nMADE 10 AUGUST 2008\n' + NOTE)
    assert [s.splitlines()[0] for n, s in rows if n['kind'] == 'provision'][-3:] == [
        'Notification of cancellation', 'Erection of signs', '6. Further duties']
    assert not any(n['kind'] == 'provision' and '\n2\n' in s for n, s in rows)


def test_price_leaf_with_ocr_and_citation():
    rows = read('Text.\n11985 c.zo\nPrÍce: 50p\nPrice Code: A\n(2) Another paragraph.\n4. Duration\nA day.')
    assert any(s.endswith('Text.') and len(n['segments']) == 2 for n, s in rows if n['kind'] == 'provision')


def test_nested_operative_made_does_not_close():
    rows = read('Clause.\nMADE under the Act of 1998\nThe deed is complete.\n4 Duration\nText.')
    assert any(s.startswith('4 Duration') and n['kind'] == 'provision' for n, s in rows)


@pytest.mark.parametrize('tail', ['2008I l__', '2oo8I', '2008Ir tJ*,.:'])
def test_fused_year_requires_execution_after_schedule(tail):
    caption = 'SCHEDULE\n1. The boundary.'
    making = f'MADE 2 kr A¿r_ {tail}\n--\nMinister for Transport'
    rows = read('This Order applies.\n' + caption + '\n' + making + '\n' + NOTE)
    assert [(n['kind'], t) for n, t in rows if n['kind'] in ('annex', 'furniture')] == [
        ('annex', caption), ('furniture', making)]


@pytest.mark.parametrize('phrase', ['MADE in June 2008I', 'AMENDED 2 kr A¿r_ 2008I', 'MADE 2 kr A¿r_ 20081'])
def test_fused_figure_in_schedule_is_not_a_making_date(phrase):
    caption = 'SCHEDULE\n1. Items\n' + phrase + '\n--\nMinister for Transport'
    rows = read('This Order applies.\n' + caption + '\n' + NOTE)
    assert [t for n, t in rows if n['kind'] == 'annex'] == [caption]
