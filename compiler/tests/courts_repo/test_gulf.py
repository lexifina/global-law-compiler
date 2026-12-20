"""Printed addresses and line breaks shared by the Gulf court reports. Synthetic fixtures only."""
from courts_repo import rules_qa as Q, rules_ae as A, extra as X


def leaves(rows, court='qa-repo-qicdrc'):
    q = court == 'qa-repo-qicdrc'
    data = ('---\ncourt: ' + ('Qatar International Court' if q else 'محكمة التمييز' if court == 'qa-repo-cassation' else 'Court') +
            '\n---\n# Case\n' + ('JUDGMENT\n' if q else '') + '\n'.join(rows)).encode()
    u = Q.units(data, 'line')
    labels = (Q if court.startswith('qa-') else A).classify(u, data, {})['labels']
    assert len(u) == len(labels)
    nodes = [dict(kind=k, segments=[('t', s, e, None)]) for (s,e,_), (_,k) in zip(u,labels)]
    X.amend(dict(decision=[dict(court_id=court, decision_id='id')], node=nodes,
                 text=[dict(text_sha256='t')], _blobs={'t': data}), {})
    cursor = 0
    for s,e,t in u:
        assert s >= cursor and not data[cursor:s].strip() and data[s:e].decode() == t
        cursor = e
    assert not data[cursor:].strip()
    return {t:(n['kind'], n.get('label_raw')) for (_,_,t), n in zip(u,nodes)}


def test_appeal_titles_and_notes():
    r = leaves(['(1 ، 2 ) ملخص', '(1 ) صحة.', 'تتمة.', '(2 ) مثال.', '(21)',
                'المحكمة', 'أولا: بإلزام الخصم.', 'ً أولا- في الطعن رقم 45 لسنة 2024: -',
                'حيث إن الطعن.', 'ً ثانيا- في الطعنينرقمي 10 ، 11 لسنة 2022: -',
                'ثالثا: في الاستئناف: برفضه موضوعا.'], 'ae-repo-federal-supreme')
    assert r['(1 ) صحة.'] == ('note', '(1 )') and r['(2 ) مثال.'] == ('note', '(2 )')
    assert r['(21)'] == ('note', None)
    assert all(r[t][0] == 'heading' for t in r if t.startswith('ً'))
    assert r['أولا: بإلزام الخصم.'][0] == r['ثالثا: في الاستئناف: برفضه موضوعا.'][0] == 'paragraph'


def test_title_groups_across_pages():
    h = ['The legal test', 'The Submissions of the Parties', 'The Respondent’s Submissions', 'The law']
    stamp = 'CTFIC000033/2026CTFIC0037/2026'
    r = leaves(['4. This is final.', h[0], '3', 'QICDRC 2024QICDRC 2024QIC', '5. A.', h[1], h[2],
                '6. B.', '8', stamp, h[3], '7. C.', 'The cost is', 'QAR 250', '8. D.'])
    for t in h:
        assert r[t][0] == 'heading', (t,r[t])
    assert r[stamp][0] == 'note' and r['The cost is'][0] == 'paragraph'


def test_qic_inline_addresses():
    r = leaves(['Order 1. First.', 'الأمر القضائي  .1تدفع', '.2تقرر', 'بتاريخ  2ديسمبر .2026  .3عقب التسلم.',
                'الحكم مقدمة', '.1نص', 'القرار', '.2تتمة', '.i', 'فقرة.', '. ii', '2',
                'RTFIC2024/2024RTFIC2024/2024', '.3خاتمة', 'بموجب المادة  .4من القانون',
                'المبلغ 2.34 دولار', 'قال: «  .4هذا اقتباس».'])
    assert r['Order'][0] == r['الأمر القضائي'][0] == 'heading'
    for k,v in [('1. First.', '1.'), ('.1تدفع','.1'), ('.2تقرر','.2'), ('.3عقب التسلم.','.3'),
                ('.i','.i'), ('. ii','. ii'), ('.2تتمة','.2'), ('.3خاتمة','.3')]:
        assert r[k] == ('paragraph', v), (k,r[k])
    assert r['بتاريخ  2ديسمبر .2026'][1] is None
    for t in ('بموجب المادة  .4من القانون', 'المبلغ 2.34 دولار', 'قال: «  .4هذا اقتباس».'):
        assert r[t] == ('paragraph',None)


