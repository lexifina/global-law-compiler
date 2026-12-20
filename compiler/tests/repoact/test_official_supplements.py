"""Annex and imprint boundaries following an operative block."""
import pytest
from .test_shared_boundaries import _nodes


STAMP = 'от 1 июля 2023 г. № 54'
RU = ('ПРАВИТЕЛЬСТВО РОССИЙСКОЙ ФЕДЕРАЦИИ\n\nПОСТАНОВЛЕНИЕ\n\n' + STAMP + '\nМОСКВА\n'
      'О внесении изменений в порядок\nПравительство Российской Федерации постановляет:\n'
      '1. Утвердить прилагаемые изменения, которые вносятся в порядок.\n2. Настоящее постановление.\n'
      'Председатель Правительства\nРоссийской Федерации А.А.\nУТВЕРЖДЕНЫ\nпостановлением Правительства\n'
      'Российской Федерации\n' + STAMP + '\nИЗМЕНЕНИЯ,\nкоторые вносятся в порядок\n'
      '1. Дополнить приложениями следующего содержания:\n"ПРИЛОЖЕНИЕ № 1\nА\nПРИЛОЖЕНИЕ № 2\nБ".\n')


def test_repeated_approval_date():
    rows, _ = _nodes(RU, unit='n:ru', lang='ru')
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'provision'] == ['1.', '2.']
    assert rows[-2][0]['kind'] == 'furniture' and rows[-2][1].startswith('Председатель')
    assert rows[-1][0]['kind'] == 'annex' and rows[-1][1].count('ПРИЛОЖЕНИЕ') == 2


@pytest.mark.parametrize('change', [(STAMP, STAMP + '1'), ('2. Настоящее', '4. Настоящее'),
                                    ('Председатель', 'Представитель')])
def test_unguarded_approval(change):
    rows, _ = _nodes(RU.replace(*change, 1), unit='n:ru', lang='ru')
    assert not any(n['kind'] == 'annex' and t.startswith('УТВЕРЖДЕНЫ') for n, t in rows)


def test_letter_parts_only_in_czech_annex():
    rows, _ = _nodes('# Test\n\n## Část A\nText\n## Příloha č. 3\n\n## Část A\nTabulka\n'
                     '## Část B\nSeznam\n', unit='n:cz', lang='cs')
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'annex'] == ['Příloha č. 3', 'Část A', 'Část B']


ISSUE = ('# Öffentliche Bekanntmachung\n\n- Fundstelle: Nds. MBl. 2025 Nr. 34 (Niedersächsisches Ministerialblatt)\n'
         '- Art: Bekanntmachung\n- Federführung: GAA\n\n---\n\nNiedersächsisches\nMinisterialblatt\n'
         'Hannover, den 1. April 2025\nNummer 34\nAmt\nÖffentliche\nBekanntmachung Bek. d. GAA v. 01.04.2025 – AB\n'
         'Die der Firma erteilte Genehmigung.\nText\nHerausgeber: Niedersächsische Staatskanzlei\n')
HEAD = '\nNds. MBl. 2025 Nr. 34 vom 1. April 2025\n\nSeite '
SECOND = HEAD + '2\nRest\n\nAnlage I. Tenor\nText\n' + HEAD + '3\nEnde\n'


@pytest.mark.parametrize('rest', [SECOND, ''])
def test_repeated_notice_with_running_imprint(rest):
    rows, _ = _nodes(ISSUE + rest, unit='s:de-laender', lang='de')
    assert [(t, len(n['segments'])) for n, t in rows if n['kind'] == 'provision'] == [
        ('Die der Firma erteilte Genehmigung.\nText', 2 if rest else 1)]
    assert any(n['kind'] == 'furniture' and 'Herausgeber:' in t for n, t in rows)
    if rest:
        assert [len(n['segments']) for n, t in rows if n['kind'] == 'annex'] == [2]


@pytest.mark.parametrize('change', [('Seite 3', 'Seite 4'), ('Nummer 34', 'Nummer 35'),
                                    ('# Öffentliche', '# Andere')])
def test_do_not_join_another_issue(change):
    rows, _ = _nodes((ISSUE + SECOND).replace(*change), unit='s:de-laender', lang='de')
    assert not any(len(n['segments']) > 1 for n, t in rows)


@pytest.mark.parametrize('number,tail,note', [
    ('¡e. I 2 5/06', 'MADE z?? 2006\nMinister for Transpott\n', 'EXPI.ANATORY NOTE'),
    ('No. 555/08', '/tt ]u^ . 2oo8\n\'Ê^\nMinister for Transport\nPrice: 50p\n', 'EXPLANATORY NOTE')])
def test_sd_closing_before_explanation(number, tail, note):
    text = ('# ROAD ORDER\nStatutory Document ' + number + '\nROAD ACT\n1. Citation\nThis Order applies.\n'
            '2. Restriction\nText.\n' + tail + note + '\n(This note is not a part of the Order)\nText.\n')
    rows, _ = _nodes(text, unit='n:im', lang='en')
    assert [t for n, t in rows if n['kind'] == 'provision'][-1] == '2. Restriction\nText.'
    assert any(n['kind'] == 'furniture' and 'Minister' in t for n, t in rows)
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1].startswith(note)
