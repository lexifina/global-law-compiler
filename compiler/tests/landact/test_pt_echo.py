from .test_adapter import bundle, rec, all_pass


def test_echoed_markdown():
    data = ('# DECRETO\n\nResolve:\n\n## Art. 1º\n\nArt. 1º Objeto.\n\n'
            '## Art. 2º\n\nArt. 2º Vigência.').encode()
    b, _ = bundle([(rec('example', unit='l:br-goiania'), data)])
    all_pass(b)
    assert [n['ext']['path'] for n in b.rows('node') if n['kind'] == 'provision'] == [['art:1'], ['art:2']]
