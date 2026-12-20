"""A printed article must not absorb parallel headings or an explicit annex."""
from compiler.frontends.un_pdf import adapter


def pieces(*pages):
    data = b''
    offsets = []
    for index, text in enumerate(pages, 1):
        start = len(data)
        data += text.encode()
        offsets.append([index, start, len(data)])
    return [data[s:e].decode() for k, s, e, _, _ in adapter.plan(data, offsets)
            if k == 'provision']


def test_parallel_runs():
    en = 'The parties shall apply this agreement from the first day of the year.\n'
    fr = 'Les parties appliquent cet accord à compter du premier jour de l’année.\n'
    texts = pieces('Article 1\n'+en+'Article 2\n'+en,
                   'Article premier\n'+fr+'Article 2\n'+fr,
                   'Article 3\n'+en+'Article 4\n'+en,
                   'Article 3\n'+fr+'Article 4\n'+fr)
    for text in texts:
        assert text.count('Article ') == 1


def test_annex():
    body = 'The parties shall apply this agreement from the first day of the year.\n'
    texts = pieces('Article 1\n'+body+'Article 2\n'+body,
                   'ANNEX\nSCHEDULE II TO ANNEX\n'+body)
    for text in texts:
        assert '\nANNEX\n' not in text


def test_short_printed_heading_is_not_textless():
    assert adapter.textless(b'No. 928\n')
    for heading in (b'Article I\n', b'ANNEX\n'):
        assert not adapter.textless(heading)
