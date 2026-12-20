"""FX18 gazette AZ/UA (18 Dec 2026): the operative instruction after the enacting words ('... qərara alıram:') is a
provision, never preamble (60 AZ decrees); a point number glued to an ordinal ('2.19-1-ci hissə', AZ 365845) opens
the next point; an instruction that runs its first point on ('edilsin: 1.Həmin ...', AZ 2026-02-23-47) is followed
by the line-initial point 2; numbered table rows of a quoted operand ('1. Təcrübə    0 – 55', AZ 2026-04-06-95) are
never points; a UA appendix of the amended act quoted in the changes ('«Додаток 4 ...».', UA 2024-08-09-925: '«Додаток 3 ... Додаток 4 ...».') stays in
the attachment that quotes it, and a real attachment after the quotation still opens; enacting words run on
into the instruction on one line ('qərara alır: Azərbaycan ...', 35 AZ decisions such as 2026/155): the title block is
the preamble, that line the provision, the signer a signature."""
from compiler.tests.gazette.test_fx3b_points_cells_quotes import nodes

AZU = '2:az-azerbaycan-gazette-presidential-r2-recovered'
AZ_HEAD = ('Azərbaycan Respublikası Prezidentinin Fərmanı\n\nAzərbaycan Respublikası Konstitusiyasının 109-cu maddəsinin '
           '32-ci bəndini rəhbər tutaraq qərara alıram:\n\n')
AZ_SIGN = 'İlham Əliyev,\n\nAzərbaycan Respublikasının Prezidenti\n\nBakı şəhəri, 28 iyul 2025-ci il\n'
AZ_CAB = ('Azərbaycan Respublikası Nazirlər Kabinetinin Qərarı\n\nAzərbaycan Respublikası Konstitusiyasının 119-cu maddəsinin '
          'səkkizinci abzasını rəhbər tutaraq, Azərbaycan Respublikasının Nazirlər Kabineti qərara alır:\n\n')
AZ_CAB_SIGN = 'Əli ƏSƏDOV,\nAzərbaycan Respublikasının Baş naziri\n'

AZ_GLUED = AZ_HEAD + (
    'Azərbaycan Respublikası Prezidentinin 2019-cu il 11 aprel tarixli 622 nömrəli Fərmanı ilə təsdiq edilmiş Siyahıda '
    'aşağıdakı dəyişikliklər edilsin:\n\n1. 18-ci hissə ləğv edilsin.\n\n2.19-1-ci hissə aşağıdakı redaksiyada verilsin:\n\n'
    '"19-1. Nazirlik üzrə:\n\n19-1.1. müstəqil şöbələrin müdirləri.".\n\n') + AZ_SIGN
AZ_RUN_ON = AZ_CAB + (
    'Nazirlər Kabinetinin 2008-ci il 21 yanvar tarixli 11 nömrəli Qərarı ilə təsdiq edilmiş Qaydalarda aşağıdakı '
    'dəyişikliklər edilsin: 1.Həmin Qaydalara 4 nömrəli əlavəyə aşağıdakı məzmunda 1.4-1-ci bənd əlavə edilsin:\n\n'
    '1.4-1.    Bəhreyn Krallığı\n\n2. Həmin Qaydalara 5 nömrəli əlavəyə aşağıdakı məzmunda sətir əlavə edilsin:\n\n'
    '10-1.    Bəhreyn Krallığı, Manama şəhəri    3,462\n\n') + AZ_CAB_SIGN
AZ_TABLE = AZ_CAB + (
    'Nazirlər Kabinetinin 2025-ci il 3 aprel tarixli 99 nömrəli Qərarında aşağıdakı dəyişikliklər edilsin: 1. Qaydanın '
    '6.5-ci bəndində sözlər əvəz edilsin. 2. Meyarlar üzrə: 2.1. 2-ci hissədəki cədvəl aşağıdakı redaksiyada verilsin:\n\n'
    'Meyarlar    Qiymətləndirilir (bal ilə)\n1. Mütəxəssis olduğu sahədə təcrübəsi    0 – 55\n'
    '2. Ölkənin inkişaf istiqamətləri ilə uyğunluğu    0 – 20\n3. Maliyyə təminatı    0 – 15\n\n'
    '2.2. 3-cü hissə üzrə: 3.1-ci bəndə sözlər əlavə edilsin.\n\n') + AZ_CAB_SIGN

