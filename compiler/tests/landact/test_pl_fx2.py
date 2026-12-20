"""Polish land acts (FX2, 18 Dec 2026): signer blocks, chapter lines over sentence-case titles, attachment caption
blocks and section lines that a sentence runs through."""
import pytest

from compiler.frontends.landact.closing import close_provision
from .test_adapter import rec, all_pass
from .test_corekeys import build

FRONT = '---\ntitle: "Uchwała nr X/1/2024 Rady Gminy Test z dnia 1 marca 2024 r. w sprawie testu"\n---\n\n'


def emit(text, unit='l:pl-test'):
    b, _ = build([(rec('r', unit=unit), text.encode())])
    all_pass(b)
    return [n for n in b.rows('node')]


def own(rows, text, kind):
    data = text.encode()
    return [b''.join(data[s[1]:s[2]] for s in n['segments']).decode() for n in rows if n['kind'] == kind]


@pytest.mark.parametrize('block', [
    'Przewodniczący Rady Gminy Brzeziny\n(-) Dawid Molka\n',
    'Przewodnicząca Rady Miejskiej w Złotym Stoku:\nElżbieta Nowak\n',
    'Przewodniczący Rady\nMiasta Krakowa\n\n\nJakub Kosek\n\n–––––––––––\n',
    'Przewodniczący\nRady Miejskiej w Pleszewie\n(-) Błażej Kaczmarek\n',
    'Przewodniczący Rady Gminy Skołyszyn\nmgr inż. Dariusz Łyszczarz\n',
    '    Przewodniczący Rady Gminy Kondratowice:\n          Andrzej Grondys\nZałącznik do uchwały\n',
])
def test_signer_block_closes_the_last_provision(block):
    data = ('## § 3.\n\n Uchwała wchodzi w życie po upływie 14 dni od dnia ogłoszenia.\n\n' + block).encode()
    r, extra = close_provision(data, (0, len(data)))
    assert extra and extra[0][0] == 'trailing'
    assert data[r[0]:r[1]].endswith('od dnia ogłoszenia.'.encode())


@pytest.mark.parametrize('tail', [
    'Przewodniczący Rady Gminy Brzeziny\n(-) Dawid Molka\n1. Dalszy tekst przepisu.\n',   # text goes on after the name
    'Przewodniczący Rady Gminy Brzeziny\nzwołuje sesję w terminie 7 dni.\n',                # a sentence, not a signer
    'Signature\n',
])
def test_no_signer_block(tail):
    data = ('## § 3.\n\n Nadzór sprawuje wójt.\n' + tail).encode()
    r, extra = close_provision(data, (0, len(data)))
    assert not extra


def test_signer_needs_a_finished_sentence():
    data = '## § 3.\n\n Nadzór nad wykonaniem uchwały sprawuje\nPrzewodniczący Rady Gminy Brzeziny\nJan Kowalski\n'.encode()
    assert not close_provision(data, (0, len(data)))[1]


def test_chapter_line_over_colon_title_is_a_heading():
    text = FRONT + ('Rada Gminy uchwala, co następuje:\n\n                Rozdział 1.\n          Przepisy ogólne\n\n## § 1.\n\n'
                    'Tekst pierwszy.\n\n                Rozdział 2.\n   : Ustalenia dotyczące zasad ochrony i kształtowania\n'
                    '                   zabudowy\n\n## § 2.\n\nTekst drugi.\n\n## § 3.\n\nTekst trzeci.\n')
    rows = emit(text)
    heads = [n for n in rows if n['kind'] in ('division', 'heading') and (n.get('label_raw') or '').startswith('Rozdzia')]
    assert len(heads) >= 2
    assert not any('Rozdział' in t for t in own(rows, text, 'provision'))


def test_attachment_caption_block_heads_its_attachment():
    cap = ('\n\n\n                       Załącznik Nr {k} do Uchwały Nr X/1/2024\n                       Rady Gminy Test\n'
           '                       z dnia 1 marca 2024 r.\n\n                                                  Załącznik Nr {k}\n'
           '      Wniosek numer {k} o udzielenie dotacji.\n      Pole {k}.\n')
    text = FRONT + ('Rada Gminy uchwala, co następuje:\n\n## § 1.\n\nUchwala się wzory.\n\n## § 2.\n\n'
                    'Uchwała wchodzi w życie z dniem podjęcia.\n\n                                   Przewodniczący Rady Gminy\n'
                    '                                   Jan Kowalski\n' + ''.join(cap.format(k=k) for k in (1, 2, 3)))
    rows = emit(text)
    ann = own(rows, text, 'annex')
    assert len(ann) == 3
    for k, a in enumerate(ann, 1):
        assert a.lstrip().startswith('Załącznik Nr %d do Uchwały' % k)
        assert 'Wniosek numer %d ' % k in a and 'Załącznik Nr %d do' % (k + 1) not in a


@pytest.mark.parametrize('ref,after', [
    ('stawki opłaty określonej w\n## § 2\n niniejszej uchwały.', '§ 1.'),
    ('wprowadza się następującą zmianę:\n## § 7\n przyjmuje brzmienie: „Tekst.”', '§ 1.'),
])
def test_section_line_inside_a_sentence_stays_in_the_provision(ref, after):
    text = FRONT + ('Rada Gminy uchwala, co następuje:\n\n## § 1.\n Tekst o ' + ref + '\n## § 2.\n Wykonanie powierza się wójtowi.\n'
                    '## § 3.\n Uchwała wchodzi w życie z dniem podjęcia.\n')
    rows = emit(text)
    labs = [n.get('label_raw') for n in rows if n['kind'] == 'provision']
    assert labs == ['§ 1.', '§ 2.', '§ 3.']
    assert any(ref.split('\n')[2].strip()[:8] in t for t in own(rows, text, 'provision')[:1])


def test_section_heading_that_starts_a_provision_stays_one():
    text = FRONT + ('Rada Gminy uchwala, co następuje:\n\n## § 1.\n Tekst pierwszy.\n## § 2\n Wykonanie powierza się wójtowi.\n')
    rows = emit(text)
    assert [n.get('label_raw') for n in rows if n['kind'] == 'provision'] == ['§ 1.', '§ 2']
