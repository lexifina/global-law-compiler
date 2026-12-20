"""Signers before dates or attachments and order headers with the same city/date."""
import pytest

from .test_verify3_fdb1c89 import _lay, _owner
from .test_repoact import all_pass, bundle, rec


def _check(src, **kw):
    lines, cs = _lay(src)
    for prefix, step in kw.items():
        got = _owner(lines, cs, prefix)
        assert len(got) == 1 and got[0][1] == [step], (prefix, got)
    b, _ = bundle([(rec('signature'), src.encode())])
    all_pass(b)


RU = 'Президент Российской Федерации '
PLACE = '\n\nМосква, Кремль\n\n25 июля 2002 года\n\n№ 12-ФЗ\n'


@pytest.mark.parametrize('head', ['Установить порядок.', 'Статья 1. Правила\nОбщие нормы.\nСтатья 2. Сроки\nТекст.'])
def test_president_before_kremlin_date(head):
    _check(head + '\n\n' + RU + 'А.Ббб' + PLACE, **{RU: 'furn:signature', 'Москва': 'furn:signature'})


def test_executive_powers_not_signature():
    _check('Текст.\n' + RU + 'и Правительство Российской Федерации' + PLACE, **{RU: 'text'})


LV = ('Ministru kabineta rīkojums Nr. 338\nRīgā 1996.gada 14.augustā (prot.nr. 41 32.§)\n'
      'Par piemērošanu\n1. Noteikt kārtību.\n2. Izpilde.\n')


@pytest.mark.parametrize('signers', ['Ministru prezidents A.Āāā',
                                     'Ministru prezidents\nA.Āāā\nFinansu ministrs\nB.C.Ddd',
                                     'Ministru prezidents A. AAA\nMinistru prezidenta biedrs B. BBB',
                                     'Ministru prezidents A.Aaa\nVides ministrs,\nMinistru prezidenta biedrs C.Ccc',
                                     'Ministru prezidents A.Aaa\nIekšlietu ministra vietā -\nsatiksmes ministrs C.Ccc'])
def test_lv_header_and_last_offices(signers):
    _check(LV + signers + '\n', **{'Rīgā': 'note:publisher', '2. Izpilde': 'text',
                                   'Ministru prezidents': 'furn:signature', signers.splitlines()[-1]: 'furn:signature'})


def test_lv_approval_marks_distinct_attachment():
    src = ('Lēmums\n1. Izpilde.\nLatvijas Republikas Ministru Padomes priekšsēdētājs I. AAA\n'
           'Latvijas Republikas Ministru Padomes Valsts kancelejas vadītājs V.\nBBB\nRīgā 1993. gada 26. aprīlī\n'
           'APSTIPRINĀTI\nar Latvijas Republikas Ministru Padomes\n1993. gada 26. aprīļa lēmumu\nNoteikumi\n')
    _check(src, **{'1. Izpilde': 'body', 'Latvijas Republikas': 'furn:signature', 'Rīgā': 'furn:signature',
                   'APSTIPRINĀTI': 'ann:lv'})


@pytest.mark.parametrize('t', ['Ministru prezidents sasauc sēdi.', 'Ministru prezidents A.Aaa\n3. Noteikt maksu.'])
def test_lv_responsibilities(t):
    lines, cs = _lay(LV + t + '\n')
    assert _owner(lines, cs, 'Ministru prezidents')[0][0] == 'provision'


BH = 'القرار\n\nمادة -1-\n\nالقانون\n\nمادة - 2 -\n\nينشر هذا القرار.\n\n'
MIN = 'وزير الصحة\n\nاسم آخر\n\n'
DATE = 'صدر بتاريخ: 24 شوال 1441هـ\n\nالموافق: 16 يونيو 2020م\n'


@pytest.mark.parametrize('when', [DATE, 'صدر في 23 ربيع الثاني 1405هـ\n\nالموافق 15 يناير 1985م\n',
                                  'صدر في: 27 رمضان 1423 هـ\n\nالـمـوافـق: 2 ديسمبر 2002 م\n',
                                  'صدر في قصر الرفاع:\n\nبتاريخ: 21 جمادى الآخرة 1427هـ\n\nالموافق: 17 يوليو 2006 م\n'])
def test_bh_two_dates_and_order(when):
    _check(BH + MIN + when, **{'القانون': 'art:1', 'ينشر': 'art:2', 'وزير': 'furn:signature',
                                'صدر': 'furn:signature', when.splitlines()[-1]: 'furn:signature'})