UA = ('КАБІНЕТ МІНІСТРІВ УКРАЇНИ\nПОСТАНОВА\nвід 9 серпня 2024 р. № 925\nКиїв\nПро внесення змін до постанови Кабінету '
      'Міністрів України від 18 березня 2022 р. № 314\nКабінет Міністрів України постановляє:\n1. Внести до постанови '
      'Кабінету Міністрів України від 18 березня 2022 р. № 314 зміни, що додаються.\n2. Ця постанова набирає чинності з '
      'дня її опублікування.\nПрем’єр-міністр України Д. ШМИГАЛЬ\nЗАТВЕРДЖЕНО\nпостановою Кабінету Міністрів України\n'
      'від 9 серпня 2024 р. № 925\nЗМІНИ,\nщо вносяться до постанови Кабінету Міністрів України від 18 березня 2022 р. '
      '№ 314\n1. Пункт 2 викласти в такій редакції:\n«2. Текст пункту.».\n2. Доповнити постанову додатками 3 і 4 такого '
      'змісту:\n«Додаток 3\nдо постанови Кабінету Міністрів України\nвід 18 березня 2022 р. № 314\nПЕРЕЛІК\nкодів.\n'
      'Додаток 4\nдо постанови Кабінету Міністрів України\nвід 18 березня 2022 р. № 314\nВІДОМОСТІ\n'
      'про перебування на обліку\nнайменування органу.».\nДодаток\nдо змін\nПЕРЕЛІК\nпунктів, що змінюються.\n')


def provs(out):
    return [(p, t) for k, t, _, p, _ in out if k == 'provision']


def test_az_instruction_is_a_provision_and_glued_point_opens():
    out = nodes(AZ_GLUED, AZU)
    pre = [t for k, t, *_ in out if k == 'preamble']
    assert len(pre) == 1 and pre[0].rstrip().endswith('qərara alıram:')
    p = provs(out)
    assert [x for x, _ in p] == [['text'], ['par:1'], ['par:2']]
    assert p[0][1].rstrip().endswith('dəyişikliklər edilsin:')
    assert p[1][1].strip() == '1. 18-ci hissə ləğv edilsin.'
    assert p[2][1].startswith('2.19-1-ci hissə') and '19-1.1. müstəqil' in p[2][1]


def test_az_run_on_first_point_then_line_initial_point_2():
    p = provs(nodes(AZ_RUN_ON, AZU))
    assert [x for x, _ in p] == [['text'], ['par:2']]
    assert '1.Həmin Qaydalara' in p[0][1] and '1.4-1.    Bəhreyn' in p[0][1]
    assert p[1][1].startswith('2. Həmin Qaydalara 5') and '10-1.' in p[1][1]


def test_az_numbered_table_rows_are_not_points():
    p = provs(nodes(AZ_TABLE, AZU))
    assert [x for x, _ in p] == [['text']]
    assert '3. Maliyyə təminatı' in p[0][1] and '2.2. 3-cü hissə' in p[0][1]


def test_ua_quoted_appendix_stays_in_the_changes():
    out = nodes(UA, '2:ua-courier-single-adoption-gazette-2024-r2')
    ann = [(p, t) for k, t, _, p, _ in out if k == 'annex']
    assert len(ann) == 2, [x for x, _ in ann]
    assert ann[0][1].startswith('ЗАТВЕРДЖЕНО') and '\nДодаток 4\n' in ann[0][1] and 'найменування органу.».' in ann[0][1]
    assert ann[1][1].startswith('Додаток\nдо змін')
    assert [x for x, _ in provs(out)] == [['par:1'], ['par:2']]


AZ_ONE_LINE = ('Azərbaycan Respublikası Nazirlər Kabinetinin 2015-ci il 8 iyul tarixli 262 nömrəli Qərarı ilə təsdiq edilmiş '
               '"Gəmi agenti haqqında Əsasnamə"də dəyişiklik edilməsi barədə\n\nAzərbaycan Respublikası Nazirlər Kabinetinin '
               'qərarı\n\n№ 155\nBakı şəhəri, 21 may 2026-cı il\n\nAzərbaycan Respublikası Konstitusiyasının 119-cu maddəsinin '
               'səkkizinci abzasını rəhbər tutaraq, Azərbaycan Respublikasının Nazirlər Kabineti qərara alır: Azərbaycan '
               'Respublikası Nazirlər Kabinetinin 2015-ci il 8 iyul tarixli 262 nömrəli Qərarı ilə təsdiq edilmiş Əsasnamənin '
               '5-ci hissəsində sözlər əvəz edilsin.\n\n') + AZ_CAB_SIGN


def test_az_enacting_words_run_on_into_the_instruction():
    out = nodes(AZ_ONE_LINE, '2:az-azerbaycan-gazette-cabinet-r2-b1')
    pre = [t for k, t, *_ in out if k == 'preamble']
    assert len(pre) == 1 and pre[0].startswith('Azərbaycan Respublikası Nazirlər Kabinetinin 2015') and '№ 155' in pre[0]
    p = provs(out)
    assert [x for x, _ in p] == [['text']] and 'qərara alır: Azərbaycan' in p[0][1] and 'ƏSƏDOV' not in p[0][1]
    assert [t for k, t, *_ in out if k == 'signature'][0].startswith('Əli ƏSƏDOV')
