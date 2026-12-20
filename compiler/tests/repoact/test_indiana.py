"""Indiana printed section versus an edition notice pointing to chapter status."""
import pytest

from .test_repoact import all_pass, bundle, rec


IC = ('# IC 1-3-2-0.5. Not in the Indiana Code 2019\n\n'
      'This section is not printed in the Indiana Code 2019. Its chapter or article is printed as:\n')
IAC = ('# 10 IAC 1.5-1-1 - Applicability\n\nAuthority: IC 32-34-1-52\n\nAffected: IC 32-34-1\n\n'
       'Sec. 1.\n\nThe definitions of the Act apply.\n\n### Notes\n\n10 IAC 1.5-1-1\n\nFiled in 2001.\n')


def _items(body):
    b, _ = bundle([(rec('indiana', unit='s:us-in'), body.encode())])
    all_pass(b)
    return [(n['kind'], n['ext']['path'][0], n.get('label_raw'), body[s:e].strip())
            for n in b.rows('node') if n.get('ext', {}).get('path') for _, s, e, _ in n['segments']]


@pytest.mark.parametrize('tail', [
    'Chapter 2. Repealed\nRepealed by P.L.105-2022, SEC.1 and P.L.105-2022, SEC.18.\n',
    'Chapter 2. Expired\nAs added by P.L.216-2023, SEC.2. Expired 6-30-2026 by P.L.216-2023, SEC.2.\n',
    'ARTICLE 3. REPEALED\n[2003 Recodification Citations:\n',
    'Chapter 2. Expired\nExpired 7-1-2018 by P.L.131-2013, SEC.10.\n',
    'ARTICLE 3. REPEALED\n[Pre-2003 Recodification Citations:\n',
    'Chapter 2. Repealed\nNote: This repeal of chapter effective 4-1-2019.\n[Pre-2003 Recodification Citations:\n',
])
def test_omitted_section_is_not_printed(tail):
    rows = _items(IC + tail)
    assert rows == [('note', 'note:publisher', None, (IC + tail).split('\n\n', 1)[1].strip())]


@pytest.mark.parametrize('s', [
    IC + 'Chapter 2. Expired\nSec. 1. A section is printed here.\n',
    IC + 'Chapter 2. Proceedings\nExpired 7-1-2018.\n',
    IC.replace('2019.', '2020.') + 'Chapter 2. Repealed\n[Pre-2003 Recodification Citations:\n',
])
def test_substantive_text_or_wrong_edition(s):
    assert any(k == 'provision' for k, *_ in _items(s))


def test_iac_solo_display():
    rows = _items(IAC)
    assert [r[:2] for r in rows] == [('note', 'note:publisher'), ('provision', 'sec:1'), ('note', 'note:history')]
    assert rows[1][2:] == ('Sec. 1.', 'Sec. 1.\n\nThe definitions of the Act apply.')
    assert rows[2][-1].startswith('### Notes')


@pytest.mark.parametrize('s', [IAC.replace('Sec. 1.', 'Sec. 2.'), IAC.replace('1-1\n\nFiled', '1-3\n\nFiled'),
                               IAC.replace('apply.', 'apply.\nSec. 2. New rule.')])
def test_not_a_single_verified_display(s):
    assert not any(r[1] == 'note:publisher' for r in _items(s))
