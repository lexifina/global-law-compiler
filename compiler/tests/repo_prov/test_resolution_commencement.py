"""A printed commencement article in the preceding resolution member."""
import pytest

from compiler.frontends.repo_prov import embedded as em


BODY = 'É criado o Conselho para a coordenação.'
END = 'A presente Resolução entra em vigor na data da sua publicação.'


def pieces(n=2, body=BODY, tail=END, delta=1, unit='n:mz', occupied=False, **kw):
    addr = f'art:{n}'
    label = f'Art. {n+delta}'
    a = f'# Artigo {n}.º (Coordenação)\n\n{body}\n{label} {tail}\n'.encode()
    index = {addr: a}
    if occupied:
        index[f'art:{n+delta}'] = None
    c = dict(file=f'resolucoes/2020/001-regime/art-{n:03}.md', path=[addr], _members=index, **kw)
    result = em.split_file(a, 0, len(a)-1, 'provision', c, unit=unit) or []
    if result:
        assert em._covers(a, 0, len(a)-1, result)
    return [(p['kind'], p.get('path'), a[p['s']:p['e']].decode()) for p in result]


@pytest.mark.parametrize('n', [1, 2, 13])
def test_consecutive(n):
    assert pieces(n) == [('provision', None, f'# Artigo {n}.º (Coordenação)\n\n{BODY}'),
                         ('provision', [f'art:{n+1}'], f'Art. {n+1} {END}')]


@pytest.mark.parametrize('change', [dict(body='«' + BODY), dict(body='A seguinte redacção:'),
                                    dict(body=BODY + '\nArt. 2 Outro texto.'), dict(tail=END + '»'),
                                    dict(tail='Ver a resolução.'), dict(delta=2), dict(occupied=True),
                                    dict(unit='n:pt'), dict(form=True), dict(context='quote'), dict(join=True)])
def test_protected(change):
    assert not pieces(**change)
