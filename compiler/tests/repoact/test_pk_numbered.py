"""Provincial short-title sections versus citations and repeal tables (60141)."""
import pytest

from .test_repoact import rec, bundle, all_pass


def _nodes(body, unit='s:pk-kp'):
    b, _ = bundle([(rec('provincial', unit=unit), body.encode())])
    all_pass(b)
    return {n['ext']['path'][0]: n for n in b.rows('node') if n['kind'] == 'provision'}


@pytest.mark.parametrize('prefix,unit', [('', 's:pk-kp'), ('Short title and ', 's:pk-ba'),
                                          ('Short title, extent    ', 's:pk-sd')])
def test_provincial_sections_not_wrapped_citations(prefix, unit):
    s = ('1. Short title.\n2. Extent.\n3. Effect.\n\nWHEREAS it is expedient to provide ...\n'
         'and promulgate the following Ordinance:-\n\n' + prefix +
         '1.     (1) This Ordinance may be called the Test Ordinance.\n\n'
         '2. The words shall have the same meaning.\n\n [3.   (1) if notice is required,\n'
         'the provision of sub-\nsection (1) of section 3, may apply.\n\n'
         '4 . Subs by Ordinance No. I.\n\n4.    (1) The owner may apply under\nsection 3.\n')
    p = _nodes(s, unit)
    assert list(p) == ['sec:1', 'sec:2', 'sec:3', 'sec:4']
    assert [n['label_raw'] for n in p.values()] == ['1.', '2.', '3.', '4.']
    assert p['sec:4']['segments'][0][1] == s.index('4.    (1)')


def test_provincial_repeal_table_has_no_regulation_addresses():
    s = ('make and promulgate the following Ordinance: —\n\n1. This ordinance may be called the Test Ordinance.\n'
         '2. The enactments specified are repealed.\n3. The repeal shall not affect rights.\n'
         'SCHEDULE\n\nRegulation 1941.\n\nRegulation. 1943\n\nRegulation 1954.\n')
    p = _nodes(s)
    assert list(p) == ['sec:1', 'sec:2', 'sec:3']
    assert p['sec:3']['segments'][-1][2] <= s.encode().index(b'SCHEDULE')


def test_earlier_act_not_numbered_footnotes_or_leading_citations():
    s = ('CHAPTER I\n1. This Act may be called the Test Act.\n 2. 4[* * * ]\n'
         '3.  Substituted vide Ordinance.\n4.  Repealed vide A.O.\n'
         'CHAPTER II\n3. The fees payable.\n4. No document under sub-\nsection (4)\n'
         'shall be deemed to fall under\nsection 19\n5. Payment.\n7. Recovery.\n8. Loans.\n')
    p = _nodes(s)
    assert list(p) == ['sec:' + v for v in '1234578']
    assert p['sec:3']['segments'][0][1] == s.index('3. The fees')


@pytest.mark.parametrize('start', ['“1. This Act may be called the Test Act.', '1. The application shall be made.',
                                    '1. This Act may be called the Test Act.\n2. Subs by the Order.'])
def test_no_short_title_anchor_or_no_real_second_section(start):
    s = start + ('\n' if 'Subs' in start else '\n2. End.\n')
    assert 'sec:1' not in _nodes(s)


def test_second_schedule_not_part_of_first():
    s = ('1. This Act may be called the Test Act.\n2. Repeals.\n3. Savings.\n'
         'THE FIRST SCHEDULE\nTable.\nTHE FIRST SCHEDULE\nContinued.\nSECOND SCHEDULE\nExceptions.\n')
    b, _ = bundle([(rec('tables', unit='s:pk-ba'), s.encode())])
    all_pass(b)
    annexes = [n for n in b.rows('node') if n['kind'] == 'annex']
    assert len(annexes) == 2
    assert annexes[1]['segments'][0][1] == s.index('SECOND SCHEDULE')


