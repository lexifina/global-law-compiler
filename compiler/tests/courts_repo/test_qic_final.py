"""W9 (17 Dec): the last number of a QICDRC list has no successor to corroborate it, and a
dated table cell ("20-Apr23") is not a numbered item. Controls keep references and prose inline."""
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


_PAD = ['Filler sentence number {} of the reasons, with no number.'.format(k) for k in range(3)]


def test_final_english_number_after_sentence_end():
    r = _rows('170. The Claimant applied.', '171. No counterclaim is made.',
              '172. Interest runs from the date of the claim until the date of payment. '
              '173.Although Mr W did not succeed on every issue, he is entitled to costs.',
              'By the Court,', '[signed] Justice A')
    assert r['173.Although Mr W did not succeed on every issue, he is entitled to costs.'] == ('paragraph', '173.')
    assert not any(v[0] == 'heading' for k, v in r.items() if k.startswith('Interest'))


def test_final_english_number_control_reference_stays_inline():
    r = _rows('170. The Claimant applied.', '171. No counterclaim is made.',
              '172. Interest runs as set out in paragraph 171. The Court so orders.',
              'By the Court,')
    assert all(v[1] != '172.' or k.startswith('172.') for k, v in r.items())
    assert not any(k.startswith('The Court so orders') for k in r)


def test_final_english_number_control_sequence_continues():
    # a later 173 exists line-leading: the buried one is not the onset
    r = _rows('171. No counterclaim is made.', '172. It is ordered. 173.Although stated, see below.',
              *_PAD, '173. The Court orders costs.', '174. So ordered.')
    assert r['173. The Court orders costs.'] == ('paragraph', '173.')
    assert not any(k.startswith('173.Although') for k in r)


def test_final_rtl_number_at_gutter():
    r = _rows('الحكم', '.39من الجلي أن المركز يحتاج إلى اللوائح.',
              '.40للأسباب المبينة أعلاه تؤكد المحكمة النتيجة  .41فلهذه الأسباب تقضي المحكمة برفض الطلب.',
              'صدر عن المحكمة،')
    assert r['.41فلهذه الأسباب تقضي المحكمة برفض الطلب.'] == ('paragraph', '.41')


def test_final_rtl_number_control_later_sequence():
    # .41 recurs later as the real onset: the gutter one stays inline
    r = _rows('الحكم', '.39من الجلي أن المركز يحتاج إلى اللوائح.',
              '.40تؤكد المحكمة النتيجة  .41كما ورد في الحكم',
              '.41فلهذه الأسباب تقضي المحكمة برفض الطلب.', '.42يلزم المدعي بالتكاليف.')
    assert not any(k.startswith('.41كما') for k in r)


def test_final_rtl_caption_is_heading():
    r = _rows('الحكم', '.21من الجلي أن المركز يحتاج إلى اللوائح.', 'الخاتمة  .22بناء على ما تقدم نحن مقتنعون بالقرار.',
              'صدر عن المحكمة،')
    assert r['الخاتمة'][0] == 'heading'
    assert r['.22بناء على ما تقدم نحن مقتنعون بالقرار.'] == ('paragraph', '.22')


def test_final_rtl_caption_after_sentence_end():
    r = _rows('الحكم', '.17تقرر المحكمة ما يلي.',
              'مبلغ قدره 1,500 ريال قطري. النتيجة التي خلصت إليها المحكمة  .18تلزم المدعى عليها بالسداد.',
              'صدر عن المحكمة،')
    assert r['النتيجة التي خلصت إليها المحكمة'][0] == 'heading'
    assert r['.18تلزم المدعى عليها بالسداد.'] == ('paragraph', '.18')


def test_final_rtl_continuation_is_not_heading():
    # the end of the previous reason (digits, brackets) before the last number is no caption
    r = _rows('الحكم', '.7قررت المحكمة.', 'في الفقرتين 13.10 و13.11  .8وحيث إنه لم يعرض أمامنا شيء.', 'صدر عن المحكمة،')
    assert all(v[0] != 'heading' for k, v in r.items() if 'الفقرتين' in k)


def test_dated_table_cell_has_no_printed_label():
    from courts2 import printed
    assert printed.DAY_MONTH.match('20-Apr23') and printed.DAY_MONTH.match('30-Oct-2024')
    assert not printed.DAY_MONTH.match('20- The Court') and not printed.DAY_MONTH.match('2- Apr')


def test_closing_formula_after_last_reason_is_signature():
    r = _rows('13. The Court so finds.', '14. The application is dismissed. The costs must be paid by the Defendant. '
              'By the Court Justice Arthur Hamilton', 'Representation The Claimant was represented by Mr A.')
    assert r['14. The application is dismissed. The costs must be paid by the Defendant.'] == ('paragraph', '14.')
    assert r['By the Court'][0] == 'signature' and r['Justice Arthur Hamilton'][0] == 'signature'


def test_arabic_closing_formula_after_last_reason():
    r = _rows('الحكم', '.12تقرر المحكمة رفض الطلب.', '.13ولكن ما يهم الآن هو أن يتم حل هذا النزاع. بهذا أمرت المحكمة،',
              'حضرة القاضي جورج أريستيس')
    assert r['.13ولكن ما يهم الآن هو أن يتم حل هذا النزاع.'] == ('paragraph', '.13')
    assert r['بهذا أمرت المحكمة،'][0] == 'signature'


def test_closing_words_in_prose_stay_inline():
    r = _rows('13. The Court so finds.', '14. As held earlier. By the Court of Appeal the order was varied.',
              '15. The order stands.')
    assert r['14. As held earlier. By the Court of Appeal the order was varied.'] == ('paragraph', '14.')
    r = _rows('الحكم', '.12تقرر المحكمة. صدر عن المحكمة الابتدائية حكم بتاريخ لاحق.', '.13ترفض الدعوى.')
    assert r['.12تقرر المحكمة. صدر عن المحكمة الابتدائية حكم بتاريخ لاحق.'] == ('paragraph', '.12')


def test_arabic_closing_with_bracketed_signature_variants():
    for sig in ('[التوقيع]', '][التوقيع', '[موقّع] القاضي آرثر هاميلتون', '[مو ّقع]'):
        r = _rows('الحكم', '.9تقرر المحكمة.', '.10ترفض الدعوى في ضوء الفصل في القضية ككل. بهذا أمرت المحكمة، ' + sig)
        assert r['.10ترفض الدعوى في ضوء الفصل في القضية ككل.'] == ('paragraph', '.10'), sig
        assert r['بهذا أمرت المحكمة،'][0] == 'signature', sig
