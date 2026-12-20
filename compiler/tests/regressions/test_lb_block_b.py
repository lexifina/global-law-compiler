"""The order may begin in the next printed block."""
import pytest

from compiler.frontends.courts_repo import rules_lb as rules


@pytest.mark.parametrize('title', ['لذلك', 'وعليه', 'بناء عليه'])
@pytest.mark.parametrize('gap', ['\n', '\n\n'])
@pytest.mark.parametrize('order', ['يقرر المجلس', 'النص التالي'])
def test_order_across_blocks(title, gap, order):
    data = ('---\nyear: 2020\n---\n\n# قرار\n\nالنص\n' + title + gap + order).encode()
    units = rules.units(data)
    labels = rules.classify(units, data, {})['labels']
    assert all(data[a:b].decode() == t for a, b, t in units)
    if not order.startswith('يقرر'):
        assert labels[-1] == ('reasoning', 'paragraph')
        assert ('operative_part', 'heading') not in labels
        return
    assert labels[-2:] == [('operative_part', 'heading'), ('operative_part', 'paragraph')]
    assert units[-2][2] == title and units[-1][2] == order


@pytest.mark.parametrize('title,positive', [('لذلك.', False), ('لذلك،', True),
                                            ('بناءً عليه:', True), ('وعليه', True)])
@pytest.mark.parametrize('order', ['<u> تقرّر المحكمة', 'وبعد المداولة'])
def test_order_normalized_projection(title, positive, order):
    raw = ('---\r\nyear: 2020\r\n---\r\n\r\n# قرار\r\n\r\ne\u0301\r\n  '
           + title + '  \r\n\r\n' + order).encode()
    data = rules.text_of(raw)
    assert b'\r' not in data and 'é'.encode() in data
    units = rules.units(data)
    labels = rules.classify(units, data, {})['labels']
    last = 0
    for a, b, t in units:
        assert last <= a < b and not data[last:a].strip()
        assert data[a:b] == t.encode()
        last = b
    assert not data[last:].strip() and len(units) == len(labels)
    if positive:
        assert [t for _, _, t in units[-3:]] == ['é', title, order]
        assert labels[-2:] == [('operative_part', 'heading'), ('operative_part', 'paragraph')]
    else:
        assert all(section != 'operative_part' for section, _ in labels)
