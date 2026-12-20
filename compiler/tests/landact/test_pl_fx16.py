"""Polish annexes printed with their own '## § N' series restarting at § 1 (a statute, rules approved by the
resolution) are the annex's provisions, not the act's (FX16, 18 Dec 2026; R-LA PL triage 7f0f57d7, 5 of 30)."""
from .test_adapter import rec, all_pass
from .test_corekeys import build
from .test_ie_fx2 import texts

FRONT = '---\ntitle: "Uchwała nr XXVIII/187/2018 Rady Gminy Test z dnia 5 października 2018 r. w sprawie statutu"\n---\n\n'
ACT = ('UCHWAŁA NR XXVIII/187/2018\nRADY GMINY TEST\n\nNa podstawie art. 18 ust. 2 pkt 1 ustawy o samorządzie gminnym '
       'Rada Gminy Test uchwala, co następuje:\n\n'
       '## § 1.\n\nUchwala się Statut Gminy Test w brzmieniu załącznika do uchwały.\n\n'
       '## § 2.\n\nWykonanie uchwały powierza się Wójtowi Gminy.\n\n'
       '## § 3.\n\nUchwała wchodzi w życie po upływie 14 dni od dnia ogłoszenia.\n\n'
       'Przewodniczący Rady Gminy\n\nJan Kowalski\n\n')


def tree(text):
    b, _ = build([(rec('acts/uchwala/2018/4570', unit='l:pl-test'), text.encode())])
    all_pass(b)
    return list(b.rows('node'))


def paths(rows, kind='provision'):
    return ['/'.join((n.get('ext') or {}).get('path') or []) for n in rows if n['kind'] == kind]


def test_a_statute_with_its_own_paragraph_series_is_held_in_its_annex():
    text = FRONT + ACT + ('Załącznik do uchwały Nr XXVIII/187/2018\nRady Gminy Test\nz dnia 5 października 2018 r.\n\n'
                          'STATUT GMINY TEST\n\nDZIAŁ I.\nPostanowienia ogólne\n\n'
                          '## § 1.\n\nStatut określa ustrój Gminy Test.\n\n'
                          '## § 2.\n\nGmina Test położona jest w powiecie testowym.\n\n'
                          'DZIAŁ II.\nRada Gminy\n\n## § 3.\n\nRada Gminy składa się z 15 radnych.\n')
    rows = tree(text)
    assert paths(rows) == ['par:1', 'par:2', 'par:3', 'ann:1/par:1', 'ann:1/par:2', 'ann:1/par:3']
    [ann] = [n for n in rows if n['kind'] == 'annex']
    assert ann['label_raw'] == 'Załącznik' and not ann.get('parent_key', '').startswith('n:x')
    kids = [n for n in rows if n.get('parent_key') == ann['node_key']]
    assert sum(n['kind'] == 'provision' for n in kids) == 3
    heads = [' '.join(t.split()) for t in texts(kids, text, 'heading')]
    assert heads[0].startswith('Załącznik do uchwały') and heads[0].endswith('STATUT GMINY TEST')
    assert 'DZIAŁ I. Postanowienia ogólne' in heads or {'DZIAŁ I.', 'Postanowienia ogólne'} <= set(heads)
    # the act's last paragraph ends before the caption
    last = [t for n, t in zip([n for n in rows if n['kind'] == 'provision'], texts(rows, text, 'provision'))
            if (n.get('ext') or {}).get('path') == ['par:3']][0]
    assert 'Załącznik' not in last


def test_an_annex_opening_with_enabling_words_keeps_them_as_its_preamble():
    text = FRONT + ACT + ('Załącznik Nr 2 do uchwały Nr XXVIII/187/2018 Rady Gminy Test z dnia 5 października 2018 r.\n\n'
                          'ROZSTRZYGNIĘCIE\no sposobie rozpatrzenia uwag\n\n'
                          'Na podstawie art. 20 ust. 1 ustawy o planowaniu Rada Gminy Test rozstrzyga, co następuje:\n\n'
                          '## § 1.\n\nNie uwzględnia się uwag.\n\n## § 2.\n\nUzasadnienie stanowi treść rozstrzygnięcia.\n')
    rows = tree(text)
    assert paths(rows)[-2:] == ['ann:2/par:1', 'ann:2/par:2']
    assert paths(rows, 'preamble')[-1] == 'ann:2/pre'
    assert texts(rows, text, 'preamble')[-1].startswith('Na podstawie art. 20')


def test_a_restart_without_an_annex_caption_is_left_as_printed():
    text = FRONT + ACT + 'STATUT GMINY TEST\n\n## § 1.\n\nStatut określa ustrój Gminy Test.\n'
    rows = tree(text)
    assert 'ann:1/par:1' not in paths(rows)
