"""An unresolved column run remains explicit even without any clean restart."""
from compiler.frontends.un_pdf import adapter
from glcv import keys


def test_interleave_survives_emit():
    for chapter, label in [('Chapter', 'ARTICLE'), ('Capítulo', 'ARTÍCULO'), ('Chapitre', 'ARTICLE')]:
        lines = ['Convention', chapter + ' I', 'GENERAL'.ljust(60) + label + ' 2',
                 (label + ' 1').ljust(60) + 'Other column']
        lines.extend(['Text on left'.ljust(60) + 'Text on right'] * 6)
        lines.extend([label + ' 3', 'Left title'.ljust(60) + label + ' 4'])
        data = '\n'.join(lines).encode()
        rows = {}
        ex = dict(text=data, page_map=[[1, 0, len(data)]], blank=[], pages=1, stream_pages=1,
                  raw_sha256=adapter.sha(data), replaced=0)
        rec = dict(id='unts-ii-9', path='test.pdf', official_url='https://example.invalid/')
        _, stat = adapter.emit(rows, rec, b'test', keys, 'r', ex=ex)
        leaves = [n for n in rows['node'] if n['kind'] not in ('instrument', 'division')]
        assert stat['provisions'] == 0
        assert b''.join(data[s:e] for n in leaves for _, s, e, _ in n['segments']) == data
        for marker in ((label + ' 2').encode(), b'Other column', b'Text on right'):
            owners = [(n['kind'], n['ext'].get('reason_code')) for n in leaves
                      for _, s, e, _ in n['segments'] if s <= data.index(marker) < e]
            assert owners == [('unparsed', 'column_interleave')]
        assert stat['unparsed_column_interleave'] == sum(n['kind'] == 'unparsed' for n in leaves)


def test_first_page_without_open_run():
    for chapter, label in [('Chapter', 'ARTICLE'), ('Capítulo', 'ARTÍCULO'), ('Chapitre', 'ARTICLE')]:
        data = ((chapter + ' I').ljust(64) + label + ' 2\n\n' +
                (label + ' 1').ljust(64) + 'Other column').encode()
        assert adapter.plan(data, [[1, 0, len(data)]]) == [
            ['unparsed', 0, len(data), 'column_interleave', 0]]
