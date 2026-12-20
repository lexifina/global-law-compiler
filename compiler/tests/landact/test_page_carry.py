"""At a page turn, preserve both printed spans but cite only the real article."""
import pytest
from .test_adapter import all_pass, bundle, rec


def parts(echo, unit='s:id-example', heading='Pasal 2'):
    raw = ('# Peraturan\n\nPasal 1\nKetentuan umum berlaku.\n\n' + echo +
           '\n\n                 ' + heading + '\nTata cara ditetapkan.\n\n'
           'Pasal 3\nKetentuan ini berlaku.\n').encode()
    b, _ = bundle([(rec('a', unit=unit), raw)])
    all_pass(b)
    return [(node['kind'], raw[a:e].decode()) for node in b.rows('node')
            for _, a, e, _ in node['segments'] if node['kind'] in ('provision', 'furniture')]


@pytest.mark.parametrize('echo', [
    'Pasal 2 …', 'Pasal 2 . . .\n\n            - 5 -',
    'Pasal 2…\n\n    PRESIDEN\n  REPUBLIK INDONESIA\n\n       -4-',
])
def test_carry(echo):
    p = parts(echo)
    assert ('furniture', echo) in p
    assert [t.splitlines()[0] for k, t in p if k == 'provision'] == ['Pasal 1', 'Pasal 2', 'Pasal 3']


@pytest.mark.parametrize('echo,unit', [
    ('Pasal 2 …', 's:my-example'),
    ('Pasal 4 …', 's:id-example'),
    ('Pasal 2 …\nKetentuan ini berlaku.', 's:id-example'),
    ('Pasal 2\nKetentuan lain.', 'l:id-example'),
])
def test_article_remains(echo, unit):
    p = parts(echo, unit)
    assert ('provision', echo) in p
    assert ('provision', 'Pasal 2\nTata cara ditetapkan.') in p
