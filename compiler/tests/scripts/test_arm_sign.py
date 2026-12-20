"""The office can be the first line of the signature even without the state title."""
from compiler.frontends.scripts import b1


def test_short_execution():
    for body in ['Հոդված 1.\n1․ Կարգը հաստատել։', 'Կարգը հաստատել։']:
        for sep in ['\n', '\n\n']:
            s = body + sep + sep.join(['ՎԱՐՉԱՊԵՏ    Ա. Ա.', 'Երևան', ' ' * 67 + '08.01.2024'])
            a = s.encode()
            m = b1.read_marks('hy-Armn/1', a)
            assert m[-1][2].kind == 'signature'
            assert m[-1][0] == a.index('ՎԱՐՉԱՊԵՏ'.encode())


def test_office_prose():
    assert not b1.read_marks('hy-Armn/1', 'Տեքստ։\nՎԱՐՉԱՊԵՏԻ ՈՐՈՇՈՒՄԸ\nԵրևան'.encode())


def test_annex_numbers():
    a = '1․ Տեքստ։\nՀավելված N 1\nՏեքստ։\nՀավելված 2\nՏեքստ։'.encode()
    assert [m[2].kind for m in b1.read_marks('hy-Armn/1', a)] == ['annex', 'annex']
