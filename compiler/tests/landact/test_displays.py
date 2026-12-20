"""Common start proposals are not a substitute for the instrument's numbering."""
import pytest
from .test_ordinals import read, IN


SCHEDULE = '\nTHE SCHEDULE\n[See section 3(k) and section 4]\nTable'


def test_terminal_schedule_after_paired_low_quote():
    body = IN.replace('certain words', 'Group „A‟ staff') + SCHEDULE
    p = read('2:in-central', body)
    assert [s for k, _, s in p if k == 'annex'] == [SCHEDULE.strip()]
    assert not any('SCHEDULE' in s for k, _, s in p if k == 'provision')
    p = read('2:in-central', body.replace('grants.', 'grants as follows: “')+'”')
    assert not any(k == 'annex' for k, _, _ in p)


ORDER = ('Решение органа\nВ соответствии с законом\nРЕШИЛО:\n'
         '## 1. Приложение №2 к решению изложить в новой редакции.\n'
         '## 2. Настоящее решение вступает в силу со дня опубликования.\n'
         'Председатель\nПриложение\nПриложение №2\nк решению Собрания\nот 25.12.2025')


def test_cover_above_printed_number_is_not_an_extra_attachment():
    p = read('l:ru-gorod', ORDER)
    assert [l for k, l, _ in p if k == 'provision'] == ['1.', '2.']
    assert [s for k, _, s in p if k == 'annex'] == [ORDER[ORDER.index('\nПриложение')+1:]]
    assert [s for k, _, s in p if k == 'enacting_words'] == ['РЕШИЛО:']


ACT = ('Постановление округа\nАдминистрация округа   п о с т а н о в л я е т:\n'
       '1. Утвердить регламент.\n2. Признать утратившим силу решение.\n'
       '3.Опубликовать акт.\n4. Настоящее постановление вступает в силу.\n'
       '5. Контроль за исполнением.\nГлава округа\nПриложение\nУТВЕРЖДЁН\n'
       'постановлением Администрации\nот 15.02.2026\n1. Общие положения\n1.1. Начало\n'
       '1.1.1. Термины\n1.2. Действие\n2. Решения\n2.1. Сроки\n'
       'Приложение № 1\nк административному\nрегламенту\nПеречень\n1.\nА\n2.\nБ')


def test_decimal_parents_but_not_number_column():
    p = read('l:ru-gorod', ACT.replace('\n', '\r\n'))
    assert [l for k, l, _ in p if k == 'provision'][:5] == ['1.', '2.', '3.', '4.', '5.']
    assert [s for k, _, s in p if k == 'enacting_words'] == ['п о с т а н о в л я е т:']
    assert [l for k, l, _ in p if k == 'paragraph'] == ['1.', '1.1.', '1.1.1.', '1.2.', '2.', '2.1.']
    assert sum(k == 'annex' for k, _, _ in p) == 2


BYE = ('DISTRICT COUNCIL\nBye-Laws made by the District Council for the government of its District:-\n'
       'INTERPRETATION\n  1.   In these Bye-Laws:-\n“place” means a street.\n'
       'EXTENT\n  2.   (1) These Bye-Laws apply to the district.\n'
       'REVOCATION\n3    Any person may apply.\nCITATION\n4.   These Bye-Laws may be cited.\n'
       'SCHEDULE\nTHE FOLLOWING ARE DESIGNATED PLACES:-\nAREA\n1. Main Street')


def test_detached_display_caption_with_bare_number():
    p = read('l:gb-council', BYE)
    assert [l for k, l, _ in p if k == 'provision'] == ['1.', '2.', '3', '4.']
    assert any(k == 'heading' and s == 'REVOCATION' for k, _, s in p)
    assert [s for k, _, s in p if k == 'annex'] == [BYE[BYE.index('SCHEDULE'):]]


@pytest.mark.parametrize('cc,s', [('ru', ORDER.replace('## 2.', '## 3.')), ('ru', ACT.replace('Опубликовать', 'опубликовать')),
                                 ('gb', BYE.replace('EXTENT', 'see extent')), ('gb', BYE.replace('3    ', '5    '))])
def test_no_ordinary_number_run_for_fragments(cc, s):
    p = read('l:'+cc+'-town', s)
    assert not any(k == 'provision' and l == '1.' for k, l, _ in p)


