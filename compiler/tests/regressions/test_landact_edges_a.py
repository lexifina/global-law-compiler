"""Check UTF-8 ownership boundaries in landact b1r4 or b1r5 against the adapter under test."""
from hashlib import sha256
import os
from pathlib import Path

import pytest


def pending(n):
    return pytest.mark.xfail(reason=f'FLAG-{n}', raises=AssertionError)


@pytest.mark.parametrize('digest,unit,act,points', [
    pytest.param('3dc17e4dda54', 's:tc-turks-and-caicos', 'acts/act/2018/13', [
        (738, 'Short title', 'preamble'), (783, 'This Ordinance', 'heading'),
        (927, 'Issue of funds', 'provision')], marks=pending(10291)),
    pytest.param('af2fd2935ccc', 'l:pl-kleszczelach', 'acts/uchwala/2011/2920', [
        (187182, 'Przewodniczący Rady Gminy', 'provision')], marks=pending(10292)),
    pytest.param('a3e502f90c0e', 'l:pl-rymanowie', 'acts/uchwala/2009/1966', [
        (300865, '11)', 'mixed'), (301134, '12)', 'mixed'),
        (301717, '13)', 'mixed'), (302066, '14)', 'mixed')], marks=pending(10293)),
    pytest.param('32ec23d4c4c6', 'l:br-goiania', 'acts/decreto/2022/3764', [
        (636, '## Art. 1º', 'joined'), (961, '## Art. 2º', 'joined')], marks=pending(10294)),
    pytest.param('070d59d077d8', 'l:br-goiania', 'acts/decreto/2022/4380', [
        (698, '## Art. 1º', 'joined'), (912, '## Art. 2º', 'joined'),
        (1114, '## Art. 3º', 'joined')], marks=pending(10294)),
    pytest.param('60d86b628179', 'l:ca-brampton', 'acts/bylaw/2002/208-2002', [
        (1581, 'SCHEDULE A', 'provision')], marks=pending(10295)),
    pytest.param('06a592b8cb28', 'l:ca-brampton', 'acts/bylaw/2013/186-2013', [
        (2792, 'Schedule A', 'provision')], marks=pending(10295)),
    pytest.param('aa294752aa30', 'l:ca-grande-prairie', 'acts/by-law/2002/bylaw-2002-C-1078', [
        (22024, 'APPENDIX “A”', 'provision')], marks=pending(10295)),
    pytest.param('3107d20864c0', 'l:jp-kami', 'acts/ordinance/2006/law-2006-c2607-392120-10231599', [
        (13227, '第14条から第17条まで　削除', 'after:第13条'),
        (19489, '第21条及び第22条　削除', 'after:第20条'),
        (207070, '第110条から第128条まで　削除', 'after:第109条')], marks=pending(10308)),
    pytest.param('3107d20864c0', 'l:jp-kami', 'acts/ordinance/2006/law-2006-c2607-392120-10231599', [
        (165971, '第81条の8', 'label')], marks=pending(10303)),
    pytest.param('139f7dcc0c82', '2:pt-serie2', 'regulamento/2026/876', [
        (19810, '24 de junho de 2026.', 'provision')], marks=pending(10304)),
    pytest.param('eb67678a0bd7', 'i:imo', 'acts/msc-205-81', [
        (50734, 'Page 17', 'running')], marks=pending(10305)),
    pytest.param('ee8a4fd4c659', 'l:nl-local-cvdr', 'acts/berg-en-dal/regeling/2018/regeling-2018-CVDR618275', [
        (680, 'Hoofdstuk I', 'preamble')], marks=pending(10306)),
    pytest.param('5d94dacee006', 'l:pl-dynow', 'acts/uchwala/2009/212', [
        (7976, '§ 3.', 'column')], marks=pending(10307)),
])
def test_byte_owners(digest, unit, act, points):
    if not os.getenv('LAND_EDGE_SAMPLE'):
        pytest.skip('requires b1r4 or b1r5 landact source shard')
    root = Path(os.environ['LAND_EDGE_SAMPLE']).absolute()/'blobs'
    for d in [*reversed(root.parents), root]:
        if d.is_symlink() or (d/'SEALED.md').exists():
            pytest.skip('not a direct unsealed shard')
    blob, = root.glob(digest+'*')
    if blob.is_symlink():
        pytest.fail('not a direct blob')
    data = blob.read_bytes()
    if sha256(data).hexdigest() != blob.name:
        pytest.fail('digest mismatch')
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.landact.adapter')
    keys = pytest.importorskip('glcv.keys')
    rec = dict(unit=unit, act=act, path=act+'.md', work='w:'+unit+'/'+act,
               expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
               release='fixture')
    if unit == 'l:jp-kami':
        rec['line_shim'] = 'ja'
    out = {}
    adapter.emit(out, rec, data, keys, 'test')
    bad = []
    groups = set()
    for pos, marker, wrong in points:
        if not data.startswith(marker.encode(), pos):
            pytest.fail('unexpected source')
        owners = [n for n in out['node'] if n['kind'] not in ('instrument', 'division')
                  and any(a <= pos < b for _, a, b, _ in n['segments'])]
        if not owners:
            pytest.fail('missing text')
        if wrong == 'label' and not any(n.get('label_raw') == marker for n in owners):
            bad.append((pos, 'incomplete label'))
        if wrong.startswith('after:') and any(
                n['kind'] == 'provision' and n.get('label_raw') in (None, wrong[6:])
                for n in owners):
            bad.append((pos, 'deletion inside preceding article'))
        if wrong.startswith('after:'):
            designation = marker.split('　')[0]
            if not any(n['kind'] == 'provision' and n.get('label_raw') == designation
                       and n.get('state_printed') == 'repealed_marker' for n in owners):
                bad.append((pos, 'missing printed group or deletion state'))
        if wrong == 'running':
            starts = [a for n in out['node'] if n['kind'] == 'annex'
                      and n.get('label_raw') == 'ANNEX 5' for _, a, _, _ in n['segments'][:1]]
            if any(pos - 120 <= a <= pos for a in starts):
                bad.append((pos, 'restarted annex at page header'))
        if wrong == 'column' and any(n.get('label_raw') == '§ 2.' for n in owners):
            bad.append((pos, 'adjacent column'))
        if wrong == 'joined':
            current = {n['node_key'] for n in owners if n['kind'] == 'provision'}
            if len(current) != 1 or current & groups:
                bad.append((pos, 'not a distinct provision'))
            groups.update(current)
        for n in owners:
            if n['kind'] == wrong or (wrong == 'mixed' and n['kind'] == 'provision'
                    and any(a <= 300755 < b for _, a, b, _ in n['segments'])):
                bad.append((pos, n['kind']))
    assert not bad
