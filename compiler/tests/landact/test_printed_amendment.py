"""A page number is neither a section nor part of the enacting formula."""
import pytest
from .test_ordinals import read
from compiler.frontends.landact import ordinals


AMEND = '''Änderung der Satzung
Der Rat hat die folgende Änderung der Satzung
am 03.04.2019 beschlossen:

- 512 Art. 1
§ 3 erhält folgende Fassung:
„§ 3
(Begriffe)
Die folgenden Begriffe werden verwendet.“
In § 7 wird „ja“ durch „nein“ ersetzt.

## Art. 2
Diese Änderung der Satzung tritt am 01.01.2020 in Kraft.
Musterstadt, den 13.12.2019'''


@pytest.mark.parametrize('dash', ['-', '–'])
def test_page_then_amendment_and_commencement(dash):
    doc = AMEND.replace('- 512', dash+' 512')
    rows = read('l:de-musterstadt', doc)
    assert any(k == 'furniture' and s == dash+' 512' for k, _, s in rows)
    assert [(l, t) for k, l, t in rows if k == 'provision'] == [
        ('Art. 1', doc[doc.index('Art. 1'):doc.index('##')].strip()),
        ('Art. 2', doc[doc.index('##'):doc.index('Musterstadt')].strip())]
    assert any(k == 'furniture' and s.startswith('Musterstadt,') for k, _, s in rows)


@pytest.mark.parametrize('old,new', [('beschlossen:', 'beschlossen.'), ('Art. 1', 'Art. 4'),
    ('## Art. 2', '## Art. 3'), ('## Art. 2', '„\n## Art. 2'), ('- 512', '- 512 siehe'),
    ('in Kraft.', 'außerhalb.'), ('folgende Fassung', 'eine Zahlung'),
    ('In § 7', '## Art. 9\nIn § 7'), ('- 512', '„\n- 512')])
def test_refuse_references_and_incomplete_series(old, new):
    assert not ordinals.amendment(AMEND.replace(old, new).splitlines(), 0)