def test_ordinal_appeal_runs():
    for court in ('ae-repo-federal-supreme','qa-repo-cassation'):
        first = 'أولاً : الطعن رقم 10 لسنة 2024 تجاري عليا : المقام من / ....'
        second = 'ثانيا: الطعنان رقما 3،7 لسنة 2024 المرفوعان من الجهة:'
        r = leaves(['(1 ) مثال', '(2 . ) آخر', 'المحكمة', first, 'حيث إن الطعن.', second,
                    'ثالثاً: الطعن رقم 10 لسنة 2024 غير مقبول موضوعا.'], court)
        assert r[first][0] == r[second][0] == 'heading'
        assert r['ثالثاً: الطعن رقم 10 لسنة 2024 غير مقبول موضوعا.'][0] == 'paragraph'
        if court.startswith('ae-'):
            assert r['(2 . ) آخر'][1] == '(2 . )'


def test_inline_number_stream():
    r = leaves(['الأمر .1إلزام', 'تتمة. ُ .2رفض', 'جزء. .3تقرر', '.4هنا',
                'الفقرة .5من القانون', 'ذيل آخر. .6إشارة', '.7نص', 'عام .2024',
                'الحكم', '1. First.', 'Approach to costs assessment 2. Next.', '33.1 A rule. 3. Final.',
                '4. Another. 5. Last paragraph. By the Court,', '[signed]', 'Representation',
                'Article 6. sets a condition.', 'In 2024. Not a number.'])
    assert r['الأمر'][0] == r['Approach to costs assessment'][0] == 'heading'
    for t in ('.1إلزام','.2رفض','.3تقرر','.4هنا','.6إشارة','.7نص','2. Next.', '3. Final.', '5. Last paragraph.'):
        assert r[t][1], (t,r[t])
    assert r['By the Court,'][0] == 'signature'
    for t in ('الفقرة .5من القانون', 'عام .2024', 'Article 6. sets a condition.', 'In 2024. Not a number.'):
        assert not r[t][1]


def test_letter_list_sequences():
    r = leaves([')د( بند', ')ه( آخر', 'ذيل،)و( تتمة', '(و) مثال', '(ز) بند', 'c. Start', 'd. Finish',
                'e. New', 'أنظر )ح( هنا', 'v. Isolated', 'A. Single'])
    for t, raw in [(')و( تتمة', ')و('), ('(ز) بند', '(ز)'), ('d. Finish', 'd.')]:
        assert r[t] == ('paragraph', raw)
    assert r['أنظر )ح( هنا'] == r['v. Isolated'] == r['A. Single'] == ('paragraph', None)


def test_paired_divisions_and_elided_filers():
    for court in ('ae-repo-federal-supreme', 'qa-repo-cassation'):
        h = ['أولا الطعن 12 لسنة 2020 ....... المرفوع من', 'ثانياً: الطعن رقم 34 لسنة 2022 المقام .......',
             'ثالثاً: الطعن رقم 77 لسنة 2016 تمييز إداري']
        no = ['رابعا: 10 لسنة 2022', 'خامسا: الطعن رقم 22 لسنة 2023 المقام في غير محله']
        r = leaves(['المحكمة', *h, *no], court)
        assert all(r[t][0] == 'heading' for t in h)
        assert all(r[t][0] == 'paragraph' for t in no)


def test_qic_intervening_reference_and_visual_boundaries():
    neg = ['إلى المادة .58من القانون', 'وتنطبق الفقرة  .7من القانون', 'وقال «  .9هذا نص»']
    r = leaves(['الأمر القضائي ُ .1بداية', 'َ .2تتمة', neg[0], 'سؤال؟  .3رد', 'حاكم  .4قرار',
                'خلاصة.  .5نهاية', '.6نص', neg[1], '.8لاحق', neg[2], '.10آخر'])
    for t in ('.1بداية', 'َ .2تتمة', '.3رد', '.4قرار', '.5نهاية'):
        assert r[t][1], (t, r[t])
    assert all(r[t] == ('paragraph', None) for t in neg)


def test_inline_ellipsis_and_next_item():
    r = leaves(['.2نص', '... .2  .3نص آخر', 'مثال...  .4إلزام', 'رقم .5مرجع'])
    assert r['.3نص آخر'][1] == '.3' and r['.4إلزام'][1] == '.4'
    assert not r['رقم .5مرجع'][1]