@pytest.mark.parametrize('title,expected', [('بيان بأسماء المؤسسين', 'ann:bh'),
                                            ('عقد تأسيس جمعية', 'ann:bh'),
                                            ('نص آخر', 'unp:following_instrument')])
def test_bh_do_not_consume_attachments(title, expected):
    _check(BH + MIN + DATE + '\n' + title + '\n\n1- س\n', **{'الموافق': 'furn:signature', title: expected})


def test_bh_starts_inside_attachment_stay():
    src = ('المادة الأولى\n\nالأحكام\n\nالمادة الثانية\n\nينشر القرار.\n\n' + MIN + DATE +
           '\nلائحة تنظيم الشئون\n\nمادة (1)\n\nالتعاريف\n\nمادة (2)\n\nالشروط\n')
    _check(src, **{'وزير': 'furn:signature', 'الموافق': 'furn:signature', 'لائحة': 'ann:bh',
                   'التعاريف': 'art:1', 'الشروط': 'art:2'})


def test_bh_date_alone_not_enough():
    lines, cs = _lay(BH + DATE)
    assert _owner(lines, cs, 'صدر')[0][0] == 'provision'


@pytest.mark.parametrize('role', [
    'رئيس مجلس الوزراء', 'محافظ مصرف البحرين المركزي', 'أمير دولة البحرين',
    'رئيس مجلس إدارة الهيئة', 'وزير العدل\n\nوالشئون الإسلامية والأوقاف',
    'وزير الداخلية\n\nالفريق أول ركن', 'وزيرة التنمية الاجتماعية',
    'وزير العدل والشئون الإسلامية\n\nرئيس اللجنة العليا للإشراف العام على سلامة\n\nانتخاب أعضاء مجلس النواب',
])
def test_bahrain_office_and_name_between_effect_and_dates(role):
    from .test_shared_boundaries import _nodes
    sign = role + '\n\nد. اسم آخر\n\nصدر بتاريخ: 24شوال 1441هـ.\n\nالـمـوافـق : 16 يونيو2020م.'
    rows, _ = _nodes(BH + sign + '\n\nجدول رقم (1)\n\nالحدود', 'n:bh', lang='ar')
    assert [n['kind'] for n, _ in rows] == ['preamble', 'provision', 'provision', 'furniture', 'annex']
    assert rows[2][1].strip().endswith('ينشر هذا القرار.')
    assert rows[3][1].strip() == sign
    assert rows[4][1].strip() == 'جدول رقم (1)\n\nالحدود'


@pytest.mark.parametrize('first,second', [('مادة –1–', 'مادة – 2 –'), ('مادة أولى', 'مادة ثانية'),
                                         ('(مادة أولى)', '(مادة ثانية)'), ('" المادة الأولى "', '" المادة الثانية "')])
@pytest.mark.parametrize('sign', ['اسم آخر\n\nأمير دولة البحرين', 'أمير دولة البحرين\n\nاسم آخر'])
def test_bahrain_palace_pair_before_attachment(first, second, sign):
    from .test_shared_boundaries import _nodes
    intro = BH.replace('مادة -1-', first).replace('مادة - 2 -', second)
    end = sign + '\n\nصدر بقصر الرفاع:\n\nبتاريخ 30 ذي الحجة 1393\n\nالموافق 3 فبراير 1973'
    rows, _ = _nodes(intro + end + '\n\nملخص\n\nالنظام الأساسي', 'n:bh', lang='ar')
    assert [s.strip() for n, s in rows if n['kind'] == 'furniture'] == [end]
    assert [n['label_raw'] for n, _ in rows if n['kind'] == 'provision'] == [first, second]
    assert rows[-1][0]['kind'] == 'annex'


@pytest.mark.parametrize('front,dates,unit', [
    ('رئيس مجلس الوزراء\n\nاسم آخر', DATE.split('\n')[0], 'n:bh'),
    ('رئيس مجلس الوزراء\n\nاسم آخر', DATE, 'n:om'),
    ('على رئيس مجلس الوزراء\n\nتنفيذ هذا القانون', DATE, 'n:bh'),
    ('رئيس مجلس الوزراء\n\nينشر هذا القرار.', DATE, 'n:bh'),
])
def test_bahrain_requires_office_name_and_two_dates(front, dates, unit):
    from .test_shared_boundaries import _nodes
    rows, _ = _nodes(BH + front + '\n\n' + dates, unit, lang='ar')
    assert not any(n['kind'] == 'furniture' and front in s for n, s in rows)


