# 
import re,json,hashlib
from pathlib import Path as P
from collections import Counter
assert __debug__
p=P('out');rows=list(map(json.loads,P('sample.jsonl').read_text().splitlines()))
want=P('want').read_text().splitlines()
assert (p/'got').read_bytes()==P('want').read_bytes() and len(want)==640
assert len(rows)==len(set(r['fp'] for r in rows))==128
mods=(p/'modules').read_text().splitlines()
assert len(set(mods))==len(mods)==30
assert sorted((p/'kernel').read_text().splitlines())==sorted('replaying '+m for m in mods)
for m in mods:
    assert not re.search(r'\b(sorry|admit|axiom|native_decide|implemented_by|unsafe)\b',P(f'src/{m}.lean').read_text()),m
ax=' depends on axioms: [propext, Classical.choice, Quot.sound]'
assert (p/'ProjectProof.log').read_text().splitlines()[0]=="'Projection.exact_stream'"+ax
for j in range(8):
    assert (p/f'Held{j}.log').read_text().splitlines()==["'SeenCases.k"+r['fp']+"'"+ax for r in rows[j*16:(j+1)*16]]
assert len((p/'sites').read_text().splitlines())==3
print('modules',len(mods),'checked axiom sets',129)
parts=0;prev=None;modes=['seq','band','cal','week'];streams={m:([],[]) for m in modes}
def packet(i,m):
    mode,item=want[5*i+1+modes.index(m)].split(' ');assert mode==m
    qs,bs=item.split('|');qs=qs.split(';') if qs else []
    assert len(qs)==len(bs) and set(bs)<=set('01')
    return qs,bs
for i,r in enumerate(rows):
    ed=r['edition'];fp=r['fp'];assert want[5*i].startswith(fp+' ')
    if ed!=prev:
        parts+=1;prev=ed
        for wire,ans in streams.values():wire.append('@ '+ed)
    for m,(wire,ans) in streams.items():
        qs,bs=packet(i,m);wire.append(' '.join([fp]+qs))
        ans.append(f"{fp} {bs or '?no-question'} {m} edition=formal-bulk-v2/snapshot/{ed} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked")
assert (p/'bridge.stdout').read_text()==f'parts {parts} rows 128\n'
for m,(wire,ans) in streams.items():
    ans.append(f'end {m} 128')
    for ext,v in [('wire',wire),('result',ans)]:
        assert (p/'stream'/f'{m}.{ext}').read_bytes()==('\n'.join(v)+'\n').encode(),(m,ext)
print('Bridge.entry matched:',parts,'parts',128,'records',4,'modes incl labels/ends')
labels=['stable','packet_order','reverse'];diffs={}
for lab in labels:
    obs=(p/lab).read_text().splitlines();assert len(obs)==640
    diff={}
    for k,(x,y) in enumerate(zip(want,obs)):
        if x==y:continue
        assert k%5>0 and x.split(' ')[0]==y.split(' ')[0]
        diff[k]=x.split('|')[1]==y.split('|')[1]
    assert bool(diff)==(lab!='stable');diffs[lab]=diff
    print(lab,'changed',len(diff),'bits indistinguishable',sum(diff.values()),'by mode',dict(Counter(modes[k%5-1] for k in diff)))
uses=[]
for i,r in enumerate(rows):
    m=r['mode'];k=5*i+1+modes.index(m);qs,bs=packet(i,m);assert qs
    uses.append(dict(fingerprint=r['fp'],edition=r['edition'],partition=r['partition'],ordinal=r['row'],input_sha256=r['raw_sha'],sample_line=i+1,expected_line=k+1,mode=m,packet_count=len(qs),bits=bs,changed={lab:('packet-only' if diffs[lab][k] else 'bits') for lab in labels if k in diffs[lab]},module=f'Held{i//16}',id='SeenCases.k'+r['fp'],use='Projection.exact_stream',kind='application-only',gates=None,points=None,Q=None,original_manifest_sha256='0a87d62817adf54c1728237257517689f27d0bf85b54768c01d0683fd00ce50e'))
assert len(uses)==128 and sum(r['packet_count'] for r in uses)==260
print('selected',len(uses),'changes',dict(Counter((lab,change) for r in uses for lab,change in r['changed'].items())))
print(''.join(json.dumps(r,sort_keys=True)+'\n' for r in uses),file=open('uses.new','x'),end='')