@pytest.mark.parametrize('unit', ['s:pk-kp', 's:pk-sd', 's:pk-ba'])
def test_inline_heading_then_operative_words_schedule_list_cannot_extend_series(unit):
    s = ('CONTENTS\nSECTIONS\n1. Short title.\n2. Authority.\n3. Effect.\nSCHEDULE\n'
         'It is hereby enacted as follows:-\n'
         '1. Short title and commencement.---(1) This Act may be called the Board Act.\n'
         '2. Authority.---The board may act.\n3. Effect.---The schedule applies.\n'
         'SCHEDULE\n(see section 3)\nPART-A\n1. Management.\n2. Trades.\n3. Testing.\n4. Fees.\n5. Training.\n')
    p = _nodes(s, unit)
    assert list(p) == ['sec:1', 'sec:2', 'sec:3']
    assert p['sec:3']['segments'][-1][2] <= s.rindex('SCHEDULE')


def test_page_with_fixed_masthead_and_spaced_page_legend_resumes_schedule_or_provision():
    def page(form):
        return form + '     THE KHYBER PAKHTUNKHWA TEST ACT, 2025\n(KHYBER PAKHTUNKHWA ACT NO. I OF 2025)\n'
    s = ('1. This Act may be called the Test Act.\n2. It shall apply to\n' + page('9|P age') +
         'all trades.\n3. Effect.\n' + page('10 | P a g e') + 'SCHEDULE\nTrade A\n' + page('11 | P a g e') + 'Trade B\n')
    b, _ = bundle([(rec('tables', unit='s:pk-kp'), s.encode())])
    all_pass(b)
    n = list(b.rows('node'))
    assert sum(z['kind'] == 'furniture' for z in n) == 3
    assert [len(z['segments']) for z in n if z['kind'] == 'provision'] == [1, 2, 1]
    assert [len(z['segments']) for z in n if z['kind'] == 'annex'] == [2]
    for z in n:
        if z['kind'] in ('provision', 'annex'):
            for _, a, end, _ in z['segments']:
                assert 'KHYBER' not in s[a:end]


def test_printed_marginal_number_then_amendment_marker_and_daggered_deletion():
    s = ('CONTENTS\nPREAMBLE.\nSECTIONS.\n1. Title.\n2. Extent.\n3. Repeal.\n'
         '4. Rules.\n5. [Deleted].\n6. [Deleted].\n'
         'It is hereby enacted as follows:—\n1. This Act shall be called the Test Act.\n'
         '2. It shall apply locally.\n3. Repeal of earlier Act.\nPower to    4.    3\n'
         '[The officer may make rules.]\n5. [Accounts] Deleted by Bom. 1 of 1960.\n'
         '†6. [Fees] Deleted by Bom. 1 of 1960.\n1\nThese words were substituted.\n'
         'PRINTED AT THE GOVERNMENT CENTRAL PRESS, MUMBAI\nPublication information.\n')
    b, _ = bundle([(rec('mh', unit='s:in-mh'), s.encode())])
    all_pass(b)
    n = list(b.rows('node'))
    assert [z['label_raw'] for z in n if z['kind'] == 'provision'] == [str(i) + '.' for i in range(1, 7)]
    a = s.encode()
    assert any(a[z['segments'][0][1]:].startswith(b'1\nThese words') and z['kind'] == 'note' for z in n)
    assert any(a[z['segments'][0][1]:].startswith(b'PRINTED AT') and z['kind'] == 'furniture' for z in n)
    assert any(a[z['segments'][0][1]:].startswith(b'CONTENTS') and z['kind'] == 'note' for z in n)


@pytest.mark.parametrize('bad', ['4.     2\nIn another statute', '†4. [Another statute]', '4.     5\n[The officer]'])
def test_stray_reference_without_corroborating_contents(bad):
    s = ('It is hereby enacted as follows:\n1. This Act shall be called the Test Act.\n'
         '2. It shall apply locally.\n3. For these purposes see:\n' + bad + '\n')
    assert list(_nodes(s, 's:in-mh')) == ['sec:1', 'sec:2', 'sec:3']


def test_mh_page_footnotes_end_before_the_body_resumes():
    s = ('It is hereby enacted as follows:\n1. This Act shall be called the Test Act.\n'
         '2. It shall apply locally.\n3. The officer may upon\n1\nThe word “account” was inserted.\n'
         '2\nThis clause was amended.\n1882 : Bom. VII]     Maharashtra Test Act      3\n'
         'request collect a fee.\n4. Effect.\n')
    p = _nodes(s, 's:in-mh')
    assert len(p['sec:3']['segments']) == 2
    a = s.encode()
    assert all(b'Bom.' not in a[i:j] and b'word' not in a[i:j] for _, i, j, _ in p['sec:3']['segments'])
