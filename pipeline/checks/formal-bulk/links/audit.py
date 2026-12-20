from pathlib import Path
import json,sys,hashlib
from collections import Counter as C,defaultdict as dd
sys.path.insert(0,'../broad/blind');import rate as r;r.root=Path('../broad/blind')
D=lambda p:json.loads(Path(p).read_bytes());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
A={i:s for i,s in r.labels()[0].items() if 'X' not in s};J=r.get('joins.json');deck=r.get('deck.json');layers=[D('../'+x+'/qa/union.json') for x in ('extra','literal','locus','transit')];classes=D('../bulk.json')['transit']['union']['classes'];data=D('dev.json');B=D('sample.json');K=D('keys.json');T=D('tally.json')
assert len(A)==647 and len(data)==len(K)==len(deck)==663
matched=C();flow=dd(C);langs=dd(C);token=dd(C);g=C();ids=dd(list)
for i,e in enumerate(data,1):
 z=B.get(str(i),[]);l=K[i-1][0];assert deck[i-1]['lang']==l
 if z:
  assert all(y==z[0] for y in z)
  cat,allcats,F=z[0];matched['repeated' if len(z)>1 else 'single']+=1
 else:
  assert not e['cit'];cat='none';F=[];matched['unit_0' if e.get('index') else 'missing_index']+=1
 # Raw import ignores duplicated source identifiers; reconcile the set of visible offsets.
 src={(a,b,r,same) for a,b,r,j,eq,same,*_ in e['cit']};imp={(a,b,r,same) for a,b,r,eq,w,same,_ in F}
 if src!=imp:matched['different']+=1
 if i not in A:continue
 q=set(deck[i-1]['questions'])|set(J['questions'].get(str(i),[]))
 for w in layers:q.update(w['question'][str(i)])
 flag=any(classes.get(k)=='C' for k in q);pos='C' in A[i];group=('pos' if pos else 'neg')+('_scored' if flag else '_omit')
 if cat=='none' and not e.get('index'):cat='missing'
 flow[group][cat]+=1
 if group!='pos_omit':continue
 langs[l][cat]+=1;ids[cat].append(i)
 if cat in ('none','missing','origin_rest','origin_same'):
  token[l].update(set(x for a,x in e['m'] if x not in '#.,()/'))
 for a,b,r0,j,eq,same,act,dep,gr in e['cit']:
  if a:g[(r0,gr)]+=1
print(matched);print(flow);print(g.most_common(12));print([(l,c.most_common(6)) for l,c in token.items() if sum(c.values())>=6]);print([(l,c) for l,c in langs.items() if sum(c.values())>=12])
assert matched==dict(single=650,missing_index=10,unit_0=3) and len(A)==647 and {g:sum(x.values()) for g,x in flow.items()}==dict(pos_scored=84,pos_omit=251,neg_scored=3,neg_omit=309)
assert sum(not any(a for a,*_ in data[i-1]['cit']) for v in ids.values() for i in v)==144
assert sha('tally.json')=='1eecfdf97be8ad15b6b932e2b4cc3108ac59de80ee6d84d70816a38e7eca8eea'
out=dict(tally=sha('tally.json'),sample=sha('sample.json'),dev=sha('dev.json'),join=matched,positives=335,co_location=[84,335],miss_no_positive=144,by_endpoint=flow,miss_languages=langs,stages=dict(no_index=2,no_exact=119,zero_only=23,positive=107),note='Development, not validation. Endpoint bins per V3 priority. Scores across V2..7 including singleton syntax; not necessarily the same span. Zero-only counts use raw offsets.')
Path('panel.json').write_text(json.dumps(out,sort_keys=True));print(sha('panel.json'))
