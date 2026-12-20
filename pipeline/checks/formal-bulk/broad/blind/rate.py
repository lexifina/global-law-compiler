"""Independent reader denominator. One vote per provision; compare cues and scored questions separately."""
from pathlib import Path
from collections import Counter,defaultdict
import json,re,math,hashlib
root=Path('blind');get=lambda p:json.load((root/p).open());types='LRTCD'
names=dict(L='displayed or labelled list',R='range or threshold',T='deadline or action window',C='internal or external reference',D='term definition')
classes=dict(fbchain='L',fborder='R',fbgrid='R',fblink='C',fbmissing='C',fbwalk='C',fbseq='L',fbband='R',fbterm='D',fbtime='T',fbref='C',fbguard='R',fbexcept='R')
def labels():
 A={};digest={}
 for p in sorted(root.glob('lead-?'))+[root/n for n in ('r3','r5') if (root/n).is_file()]:
  t=p.read_text().strip().splitlines();digest[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
  first,last=map(int,t[0].split('-'));B={i:set() for i in range(first,last+1)};assert not B.keys()&A.keys()
  assert [r.split()[0] for r in t[1:]]==list(types+'X')
  for line in t[1:]:
   key,*ss=line.split()
   for s in ss:B[int(s)].add(key)
  A.update(B)
 return A,digest

def conf(A,obs,x):
 pos={i for i in A if x in A[i]};yes={i for i in A if x in obs.get(i,set())};r=len(pos&yes);n=len(pos);p=r/max(n,1);z=1.96;w=p+z*z/(2*n);k=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n));h=1+z*z/n
 return dict(recall=[r,n],share=round(p,5),wilson95=[round((w-k)/h,4),round((w+k)/h,4)],reader_prevalence=[n,len(A)],positive_agreement=[r,len(yes)])
if __name__=='__main__':
 raw,dig=labels();A={i:f for i,f in raw.items() if 'X' not in f};B={i:r for i,r in enumerate(get('deck.json'),1) if i in A}
 assert A.keys()==B.keys();F={i:b['feature'] for i,b in B.items()};Q={i:set(b['questions']) for i,b in B.items()};features={};miss={};strata={};questions={}
 result=dict(frame=get('frame.json'),assignment=dig,read=len(raw),excluded=len(raw)-len(A),positives=sum(bool(s) for s in A.values()),languages=Counter(b['lang'] for b in B.values()),features=features,questions=questions,note='Blind uniform provision positions, shuffled after safety, eligibility & length 28..740. Masked capitals. May not generalise to long lists/tables. Shared denominator by family, NOT per construct instance. positive_agreement = reader also saw construct somewhere, not span or interpretation accuracy. Coverage = at least one corresponding question in reader-positive clause. No credit for merely screening. Wilson illustrative, not cluster corrected.')
 for x in types:
  v=features[x]=dict(name=names[x],**conf(A,F,x));miss[x]=[i for i in A if x in A[i] and x not in F[i]]
  def tally(ii):return Counter(B[i]['lang'] for i in ii)
  strata[x]=[tally(i for i in A if x in A[i]),tally(miss[x])];print(x,v['recall'],v['positive_agreement'],strata[x][1].most_common(6))
 ready=set(['fbchain','fborder','fbgrid'])
 if (root/'joins.json').exists():
  j=get('joins.json');result['joined_versions']=j['versions'];ready.update(j['ready'])
  for k,qs in j['questions'].items():
   if int(k) in Q:Q[int(k)].update(qs)
 for k,x in classes.items():
  if k not in ready:continue
  v=questions[k]=conf(A,{i:{x} if k in qs else set() for i,qs in Q.items()},x);v.update(of='reader-positive short provisions containing '+names[x]+'; sampled coverage before accuracy gates',abstain_when_applies=round(1-v['share'],5));print(k,v['recall'],v['positive_agreement'])
 for p,v in [('miss.json',miss),('strata.json',strata),('result.json',result)]:
  q=root/p;q.with_suffix('.tmp').write_text(json.dumps(v));q.with_suffix('.tmp').replace(q)
 print('read',len(raw),'usable',len(A),'positive',result['positives'])
