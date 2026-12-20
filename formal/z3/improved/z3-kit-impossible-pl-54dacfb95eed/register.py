"""PL via CZ positional stress. Arithmetic only.
Rebinding hour tokens carries the control perturbation but holds producer probes
fixed. It is deliberately not an interpretation of the alternative passages.
"""
import json,gzip,re,itertools,sys,collections
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
sys.path.insert(0,'../tools')
from clockgap1 import first,H
assert __debug__
R={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows']}
ids=json.load(open('batch.json'))['ids'];assert len(ids)==len(R)==52
root=Path('/data/lint');counts=collections.Counter();panels={};held={}
def read(k,c):return pq.read_table('../../../'+k+'.parquet',filters=[('id','in',ids)],columns=c,use_threads=False).to_pylist()
quality=read('quality',None);assert len(quality)==len(ids) and {r['id']:r for r in quality}=={i:R[i]['quality'] for i in ids}
rows=read('register/audit',['id','evidence']);Q={r['id']:json.loads(r['evidence'])['record']['question'] for r in rows}
assert len(rows)==len(Q)==52 and set(ids)==set(Q)==set(R)

def candidates(doc,pos):
    p=(root/doc['file']).resolve(strict=True)
    assert p.is_relative_to(root/'corpora/poland-law') and p.suffix=='.md' and doc['part']=='national'
    if p not in held:held[p]=p.read_bytes()
    data=held[p];l,h=doc['start'],doc['end'];assert 0<=l<h<=len(data) and H(data)==doc['sha']
    slab=data[l:h];text=slab.decode();assert text[pos:pos+9]=='48 godzin'
    # Independently find lexical candidates in bytes without using positions.
    choices=[]
    for m in re.finditer(rb'(?<![0-9])([0-9]+) godzin\b',slab):
        a,b=l+m.start(),l+m.end();n=int(m[1]);x=len(slab[:m.start()].decode());t=data[a:b]
        assert t.decode()==text[x:x+len(t)] and l+len(text[:x].encode())==a
        choices.append(dict(token=[a,b],token_sha=H(t),numeric=[a,a+len(m[1])],number_sha=H(m[1]),value=n,position=x,selected=x==pos))
    assert sum(z['selected'] for z in choices)==1
    assert slab[pos:pos+9]!=b'48 godzin'
    return dict(file=doc['file'],label=doc['prov_id'],file_sha=H(data),span=[l,h],slice_sha=H(slab),choices=choices)

def stress(i,q):
    m=re.search(r'facts number positions \((\d+), (\d+)\); (.*)$',q['scope']);p,s,label=m.groups()
    a,b=candidates(q['doc'],int(p)),candidates(q['second'],int(s));assert len(a['choices'])==2 and len(b['choices'])==2
    base=next((u['value'],v['value']) for u,v in itertools.product(a['choices'],b['choices']) if u['selected'] and v['selected'])
    rows=lambda u,v:((0,u),(v+1,50))
    def shift(packet):
        (l,x),(y,h)=packet['rules']['rows'];assert (l,h)==(0,50);return x-base[0],y-1-base[1]
    changes=shift(q),shift(q['twin'])
    pins={d['x'] for d in q['decided']}|{q['twin']['x']}
    assert pins=={48,49}
    def profile(u,v):
        def run(dx,dy):
            x,y=u+dx,v+dy
            hits=[k for k in range(51) if all(l<=k<=h for l,h in rows(x,y))]
            assert first(x,y,0,0)==next(iter(hits),None)
            return dict(any=bool(hits),pins=[k in hits for k in sorted(pins)],support=hits)
        return [run(*ch) for ch in changes]
    ref=profile(*base);assert ref[0]['any']!=ref[1]['any']
    def signs(x):return [z['any'] for z in x]
    def probe(x):return [z['pins'] for z in x]
    out=[]
    for u,v in itertools.product(a['choices'],b['choices']):
        val=u['value'],v['value'];test=profile(*val);key=u['position'],v['position']
        good=u['selected'] and v['selected'];same=signs(test)==signs(ref);same_pins=probe(test)==probe(ref)
        if not good:
            counts['wrong']+=1;counts['both_signs']+=same;counts['plus_pins']+=same and same_pins
            counts['original_sign']+=test[0]['any']==ref[0]['any']
            panels.setdefault(key,[]).append((same,same_pins))
        else:assert test==ref
        out.append(dict(join=key,caps=val,original_and_twin=test,control=good,signs_equal=same,pins_equal=same_pins))
    return dict(anchors=[a,b],plant=label,shifts=changes,pins=sorted(pins),trials=out)

for i in ids:
    r=R[i];q=Q[i];z={}
    for k in ['doc','second']:
        if r[k]:assert all(q[k][field]==value for field,value in r[k].items())
        else:assert not q[k]
    if r['unit']=='hour':z=stress(i,q);counts['matched']+=1
    else:
        assert r['provenance']['src']=='unlocated' and not r['provenance']['permitted_source_hash']
        counts['packet_only']+=1
    print(json.dumps(dict(id=i,status='lexical only' if z else 'packet only',**z),sort_keys=True,separators=(',',':')))
assert len(held)==2 and len(panels)==3 and all(len(v)==3 for v in panels.values())
print('quality identical',len(quality),'locator',dict(counts),'all signs',sum(all(a for a,b in v) for v in panels.values()),'plus pins',sum(all(a and b for a,b in v) for v in panels.values()),file=sys.stderr)