@pytest.mark.parametrize('role,dates', [
    ('وزير الإسكان', 'حرر في : 4 رمضان 1423 هـ\nالموافق : 9 نوفمبر 2002 م'),
    ('رئيس مجلس الوزراء', 'صدر بتاريح: 5 رمضان 1425هـ\nالموافق: 19 أكتوبر 2004م'),
    ('محافظ مصرف البحرين المركزي', 'صدر بتاريخ: 11 جمادى الآخرة 1929 هـ\nالموافق: 15 يونيو 2008 م'),
    ('أمير دولة البحرين', 'صدر في قصرالرفاع\nبتاريخ: 15 جمادى الآخرة 1427 هـ\nالموافق: 11 يوليو 2006 م'),
    ('وزير الصحة', 'صدر بتاريخ 14 رمضان 1396هـ\nالموافق 8/9/ 1976م'),
    ('وزير العمل', 'صدر في 12/8/1976م\nالموافق 16 شعبان 1396هـ'),
    ('وزير التجارة\nرئيس مجلس إدارة\nسوق البحرين للأوراق المالية', DATE),
    ('رئيس المجلس الأعلى للصحة\nالفريق طبيب', DATE),
    ('وزير الداخلية\nالفريق أول', DATE),
    ('وزير الصناعة والتجارة\nالقائم بأعمال وزير السياحة', DATE),
    ('محافظ مؤسسة نقد البحرين', DATE),
])
def test_bahrain_dates_in_either_order_and_wrapped_offices(role, dates):
    from .test_shared_boundaries import _nodes
    end = role + '\nاسم آخر\n' + dates
    rows, _ = _nodes(BH + end, 'n:bh', lang='ar')
    assert [s.strip() for n, s in rows if n['kind'] == 'furniture'] == [end.strip()]


OM = ('القرار\nالمادة الأولى\nيعمل بأحكام اللائحة المرفقة.\nالمادة الثانية\n'
      'ينشر هذا القرار في الجريدة الرسمية.\n')
OM_S = 'صدر في: ٢ من جمادى الأولى ١٤٤٥هـ\nالموافق: ١٦ من نوفمبر ٢٠٢٣م\nد. اسم آخر\nرئيس مجلس الإدارة\n'
OM_P = 'نشر في عدد الجريدة الرسمية رقم (١٥٢١) الصادر في ١٧ من نوفمبر ٢٠٢٣م.'
OM_A = 'لائحة تنظيم العمل\nالفصل الأول\nتعريفات وأحكام عامة\nالمادة (١)\nتعريف.\nالمادة (٢)\nالإدارة.'


@pytest.mark.parametrize('sig', [OM_S, OM_S.replace('د. ', 'المهندس / ').replace('الموافق:', 'الموافق :'),
                                  'صدر في: ٥ / ٧ / ١٤٣٧هـ\nالموافق: ١٣ / ٤ / ٢٠١٦م\nاسم آخر\nوكيل وزارة التجارة\nرئيس مجلس الإدارة\n'])
def test_oman_gazette_between_signer_and_attached_rules(sig):
    from .test_shared_boundaries import _nodes
    rows, _ = _nodes(OM + sig + OM_P + '\n' + OM_A, 'n:om', lang='ar')
    assert next(s.strip() for n, s in rows if 'ينشر هذا' in s).endswith('الجريدة الرسمية.')
    assert [(n['kind'], s.strip()) for n, s in rows if 'صدر في' in s or 'نشر في عدد' in s] == [
        ('furniture', sig.strip()), ('note', OM_P)]
    assert [(n['kind'], s.strip()) for n, s in rows if 'لائحة تنظيم' in s or 'الفصل الأول' in s] == [
        ('heading', 'لائحة تنظيم العمل'), ('heading', 'الفصل الأول\nتعريفات وأحكام عامة')]


@pytest.mark.parametrize('unit,publication', [('n:om', 'نشر في عدد الصحيفة.'), ('n:kw', OM_P)])
def test_oman_requires_local_publication_notice(unit, publication):
    from .test_shared_boundaries import _nodes
    rows, _ = _nodes(OM + OM_S + publication + '\n' + OM_A, unit, lang='ar')
    assert not any(n['kind'] == 'furniture' and 'صدر في' in s for n, s in rows)