TITLE = 'ORDENANZA GENERAL\nAPLICACIÓN LOCAL\n'
EC = TITLE + 'expide la siguiente:\n' + TITLE + ''.join(
    f'SECCIÓN {s}\nGENERAL\nParágrafo I\nPRIMERA\nPARTE\nPágina {i} de 3\n'
    f'Art. Innumerado ({i}).- Aplicación.\n'+'texto.\n'*8 for i, s in enumerate(('I','II','III'), 1))


def test_nested_innumerado():
    p = read('l:ec-city', EC)
    assert [l for k, l, _ in p if k == 'provision'] == [f'Art. Innumerado ({i}).-' for i in (1, 2, 3)]
    assert sum(k == 'division' for k, _, _ in p) == 6
    assert [s for k, l, s in p if k == 'enacting_words'] == ['expide la siguiente:']
    assert all('Página' not in s for k, l, s in p if k == 'provision')
    for bad in [EC.replace('(2)', '(3)'), EC.replace('expide', 'véase'), EC.replace('Aplicación.', '«Aplicación.', 1)]:
        assert not any(k == 'provision' and (l or '').startswith('Art. Innumerado') for k, l, _ in read('l:ec-city', bad))


@pytest.mark.parametrize('text', ['Página  1  de  3', 'Pagina 1 de 3', 'Página 1/3'])
def test_counted_folios_after_article(text):
    body = EC.replace('SECCIÓN II\n', text + '\nSECCIÓN II\n')
    p = read('l:ec-city', body)
    assert [l for k, l, _ in p if k == 'provision'] == [f'Art. Innumerado ({i}).-' for i in (1, 2, 3)]
    assert sum(k == 'furniture' and s == text for k, _, s in p) == 1


@pytest.mark.parametrize('text', ['2026', 'Página 3 de 3 del informe', 'Página 23', '1/3'])
def test_folio_guard_preserves_references_and_numbers(text):
    p = read('l:ec-city', EC.replace('SECCIÓN II\n', text + '\nSECCIÓN II\n'))
    assert any(k == 'provision' and s.endswith('\n' + text) for k, _, s in p)


BR = 'DECRETO N. 12\nRegulamento\n' + ''.join(
    f'TITULO {s}\nUNIFORME\n' + 'Disposição geral.\n'*8 +
    f'Calças. {i}. - De brim.\n' for i,s in enumerate(('I','II','III'), 1))


def test_decree_category_precedes_number():
    p = read('2:br-originais', BR.replace('2. - De', '2 -De'))
    assert [l for k, l, _ in p if k == 'provision'] == ['1.', '2', '3.']
    assert [s for k, _, s in p if k == 'heading'].count('Calças.') == 3
    assert sum(k == 'division' for k, _, _ in p) == 3
    for bad in (BR.replace('2.', '4.'), BR.replace('Calças.', 'A 1 de Maio de'), '«\n'+BR+'»'):
        assert not any(k == 'provision' and l == '1.' for k, l, _ in read('2:br-originais', bad))


def test_decree_parts_qualify_local_series_and_separate_signed_date():
    t = 'DECRETO N. 12\nPARTE I\nDisposições\n'
    for i, n in enumerate(('I', 'II', 'III')):
        t += 'TITULO '+n+'\nUniforme\nDisposições gerais.\n'
        for j, m in enumerate(('I', 'II')):
            t += 'SECÇÃO '+m+'\nDetalhes\n'+'Disposição geral.\n'*7+f'Calças. {i*2+j+1}. - De brim.\n'
    t += 'PARTE II\nOutros\n1º Outros casos.\nPARTE III\nDisposições geraes\n1º As duvidas serão resolvidas.\n'
    closing = 'Rio de Janeiro, 26 de Abril de 1872. - Cargo De Exemplo.'
    p = read('2:br-originais', t.replace('SECÇÃO', 'SECCÃO', 1)+closing)
    assert [l for k, l, _ in p if k == 'provision'] == [f'{i}.' for i in range(1,7)] + ['1º']*2
    assert sum(k == 'division' for k, _, _ in p) == 12
    assert [s for k, l, s in p if k == 'furniture'] == [closing]
