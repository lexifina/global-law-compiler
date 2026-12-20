"""FLAG-20309: buried paragraph onsets and section captions in QICDRC lines (QA11 classes)."""
from courts_repo import extra, rules_qa


def _rows(*lines):
    data = ('---\ncourt: Qatar International Court\n---\n# Case\n' + '\n'.join(lines)).encode()
    us = rules_qa.units(data, 'line')
    result = rules_qa.classify(us, data, {})
    nodes = [dict(kind=k, segments=[('t', s, z, None)])
             for (_, k), (s, z, _) in zip(result['labels'], us, strict=True)]
    extra.amend(dict(decision=[dict(court_id='qa-repo-qicdrc', decision_id='i')],
                     node=nodes, text=[dict(text_sha256='t')], _blobs={'t': data}), {})
    last = 0
    for a, z, t in us:
        assert a >= last and not data[last:a].decode().strip()
        assert data[a:z].decode() == t
        last = z
    assert not data[last:].decode().strip()
    return {t: (n['kind'], n.get('label_raw')) for (_, _, t), n in zip(us, nodes)}


def test_rtl_section_title_before_last_onset():
    r = _rows('الحكم', '.68قررت المحكمة.', '.69رفضت المحكمة الطلب.', 'الخلاصة  .70ترفض الدعوى.')
    assert r['الخلاصة'][0] == 'heading'
    assert r['.70ترفض الدعوى.'] == ('paragraph', '.70')


def test_rtl_preamble_title_before_first_onset():
    r = _rows('الحكم', 'تمهيد  .1تقدم المدعي بالطلب.', '.2قررت المحكمة.', '.3ترفض الدعوى.')
    assert r['تمهيد'][0] == 'heading'
    assert r['.1تقدم المدعي بالطلب.'] == ('paragraph', '.1')


def test_rtl_title_after_quoted_restart():
    r = _rows('الحكم', '.9قررت المحكمة.', '.10نص البند:', '.1يتحدد الضرر.', '.2وتعتبر الخسارة.',
              'التكاليف  .11يتحمل المدعى عليه التكاليف.', '.12ترفض الدعوى.')
    assert r['التكاليف'][0] == 'heading'
    assert r['.11يتحمل المدعى عليه التكاليف.'] == ('paragraph', '.11')


def test_rtl_onset_after_signature_line():
    r = _rows('الحكم', '.17قررت المحكمة.', '.18لا أعتبر ذلك سببا كافيا.', 'صدر عن المحكمة،',
              '.19ترفض المحكمة الطلب.', '[توقيع]')
    assert r['.19ترفض المحكمة الطلب.'] == ('paragraph', '.19')


def test_rtl_outer_sequence_after_quoted_article():
    r = _rows('الحكم', '.22قررت المحكمة.', '.23رأت المحكمة ذلك.',
              'مقدار التعويض عن إساءة استعمال الحق  .24يحدد القانون التعويض وفقا للمادتين',
              'المادة 201', '.1يتحدد الضرر بالخسارة.', '.2وتعتبر الخسارة نتيجة طبيعية.',
              'المادة 202 يشمل التعويض الضرر', 'ولو كان أدبيا.',
              '.25اشتمل تقدير الدائرة على مبلغ.', '.26ترفض الدعوى.')
    assert r['.24يحدد القانون التعويض وفقا للمادتين'] == ('paragraph', '.24')
    assert r['.25اشتمل تقدير الدائرة على مبلغ.'] == ('paragraph', '.25')


def test_caption_after_sentence_end():
    r = _rows('JUDGMENT', '2. Reasons were given.',
              'The costs are reserved. Background 3. The application was filed.', '4. Further reasons.')
    assert r['Background'][0] == 'heading'
    assert r['3. The application was filed.'] == ('paragraph', '3.')
    assert r['The costs are reserved.'][0] == 'paragraph'


def test_long_caption_after_ellipsis():
    r = _rows('JUDGMENT', '66. We consider it helpful to express a view.',
              'It is set out above ... The procedure for an appeal 67. An appeal lies with permission.',
              '68. Permission is refused.')
    assert r['The procedure for an appeal'][0] == 'heading'
    assert r['67. An appeal lies with permission.'] == ('paragraph', '67.')


def test_caption_at_line_start():
    r = _rows('JUDGMENT', '17. The total is QAR 100,000.',
              'The costs in respect of the appeal 18. The sum claimed is QAR 5,000.',
              '19. The findings of fact we make are:')
    assert r['The costs in respect of the appeal'][0] == 'heading'
    assert r['18. The sum claimed is QAR 5,000.'] == ('paragraph', '18.')


