"""FLAG-10179: the pre row must be exactly the publisher note, not lost law."""
import pytest
import pyarrow as pa
import pyarrow.parquet as pq
from compiler.frontends.gazette import run

UNIT = '2:fr-jo-r1'
DATA = '# Titre\n\n- Nature : Reglement\n- Publication : date\n\nArticle 1er\n\nÉté.\n\n## Article\n\nArticle 2\n\nSuite.\n'.encode()


@pytest.mark.parametrize('fault', ['', 'file', 'article', 'pre', 'duplicate', 'missing', 'path', 'wrapped'])
def test_index_note(tmp_path, fault):
    one = {}
    rec = dict(unit=UNIT, act='a', path='a.md', work='w:a', expression='current', holding=UNIT,
               retrieved_from='file:/fixture/a.md')
    _, st = run.adapter.emit(one, rec, DATA, run.keys, 'test')
    assert st['provisions'] == 2 and not st['preamble']
    row = run.index_row(UNIT, 'a', 'w:a', 3, st)
    rows = [dict(act_id='a', file='a.md', path=[path], line_start=a, line_end=b)
            for path, a, b in [('pre', 3, 4), ('art:1', 6, 8), ('art:2', 10, 14)]]
    if fault == 'wrapped':
        rows[1]['line_end'], rows[2]['line_start'] = 10, 12
    if fault == 'file':
        rows[0]['file'] = 'b.md'
    if fault == 'article':
        rows[1]['line_end'] -= 1
    if fault == 'pre':
        rows[0]['line_end'] += 1
    if fault == 'duplicate':
        rows[2] = rows[1]
    if fault == 'path':
        rows[2]['path'] = ['art:3']
    if fault != 'missing':
        pq.write_table(pa.Table.from_pylist(rows), tmp_path / 'provisions.parquet')
    run.match_notes(tmp_path, {'a': (row, rec['path'], one)})
    assert row['provisions'] == 3
    assert ('publisher_key_list' in row.get('explanation', '')) == (not fault)
