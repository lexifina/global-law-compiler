"""Each occurrence counts once, even if held with a byte-identical sibling."""
from _lp_util import build
from compiler.frontends.landprov import census


def test_duplicate_occurrences():
    m = '第1条　本文。\n附則\n１　第一。\n２　第二。'.encode()
    out = build({'a.md': m, 'b.md': m}, 2, unit='l:jp-example')
    assert out['_held']
    counts, faults, hits = census.screen(out, '0')
    assert counts['documents'] == 1 and not faults and not counts['serious_high']
    out['node'] = [n for n in out['node'] if n.get('ext', {}).get('member') != 1]
    assert census.screen(out, '0')[1] == ['gap']


def test_closing_boundary():
    out = build({'text.md': b'## Caption\nBody.\nApproved, June 1, 1990.'}, 1, unit='2:us-sal-split')
    c, faults, hits = census.screen(out, '0')
    assert c['documents'] == 1 and not faults and not c['any_high']
