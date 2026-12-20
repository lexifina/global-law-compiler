"""Old law editions: book / chapter labels on lines before the numbered member."""
import pytest

from compiler.frontends.repo_prov import embedded as E


TOP = 'İKİNCİ FASIL\nKöy işleri\n'
BODY = 'Madde 12 – Köye ait işler.'


def read(text, **kwargs):
    data = text.encode()
    c = dict(file='law/1924/404/madde-12.md', path=['art:12'], _members={'art:12': data})
    c.update(kwargs)
    pieces = E.split_file(data, 0, len(data), 'provision', c, unit='n:tr') or []
    if pieces:
        assert E._covers(data, 0, len(data), pieces)
    return pieces


@pytest.mark.parametrize('front', [TOP, 'BİRİNCİ BAP\nCezalar\n', 'ON ÜÇÜNCÜ KISIM\nYaş Hadleri\n',
                                   'BİRİNCİ AYIRIM\nUmumi hükümler\n', 'OTUZ BİRİNCİ KESİM\nÖdemeler\n'])
def test_ordinal_and_title(front):
    h, p = read(front + BODY)
    assert h['kind'] == 'heading' and h['role'] == 'division_heading'
    assert h['printed_division'] == front.splitlines()[0]
    assert p['s'] == len(front.encode()) and p['orig'] and p['label'] == 'Madde 12'


@pytest.mark.parametrize('book', ['BİRİNCİ KİTAP', 'YEDİNCİ BAP'])
def test_two_ranks(book):
    title = book + '\nUmumi hükümler\n'
    text = title + TOP + BODY
    a, b, p = read(text)
    assert a['printed_division'] == book and b['printed_division'] == 'İKİNCİ FASIL'
    assert b['s'] == len(title.encode())
    assert p['s'] == len((title + TOP).encode()) and p['label'] == 'Madde 12'


@pytest.mark.parametrize('kw', [dict(context=[]), dict(form=True), dict(contents=True), dict(reserved=True),
                                dict(join=True), dict(_members={}), dict(_members={'art:12': None}),
                                dict(file='q/madde-12~2.md'), dict(label_raw='Ek')])
def test_unambiguous_member(kw):
    assert not read(TOP + BODY, **kw)


@pytest.mark.parametrize('text', [TOP + TOP + BODY, TOP + BODY + '\nMadde 13 – Başka hüküm.',
                                  TOP + BODY.replace('12', '13'), TOP + BODY.replace('12', '12/A'),
                                  TOP.replace('FASIL', 'FASIL : 3') + BODY,
                                  TOP.replace('işleri', 'işleri.') + BODY,
                                  TOP.replace('Köy', 'Madde 11') + BODY, TOP + '“' + BODY + '”',
                                  TOP.replace('İKİNCİ', 'ONAYLANINCI') + BODY,
                                  TOP + 'Madde 12 – ____'])
def test_no_conflicting_marks(text):
    assert not any(p.get('printed_division') for p in read(text))
