"""Sentence transitions in the QICDRC line rendition."""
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


def test_terminal_run_before_signature_and_compact_after_question():
    r = _rows('JUDGMENT', '5. Application.', '6. See section', '23.', '4',
              'order granted.” 7. Costs were agreed. 8.The sum is due.', 'By the Court,')
    assert r['7. Costs were agreed.'] == ('paragraph', '7.')
    assert r['8.The sum is due.'] == ('paragraph', '8.')
    r = _rows('JUDGMENT', '115. Was the', 'debt due? 116.I find it was.', '117.The claim succeeds.')
    assert r['116.I find it was.'] == ('paragraph', '116.')


def test_embedded_caption_and_numbered_transition():
    r = _rows('ORDER', 'Before: The Court --Judgment 1. The claim. 2. The order.',
              '3. Notice is required. Conclusion', '4. No costs.')
    for t in ('Judgment', 'Conclusion'):
        assert r[t][0] == 'heading'
    assert r['2. The order.'][1] == '2.'
    assert r['3. Notice is required.'][1] == '3.'


def test_rtl_order_in_panel_line_and_reasoning_before_later_title():
    r = _rows('الحكم', 'هيئة المحكمة --الأمر القضائي', '.1تقبل الدعوى. الحكم',
              'الوقائع .1يسري النص.', '.2صدر القرار.')
    assert r['الأمر القضائي'][0] == 'heading'
    assert r['.1تقبل الدعوى.'][1] == '.1'
    r = _rows('مقدمة  .1هذه الدعوى.', '.2صدر الحكم.', '.3طبقت المحكمة النص.',
              'الحكم:', '.4تقبل الدعوى.')
    assert r['.2صدر الحكم.'] == ('paragraph', '.2')


def test_do_not_split_report_page_or_title_in_prose():
    lines = ['28. See the decision [1982] A.C. 688. We agree.',
             '29. Reference to the Conclusion', '30. The appeal fails.',
             'The text of para. 31. Costs followed.', 'By the Court,']
    r = _rows('JUDGMENT', *lines)
    assert all(t in r for t in lines)


def test_early_order_and_restart_with_a_separate_title():
    r = _rows('الحكم', 'تقرر المحكمة', '.1تقبل الدعوى.', 'الحكم',
              '.1يسري النص.', '.2صدر القرار.')
    assert r['.1تقبل الدعوى.'][1] == '.1'
    r = _rows('الحكم', 'الأمر القضائي لإعطاء الإذن بالاستئناف  .1تقبل الدعوى. الحكم',
              'الوقائع الأساسية  .1يسري النص.', '.2صدر القرار.')
    assert r['.1تقبل الدعوى.'][1] == r['.1يسري النص.'][1] == '.1'
    assert r['الوقائع الأساسية'][0] == 'heading'


def test_quotation_intervening_in_outer_sequence():
    r = _rows('JUDGMENT', '5. Notice.', '6. The decision says:', '12. Order.',
              'End of quotation”. 7. I disagree. 8. Costs follow. 9. Time runs.', 'By the Court,')
    assert r['7. I disagree.'][1] == '7.'
    r = _rows('JUDGMENT', '5. Quotation:', '3. Consideration.', '4. End. 6. Review',
              'is closed. 7. Payment. 8. Costs.', 'By the Court,')
    assert r['6. Review'][1] == '6.'


def test_report_number_equal_to_current_number():
    line = '8. The previous decision was [2023] QIC (FC) 8. We follow it.'
    r = _rows('JUDGMENT', '7. Application.', line, '9. Costs.')
    assert line in r


def test_outer_rtl_transition_across_quoted_item_numbers():
    r = _rows('الحكم', '.5طلب.', '.6تضمن النص: .12هذه المادة.',
              'وتم الرد. .7وبعد المداولة في', 'الدعوى. .8القرار.')
    assert r['.7وبعد المداولة في'][1] == '.7'
    assert '.12هذه المادة.' not in r


def test_quoted_number_after_colon_not_outer_transition():
    t = '.3تشير إلى المادة التالية:  .3يجب الرد.'
    r = _rows('الحكم', '.2النص.', t, '.4القرار.')
    assert t in r


def test_vocalised_rtl_caption_on_final_order_item():
    for title in ('ال ُحكم', 'ا� ُحكم'):
        r = _rows('الأمر القضائي', '.1ترفض الدعوى. ' + title,
                  '2', '.1صدر القرار.', '.2تقرر المحكمة.')
        assert r[title][0] == 'heading'
        assert r['.1ترفض الدعوى.'][1] == r['.1صدر القرار.'][1] == '.1'


def test_order_caption_before_preamble_and_list():
    r = _rows('الحكم', 'صدر القرار. الأمر القضائي', 'بعد النظر في الطلب',
              'تقرر المحكمة:', '.1تقبل الدعوى.', '.2تصدر المحكمة.')
    assert r['الأمر القضائي'][0] == 'heading'


def test_no_rtl_caption_inside_sentence_or_without_boundary():
    t = '.3صدر الحكم.ا�حكم'
    r = _rows('الحكم', '.2صدر الحكم', t, '.4صدر القرار.')
    assert t in r and '.2صدر الحكم' in r


def test_restarted_list_shares_line_with_judgment_transition():
    r = _rows('الأمر القضائي', '.1ترفض الدعوى.', '.2لا مصروفات. ال ُحكم  .1طلب.',
              '.2صدر القرار.')
    assert r['ال ُحكم'][0] == 'heading'
    assert r['.1طلب.'][1] == '.1'


def test_compound_rtl_judgment_captions():
    for title in ('ال ُحكم تمهيد', 'ال ُحكم مقدمة'):
        r = _rows('الأمر القضائي', '.1ترفض الدعوى. ' + title, '.1طلب.', '.2صدر القرار.')
        assert r[title][0] == 'heading'


def test_judgment_followed_by_caption_with_number():
    r = _rows('الأمر القضائي', '.1ترفض الدعوى. ال ُحكم',
              'المعلومات الأساسية  .1طلب.', '.2صدر القرار.')
    assert r['ال ُحكم'][0] == 'heading'
    assert r['المعلومات الأساسية'][0] == 'heading'


def test_replacement_gutter_preserves_displaced_date_but_not_in_label():
    r = _rows('الحكم', '.1المسألة.', '� .2الأسباب.', '24 �� .3يناير ،2022 تقدم الطلب.', '.4النتيجة.')
    for line, label in [('.1المسألة.', '.1'), ('� .2الأسباب.', '.2'),
                        ('24 �� .3يناير ،2022 تقدم الطلب.', '.3'), ('.4النتيجة.', '.4')]:
        assert r[line] == ('paragraph', label), r


def test_replacement_gutter_is_never_enough_on_its_own():
    r = _rows('الحكم', '� .2الأسباب.', '2020 �� .3يناير ،2022 تقدم الطلب.', '.4النتيجة.')
    assert not any(x[1] for x in r.values())
