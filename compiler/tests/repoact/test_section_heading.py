"""Provision captions are children; the designation and enacted text stay on the provision."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('unit,label,heading,sep,body', [
    ('n:fi', '### 18§', 'Kirjanpitovelvollisuus.', ' ', 'Jokaisessa työpaikassa pidetään kirjaa.'),
    ('n:fi', '### 29 §', 'Vastuu kuljetukseen liittyvästä erityisestä vaarasta', ' ', 'Rahdinkuljettaja vastaa vahingosta.'),
    ('n:cz', '§ 6', 'Oddělení neslučitelných funkcí', ' ', '(1) Banka pro řízení rizika zajistí rozdělení.'),
    ('n:cz', '### § 532', '**Zabavení pro opětující se dávky**', '\n\n', '(1) Exekuce se provede.'),
    ('l:cz', '### Čl. II', '**Účinnost**', '\n', 'Vyhláška nabývá účinnosti dnem vyhlášení.'),
    ('l:cz', 'Čl. 1', 'Úvodní ustanovení', ' ', 'Tato vyhláška stanoví pravidla.'),
])
def test_heading_child(unit, label, heading, sep, body):
    text = label + sep + heading + '\n\n' + body
    # The line reader requires a series, not an isolated citation.
    end = ('### 30 §' if unit == 'n:fi' else '### Čl. III' if 'II' in label else
           'Čl. 2' if 'Čl.' in label else '### § 533' if '###' in label else '§ 7')
    text += '\n\n' + end + '\n\n(1) A.'
    rows, st = _nodes(text, unit, lang='fi' if unit == 'n:fi' else 'cs')
    assert st['provisions'] == 2
    (p, _), (h, caption), (p2, _) = rows
    assert p2['kind'] == 'provision'
    assert p['kind'] == 'provision' and p['label_source'] == 'text'
    assert h['kind'] == 'heading' and h['parent_key'] == p['node_key'] and caption == heading
    assert [(text.encode()[a:b].decode(), role) for _, a, b, role in p['segments']] == [
        (label, 'lead_in'), (body, 'closing')]


@pytest.mark.parametrize('unit,first', [
    ('n:fi', '### 7 § Palkka on maksettava ajallaan.'),
    ('n:fi', '### 7 § Jollei toisin säädetä,'),
    ('n:fi', '### 7 §\n\nSopimus tehdään kirjallisesti.'),
    ('n:cz', '§ 2 Vyhláška se mění.'),
    ('n:cz', '§ 2 odst. 1 se zrušuje.'),
    ('n:cz', '### § 4\n\n(1) Rozhoduje ministerstvo.'),
    ('n:de', '§ 6 Zahlungsfrist'),
])
def test_not_prose_or_another_publisher(unit, first):
    end = ('### 8 §' if unit == 'n:fi' else '### § 5' if '###' in first else '§ 7')
    rows, st = _nodes(first + '\n\n(2) X.\n\n' + end + '\n\n(1) A.', unit)
    assert st['provisions'] == (1 if 'odst.' in first else 2)
    assert not any(n['kind'] == 'heading' for n, _ in rows)


def test_no_body():
    rows, _ = _nodes('### 8 § Yleiset velvollisuudet', 'n:fi', lang='fi')
    assert not any(n['kind'] == 'heading' for n, _ in rows)