def test_heading_and_paragraph_share_a_print_line():
    rows = ['1. The matter continues', 'Procedural Background 2. History.',
            'The Parties 3. Two entities.', 'The Defendants’ Submissions 4. A response.',
            'Costs assessment 5. A bill.', '6. The result.']
    r = leaves(rows)
    for row in rows[1:-1]:
        title, text = row.split('. ', 1)
        prefix, num = title.rsplit(' ', 1)
        assert r.get(prefix) == ('heading', None), prefix
        assert r[num + '. ' + text] == ('paragraph', num + '.')


def test_heading_shapes_do_not_split_references_or_amounts():
    for row in ('In accordance with Rule 2. The text', 'The sum is USD 2. A fee.',
                'Facts 52. The account', 'The applicant referred to paragraph 2. The point',
                'The claim for relief under Article 2. Another sentence'):
        assert leaves(['1. First.', row, '3. Last.'])[row] == ('paragraph', None)


def test_free_title_with_nearby_paragraph_witnesses():
    r = leaves(['7. A point', 'The grounds of appeal 8. The first.', 'Reasonableness 9. The second.',
                'In accordance with Rule 10. The text', '11. The order.', 'The legal framework 12. More.'])
    for title in ('The grounds of appeal', 'Reasonableness', 'The legal framework'):
        assert r.get(title) == ('heading', None)
    assert r['8. The first.'][1] == '8.' and r['9. The second.'][1] == '9.'
    assert r['In accordance with Rule 10. The text'] == ('paragraph', None)
    for line in ('Text printed on page 3. A line', 'The reference is clause 3. Cited',
                 'The answer is 3. Then', 'February 3. After', 'By a letter dated 3. Next',
                 'The reference is 3.14', 'Reasonableness 20. Out of sequence'):
        assert leaves(['2. Paragraph.', line, '4. Paragraph.'])[line] == ('paragraph', None)


def test_qic_english_restart_and_compact_items():
    for heading, restart in [('Order', 'Facts'), ('Judgment', 'Background'), ('Order', 'Introduction')]:
        rows = leaves(['The parties’ positions differ. ' + heading, restart, '1. First.'])
        assert rows[heading][0] == 'heading'
        assert rows['The parties’ positions differ.'][0] == 'paragraph'
    assert leaves(['Reasons. Judgment', 'Introduction and background 1. First.'])['Judgment'][0] == 'heading'
    assert leaves(['Reasons. Judgment', '1. First.'])['Judgment'][0] == 'heading'
    for title in ('Issue 3', 'Request 1', 'Costs', 'Analysis and Decision'):
        rows = leaves(['24.Reasons.', title + ' 25.The Court ruled.', '26. Next.'])
        assert rows[title][0] == 'heading'
        assert rows['25.The Court ruled.'] == ('paragraph', '25.')
        assert rows['24.Reasons.'] == ('paragraph', '24.')
    rows = leaves(['We refer to an Order', 'Introduction', 'No restart. Judgment', 'Next page.',
                   'Costs 54.The Court ruled.', '24.50 dollars.', '30.Alone.'])
    assert 'Order' not in rows and 'Judgment' not in rows and 'Costs' not in rows
    assert not rows['30.Alone.'][1] and not rows['24.50 dollars.'][1]
    for court in ('ae-repo-federal-supreme', 'qa-repo-cassation'):
        rows = leaves(['Reasons. Judgment', 'Introduction', '1. First.', '24.Reasons.',
                       'Costs 25.The Court ruled.', '26. Next.'], court)
        assert 'Judgment' not in rows and 'Costs' not in rows and not rows['24.Reasons.'][1]


def test_qic_compact_nested_lists_and_hyphens():
    rows = ['21.for the claim.', 'a. Schedule', 'b. Bill', '22.The matter.', 'a. Brief',
            'b. Costs', '23.against the party.', '1-Upon reading', '2- and deciding', '3.-It follows']
    r = leaves(rows)
    for row, marker in zip(rows, ['21.', 'a.', 'b.', '22.', 'a.', 'b.', '23.', '1-', '2-', '3.-']):
        assert r[row] == ('paragraph', marker)
    for line in ('1-3 May', '2-4 June', '1.25', '2.25', '5-week notice', '7.days'):
        assert not leaves([line])[line][1]
    for court in ('ae-repo-federal-supreme', 'qa-repo-cassation'):
        assert not leaves(['1-A', '2-B'], court)['1-A'][1]


