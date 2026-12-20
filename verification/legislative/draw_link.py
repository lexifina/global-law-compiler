"""Direct B1.1 source check for a single land-act store indexed by glcv.

Record one row per draw rank. Do not derive the expected held tuple from the
store, sample or sources: join the scope and existence record to actual bytes
first. Compare the two resulting traces directly; do not use file hash alone
as identity. Does not replace glcv.baseline, key, source or integrity checks.
"""
from random import Random


def link(manifest, sample, held, sources, ix):
    """sample: (id, absolute path, sha) rows. held: id -> (unit path, absolute path, sha)."""
    eligible, declared = manifest['eligible'], manifest['sample']
    draw = (Random(manifest['seed']).sample(eligible, 2000)
            if len(eligible) > 2000 else eligible)
    if not draw or len(set(eligible)) != len(eligible) or sorted(declared) != sorted(draw):
        raise ValueError('draw membership')
    if set(draw) != held.keys():
        raise ValueError('held frame')
    rows = {uid: (i, p, h) for i, (uid, p, h) in enumerate(sample, 1)}
    smap = {r['id']: (i, r) for i, r in enumerate(sources, 1)}
    if rows.keys() != held.keys() or len(sample) != len(draw):
        raise ValueError('sample row multiplicity')
    if smap.keys() != held.keys() or len(sources) != len(draw):
        raise ValueError('source row multiplicity')
    order = {uid:i for i, uid in enumerate(declared, 1)}
    renditions = {r['rendition_id']:r for r in ix.b.rows('rendition')}
    result = []
    for rank, uid in enumerate(draw, 1):
        unit, act = uid.split('/', 1)
        rel, path, digest = held[uid]
        row, name, sha = rows[uid]
        if (name, sha) != (path, digest):
            raise ValueError(f'sample row {row}')
        source_row, r = smap[uid]
        if (r['path'], r['source_sha256']) != (path, digest):
            raise ValueError(f'source row {source_row}')
        tid = r['tree_id']
        t = ix.trees[tid]
        spec = t['build_spec']
        rend = renditions[t['rendition']]
        if (spec['work'] != 'w:'+uid or rend['work'] != spec['work'] or
                spec['file'] != unit+'/'+rel):
            raise ValueError(f'tree binding rank {rank}')
        root = ix.by_key[t['root_key']]
        ext = root['ext']
        if (root['tree_id'] != tid or root.get('parent_key') is not None or
                (ext['unit'], ext['act'], ext['file']) != (unit, act, rel)):
            raise ValueError(f'root rank {rank}')
        a = ix.acq[t['acquisition']]
        if (a['holding'], a['path'], a['source_sha256'], a['retrieved_from']) != (
                unit, rel, digest, 'file:'+path):
            raise ValueError(f'acquisition rank {rank}')
        result.append(dict(rank=rank, id=uid, manifest_row=order[uid], sample_row=row,
                           source_row=source_row, sha256=digest, text=rend['text'],
                           tree=tid, root=t['root_key'], acquisition=t['acquisition']))
    return result
