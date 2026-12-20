"""Continuous regulation series after delegated enactment, not references."""
import pytest
from .test_ordinals import read
from .test_adapter import rec, all_pass


BODY = '''The Authority hereby makes the following regulations,
the same having been published under
section 12 of the said Act, namely:-

CHAPTER I
PRELIMINARY
1.     Short title and commencement. - (1) These regulations apply.
2.     Definitions. - In these regulations, unless the context

Page 1 of 4

otherwise requires, words in regulation 1 have the following meanings.

CHAPTER II
REGISTRATION AND LICENSING

3.   Prohibition. - A person shall not

Page 2 of 4

apply twice.
4.     Manner of application.
An application under
regulation 3 shall be in writing.

Page 3 of 4

Annexure A
Form for applications
1. Name
2. Address
Annexure B
Other forms
Page 4 of 4'''
IN = BODY.replace('Annexure A', 'SCHEDULE I').replace('Annexure B', 'SCHEDULE II')
for num in range(1, 5):
    IN = IN.replace(f'Page {num} of 4', str(num))


@pytest.mark.parametrize('country,body,ann,folios', [
    ('in', IN, ['SCHEDULE I', 'SCHEDULE II'], ['1', '2', '3']),
    ('pk', BODY, ['Annexure A', 'Annexure B'], [f'Page {n} of 4' for n in range(1, 4)])])
def test_regulations_in_own_chapters(country, body, ann, folios):
    rows = read('2:' + country + '-regs', body)
    assert [lab for k, lab, _ in rows if k == 'provision'] == ['1.', '2.', '3.', '4.']
    assert [t for k, _, t in rows if k == 'heading' and t.startswith('CHAPTER')] == [
        'CHAPTER I\nPRELIMINARY', 'CHAPTER II\nREGISTRATION AND LICENSING']
    assert [lab for k, lab, _ in rows if k == 'annex'] == ann
    assert [t for k, _, t in rows if k == 'furniture' and t in folios] == folios


def test_enacted_expression_omits_page_and_label_but_not_continuation():
    from .test_corekeys import build, ids
    b, _ = build([(rec('r', unit='2:pk-regs'), BODY.encode())])
    all_pass(b)
    o = next(o for o in b.rows('occurrence') if o['address'] == 'reg:3')
    assert o['pexpr'] == ids.pexpr_key('Prohibition. - A person shall not apply twice.')


@pytest.mark.parametrize('key,other', [('3.   Prohibition', '6.   Prohibition'),
                                      ('CHAPTER II', 'CHAPTER III'),
                                      ('3.   Prohibition', '“\n3.   Prohibition'),
                                      ('namely:-', 'which read as follows:'),
                                      ('Annexure A', 'Annexure D'),
                                      ('Short title', 'Scope')])
def test_uncertain_run_does_not_override(key, other):
    from compiler.frontends.landact.ordinals import regulations
    assert not regulations(BODY.replace(key, other).splitlines(), 0)


def test_continuation_between_folios_and_at_series_end():
    from .test_corekeys import build, ids
    text = BODY.replace('apply twice.\n4.', 'apply twice.\n\nPage 3 of 4\n\nOr again.\n4.').replace(
        'Page 3 of 4\n\nAnnexure A', 'Page 4 of 4\n\nAnnexure A').removesuffix('\nPage 4 of 4')
    b, _ = build([(rec('r', unit='2:pk-regs'), text.encode())])
    all_pass(b)
    words = {o['address']: o['pexpr'] for o in b.rows('occurrence')}
    assert words['reg:3'] == ids.pexpr_key('Prohibition. - A person shall not apply twice. Or again.')
    assert words['reg:4'] == ids.pexpr_key('Manner of application. An application under regulation 3 shall be in writing.')


@pytest.mark.parametrize('token', ['3', 'Page 2 of 4', '2\nFootnote', '2 of 4', 'Page 2'])
def test_no_partial_or_mixed_folio_sequences(token):
    from compiler.frontends.landact.ordinals import _folios
    rows = f'other\n\n1\n\ncontinued\n\n{token}\n\ncontinued\n\n3\n\nend'.splitlines()
    assert _folios(rows, 0, len(rows)) == []
