"""Check the input to the expression key, not just the label."""
import pytest
from compiler.frontends.scripts import ids_bind, numerals


@pytest.mark.parametrize('text,label,expected', [
    ('Норма.\nДругой текст.', None, 'Норма.\nДругой текст.'),
    ('## Название\n\nНорма.', None, 'Норма.'),
    ('《第十条》所指范围。', '第十条', '《第十条》所指范围。'),
    ('Статья 1-2 Текст', 'Статья 1', 'Статья 1-2 Текст'),
    ('## Статья 1. Текст', 'Статья 1', 'Текст'),
    ('## 第十条：范围。', '第十条', '范围。'),
])
def test_enacted(text, label, expected):
    data = text.encode()
    spans = ids_bind._enacted_spans(data, 'h', ('h', 0, len(data)), label, ids_bind.Bound())
    assert b''.join(data[a:b] for _, a, b in spans).decode() == expected


def test_roman_domain():
    assert numerals.roman_ok('mMMcmXCiX')
    assert not any(map(numerals.roman_ok, ('ı', 'MMMM', 'IM', '')))