def test_wrapped_sentence_then_onset():
    r = _rows('JUDGMENT', '9. The Agreement applies to the harm in',
              'relation to the harm and the other circumstances 10. Applying that rule, the claim fails.',
              '11. We therefore find for the Claimant.')
    assert r['10. Applying that rule, the claim fails.'] == ('paragraph', '10.')


def test_references_are_not_onsets():
    # A capitalised line-start caption before N. is the older caption rule's case
    # (xfail in tests/regressions/test_qic_boundary_b.py); these cover the new pass.
    for line in ('the citation is to Background 3. It is not disputed.',
                 'The parties agreed under Article 3. The court agreed.',
                 'The balance is QAR 3. The sum is due.'):
        r = _rows('JUDGMENT', '2. Reasons were given.', line, '4. Costs are reserved.')
        assert r[line] == ('paragraph', None), line


def test_existing_onset_not_duplicated():
    line = 'as noted in the Reply 3. It is late.'
    r = _rows('JUDGMENT', '2. Reasons were given.', line, '3. The claim fails.', '4. Costs.')
    assert line in r


def test_inline_list_numbers_are_not_onsets():
    r = _rows('JUDGMENT', '1. Summary of amounts: 2. Fees 3. Payment to be made:', '4. Next.')
    assert '1.' not in r and '2.' not in r


def test_quoted_list_inside_paragraph_not_labelled():
    line = 'The letter stated: you have: 1. Breached duties; 2. Operated abroad; and'
    r = _rows('JUDGMENT', '5. Facts.', '6. The termination followed.', line, '3. Failed to disclose.', '7. Costs.')
    assert line in r


# QA12 residual classes (V3 QA11 events i1356, i1375, i1463, i1475, i1836)
_PAD = ['Filler sentence number {} of the reasons, with no number.'.format(k) for k in range(3)]


def test_caption_with_and_after_sentence_end():
    r = _rows('8. The Claimant filed a claim.', '9. Small Claims procedure applies.',
              *_PAD, '10. The Claimant seeks relief.',
              'Apply to this case the Small Claims procedure (Practice Direction no. 1 of 2022). '
              'The Defence and Counterclaim 11. Mr B disputes the liability to pay.',
              '12. The Court finds for the Claimant.')
    assert r['11. Mr B disputes the liability to pay.'] == ('paragraph', '11.')
    assert r['The Defence and Counterclaim'][0] == 'heading'


def test_reference_noun_caption_still_kept():
    assert rules_qa._stop_caption('No. 1 of 2022). The Defence and Counterclaim')
    for prefix in ('It applies. See Practice Direction', 'It applies. Under Small Claims Rule',
                   'It applies. As set out in Article', 'see the Defence and Counterclaim'):
        assert not rules_qa._stop_caption(prefix), prefix


def test_line_leading_twin_outside_bracket():
    r = _rows('8. The Claimant applied.', '9. The Court heard the application.',
              'We award that sum to the Claimant. The application for permission to appeal 10. '
              'Permission to appeal against the decision is also refused.', '11. Costs follow.',
              '12. So ordered.', *_PAD, 'Annex', '10. Disposal', '10.1 The Applicant asks for relief.')
    assert r['10. Permission to appeal against the decision is also refused.'] == ('paragraph', '10.')
    assert r['The application for permission to appeal'][0] == 'heading'


def test_next_number_also_buried():
    r = _rows('13. The Court considered the claim.', '14. The Defendant was served.',
              'He should bear the costs of defending this claim. Costs orders 15. The Court made '
              'the following orders.', 'Those orders stand.', 'They were not appealed.',
              'For completeness: 16. The Court reserved interest.', 'That was later decided.',
              '17. The appeal is dismissed.')
    assert r['15. The Court made the following orders.'] == ('paragraph', '15.')


def test_previous_number_far_with_next_on_same_line():
    r = _rows('26. The Liquidator claims fees.', '27. The Respondent objects.', *(_PAD * 5),
              'This is proportionate. Conclusion 28. The fees are allowed as discussed in this '
              'judgment in the sum stated. 29. There is no order as to costs.')
    assert r['Conclusion'][0] == 'heading'
    assert r['28. The fees are allowed as discussed in this judgment in the sum stated.'] == ('paragraph', '28.')
