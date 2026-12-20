"""A printed sequence can span Tatbestand and Entscheidungsgründe.

The margin numbers are read where a decision is emitted (adapter.emit: _de_margins hands them to build() as
addresses); build() places only the labels it is given, as it already did when this test was first written
(a6410ea0 called build() without addresses, so its labels were None whatever the margin rule did). The same
sequences therefore go through emit."""
import pytest

from compiler.frontends.p6courts import adapter, idkeys


@pytest.mark.parametrize('split', [True, False])
def test_printed_margins(split):
    lines = [f'{i} Die Begründung folgt.' for i in range(1, 19)]
    facts, reasons = (lines[:9], lines[9:]) if split else ([], lines)
    text = '## Tenor\n\nAbgelehnt.\n\n'
    if facts:
        text += '## Tatbestand\n\n' + '\n\n'.join(facts) + '\n\n'
    text += '## Entscheidungsgründe\n\n' + '\n\n'.join(reasons)
    out = {}
    rec = dict(court_id='de-bverwg', key='sample', path='example', holding='sample', licence='test',
               authority='test', decision_type='judgment')
    adapter.emit(out, idkeys, 'test', rec, text.encode())
    data = out['_blobs'][out['text'][0]['text_sha256']]
    leaves = {n['segments'][0][1]: n for n in out['node'] if n['kind'] == 'paragraph'}
    assert [leaves[data.index(line.encode())].get('label_raw') for line in lines] == [str(i) for i in range(1, 19)]
