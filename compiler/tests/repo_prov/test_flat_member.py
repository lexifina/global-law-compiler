"""Integration of shared flat-host cuts with folder membership and addresses."""
import pytest

from compiler.frontends.repo_prov import embedded


PAIR = ('İlkeler\r\nMADDE 4 – (1) Bu usul uygulanır.\r\n'
        'Hizmet alanları\r\nMADDE 5 – (1) Oda üyesinin görevleri vardır.')
DIV = 'İKİNCİ BÖLÜM\nEser Sahibi\nI – Genel olarak:\nMadde 8 – (1) Eser sahibi olunur.'


def cut(t, path, **kw):
    start = len('ö\n'.encode())
    a = ('ö\n' + t).encode()
    c = dict({'path': path, '_members': {}}, **kw)
    parts = embedded.split_file(a, start, len(a), 'provision', c, unit='n:tr')
    if parts:
        assert embedded._covers(a, start, len(a), parts)
        for p in parts:
            a[p['s']:p['e']].decode()
    return parts


def test_bare_file_with_local_captions():
    p, q = cut(PAIR, ['text'])
    assert [(v['path'], v['label']) for v in [p, q]] == [(['art:4'], 'MADDE 4'), (['art:5'], 'MADDE 5')]
    assert not p.get('orig') and not q.get('orig')
    assert q['s'] == len(('ö\n' + PAIR.split('Hizmet')[0]).encode())


def test_division_then_caption_retains_member():
    h, p = cut(DIV, ['art:8'])
    assert (h['kind'], h['role']) == ('heading', 'division_heading')
    assert p['kind'] == 'provision' and p['orig'] and p['label'] == 'Madde 8'
    assert p['s'] == len('ö\nİKİNCİ BÖLÜM\nEser Sahibi\n'.encode())


@pytest.mark.parametrize('path,attrs', [(['text'], {'_members': {'art:4': None}}),
                                        (['text'], {'_members': {'art:5': b'present'}}),
                                        (['text'], {'label_raw': 'İlkeler'}),
                                        (['text'], {'contents': True}), (['text'], {'form': True}),
                                        (['text'], {'reserved': True}), (['text'], {'context': ['title:1']}),
                                        (['ann:4', 'text'], {}), (['as-enacted'], {}),
                                        (['art:2'], {}), (['art:5'], {}), (['art:4-1'], {})])
def test_skip_non_hosts_and_address_conflicts(path, attrs):
    assert cut(PAIR, path, **attrs) is None


def test_quotation_is_not_a_run():
    assert cut('“' + PAIR + '”', ['text']) is None
