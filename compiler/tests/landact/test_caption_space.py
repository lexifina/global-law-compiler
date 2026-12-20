"""A spacing line may contain nothing but multibyte blank characters."""
import pytest
from compiler.frontends.landact.adapter import caption_line
from .test_adapter import PT_CAP, all_pass, bundle, rec


@pytest.mark.parametrize('space', ['\xa0', '\u202f', ' \u2002\u2009\t', '\u3000', ' \xa0\r'])
@pytest.mark.parametrize('label,title', [('§ 3', 'Úprava'), ('1.', 'Sprendimas'), ('Artículo 2', 'Ámbito')])
def test_skip_empty_unicode_lines_preserving_range(space, label, title):
    start = 'Įvadas\n'.encode()
    prefix = start + f'{space}\n{label}\n{space}\n'.encode()
    text = prefix + f'{title}\n{space}\nThe body follows.\n'.encode()
    assert caption_line(text, len(start), len(text), label) == (len(prefix), len(prefix) + len(title.encode()))
    # Another spacing line is not evidence of a body after a putative heading.
    end = prefix + f'{title}\n{space}\n'.encode()
    assert caption_line(end, len(start), len(end), label) is None


@pytest.mark.parametrize('space', ['\xa0', '\u202f', ' \u2002\u2009\t'])
def test_after_display_byte_replay(space):
    data = PT_CAP.replace(b'\n\n', f'\n{space}\n'.encode())
    b, _ = bundle([(rec('reg', unit='pt-local-dre'), data)])
    all_pass(b)
    assert [data[i:j].decode() for n in b.rows('node') if n.get('ext', {}).get('role') == 'caption'
            for _, i, j, *_ in n['segments']] == ['Objeto', 'Fiscal Único']