def test_qic_arabic_order_item_and_multilevel():
    for title in ('الأمر', 'الأمر القضائي', '--الأمر القضائي َ'):
        for mark in ('.1', 'ُ .1'):
            assert leaves([title, mark + 'قررت المحكمة'])[mark + 'قررت المحكمة'] == ('paragraph', mark)
    for row in ('.1نص', '.3نص', '.1.25نص', '.1.2.2024', '.11.1نص'):
        assert not leaves(['الوقائع', row])[row][1]
    r = leaves(['.11.3نص', '.12قرار', '.12.1نص', '.12.1.1نص', '.12.1.2مثال', '.13قرار'])
    for m in ('.11.3', '.12.1', '.12.1.1', '.12.1.2'):
        assert r[m + ('مثال' if m.endswith('.2') else 'نص')] == ('paragraph', m)
    assert not leaves(['الأمر القضائي', '.1.25نص'])['.1.25نص'][1]


def test_qic_continuing_title_after_sentence():
    for word in ('الموضوع', 'القرار'):
        assert leaves([word])[word][0] == 'heading'
    for word, next_line in [('الحكم', '.1نص'), ('الحكم', '.86نص'), ('الحكم', 'مقدمة'),
                            ('JUDGMENT', '1. The court heard.')]:
        r = leaves(['.85نص', 'انتهى. ' + word, next_line])
        assert r[word][0] == 'heading' and r['انتهى.'][0] == 'paragraph'
    for line in ('انتهى. الحكم', 'The court. JUDGMENT'):
        assert line in leaves([line, 'no further sections'])


def test_qic_compound_caption_and_witnessed_sentence():
    for title in ('The hearing of 23 May 2022', 'The first, second and third applications',
                  'The $100,000 application', 'Objection 1', 'The decision (first instance)'):
        r = leaves(['5. Previous.', title + ' 6. The decision.', '7. Next.'])
        assert r[title] == ('heading', None) and r['6. The decision.'] == ('paragraph', '6.')
    assert leaves(['The order (costs) 1. A claim.', '2. Next.'])['The order (costs)'][0] == 'heading'
    r = leaves(['9. The point made', 'was “the order is clear.” 10. Next. 11. Further.', '12. Conclusion.'])
    assert r['was “the order is clear.”'] == ('paragraph', None)
    assert r['10. Next.'][1] == '10.' and r['11. Further.'][1] == '11.'
    assert leaves(['121.Earlier.', 'The court held “no”. 122.The issue.', '123.Next.'])['122.The issue.'][1] == '122.'
    for row in ('The sum is $ 6. A bill', 'The order of 3 May 6. Mentioned', 'Under rule 6. Details',
                'The $5,000 note 6.25 percent', 'As stated in 2021 at page 6. Noted',
                'The agreement of 2021, clause 6. Mentioned', 'The decision of 2021 4. Out of order.'):
        assert row in leaves(['5. First.', row, '7. Last.'])


def test_qic_compound_run_retains_sibling_labels():
    r = leaves(['الأمر القضائي', '.1نص', '.2نص الحكم.', 'خاتمة. الحكم', 'مقدمة  .1أولاً', '.2نص'])
    assert r['.2نص الحكم.'][1] == r['.2نص'][1] == '.2'
    assert 'الحكم' in r and 'مقدمة' in r
    r = leaves(['15. Text.', '6th ground of appeal 16. The matter.',
                'The hearing of 1 August 2024 17. A decision.', '18. More.'])
    assert r['6th ground of appeal'][0] == r['The hearing of 1 August 2024'][0] == 'heading'
    r = leaves(['9. The order', 'which stated “no”. 10. Details. The reasons for the order 11. More.', '12. Last.'])
    assert r['10. Details.'][1] == '10.' and r['11. More.'][1] == '11.'
    assert r['The reasons for the order'] == ('heading', None)


def test_qic_terminal_run_and_no_number_fragment():
    rows = leaves(['31. See authority (appeal) 28. In addition',
                   'the court held “final”. 32. More. 33. Hearing. 34. Conclusion.'])
    for n in ('32.', '33.', '34.'):
        assert n in [l for k, l in rows.values()]
    rows = leaves(['1. Summary of amounts: 2. Fees 3. Payment to be made:', '4. Next.'])
    assert '1.' not in rows and '2.' not in rows
    assert any(l == '1.' for k, l in rows.values())
