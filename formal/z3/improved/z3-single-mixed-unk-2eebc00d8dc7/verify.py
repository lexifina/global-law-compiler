"""Verify retirement joins; no scoring here."""
import hashlib, gzip, json, collections
if not __debug__: raise RuntimeError('assertions required')
ids=json.load(open('ids.json'))
M=list(map(json.loads,open('manifest.jsonl')))
S=list(gzip.open('sources.jsonl.gz')); C=list(gzip.open('cards.jsonl.gz'))
H=lambda z: hashlib.sha256(z).hexdigest()
def accept(i,m,s,c):
    x=json.loads(s); y=json.loads(c); q=m['official_unchanged']; a=json.loads(x['evidence'])
    assert i==m['original_id']==x['id']==y['id']==q['id']==y['cert']['id']
    assert m['status']=='retired_plain' and m['new_id'] is None
    assert not (m['excellent_before'] or m['excellent_after'] or q['excellent'])
    assert m['Q_before']==m['Q_after']==q['q']==0
    assert m['gates']['remaining']==q['remaining']==x['codes'].split() and 'L014' in q['remaining']
    assert m['gates']['failed']==q['failed'] and m['review']['decision']=='block'
    assert m['source_sha256']==H(s.rstrip(b'\n')) and m['card_sha256']==H(c.rstrip(b'\n'))
    assert y['signal']==a['answer']==y['cert']['reported'] and y['swap']['observed']!=y['signal']
    assert y['cert']['status']==q['query'] and len(y['conjunct_drop'])==len(a['attacks'])
    for ds,attack in zip(y['conjunct_drop'],a['attacks']):
        assert [d['status'] for d in ds]==attack['drops']
    pair=y['controls']['controls']; test=y['controls']['expected_catch_at']
    assert [p['actual'] for p in pair]==[False,True] and pair[test]['fault']!=pair[test]['actual']
    return y
assert len(set(ids))==len(ids)==227
ablate=collections.Counter(); noflip=[]
for i,m,s,c in zip(ids,M,S,C,strict=True):
    y=accept(i,m,s,c)
    for k,ds in zip(y['cert']['status'],y['conjunct_drop']):ablate.update((k,v['status']) for v in ds)
    ff=y['changes']['fields']
    if not any(f['flip'] for f in ff):
        noflip.append(i);assert any(f['delete'] is not None and f['delete']!=y['signal'] for f in ff)
assert ablate=={('sat','sat'):268,('unsat','sat'):208,('unsat','unsat'):97}
assert sorted(noflip)==['single:'+i for i in ('P126','P164','P43','P81','omission0')]
# Tamper in memory only, including mismatched rows from the same group.
for m,s,c in [(M[0]|change,S[0],C[0]) for change in [dict(Q_after=80),dict(new_id='x'),dict(original_id=ids[1]),dict(gates=M[0]['gates']|{'remaining':[]})]]+[(M[0],S[1],C[0]),(M[0],S[0],C[1])]:
    try: accept(ids[0],m,s,c)
    except AssertionError: pass
    else: raise ValueError('bad join or altered result accepted')
print('227 joins verified; five substitution-stable cases flip on deletion; 6/6 corruptions rejected.')
