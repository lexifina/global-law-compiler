from compiler.frontends.multilang.adapter import _inline_division


def test_terminal_chapter():
    def split(s):
        b = s.encode()
        return _inline_division(b, [s], [0], 0, 1, 0, len(b))
    prefix = 'Art. 1. Déjà réglé. '
    title = 'CHAPITRE II. - Objet'
    assert split(prefix + title) == len(prefix.encode())
    assert not split('Art. 1. « Déjà réglé. ' + title + ' ».')
    assert not split(prefix + 'CHAPITRE II. est supprimé.')
    assert not split(prefix + title + ' est remplacé.')
