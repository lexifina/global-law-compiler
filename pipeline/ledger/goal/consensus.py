"""Dates that disagree on a common number. Only stored R1 link keys and date fields."""
import collections as co,json,gzip,hashlib,datetime
from pathlib import Path
C=co.Counter;D=co.defaultdict;sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load():
 assert sha('skip.json')=='f416a41b2ce14d1fa0e166dd1c6d0c2186932a24a0be0ba584c32516c0d6df8b'
 ex=json.load(open('skip.json'));acts=set(map(tuple,ex['acts']));keys=set(ex['targets']);G=D(set);n=C();hashes={};w=C()
 for cc in 'gb ie es pl ch'.split():
  p=Path('pilot1')/(cc+'.gz');q=json.load(open(p.with_suffix('.json')));assert q['cc']==cc and q['out']==sha(p) and all(sha(k)==v for k,v in q['version'].items());hashes[cc]=q['out'];cnt=C()
  for e in map(json.loads,gzip.open(p,'rt')):
   if e['type']!='eu-date':continue
   n['links']+=1;cnt['links']+=1;k=e['celex'];a=cc,e['aid'];dt=e['observed']
   if not dt:n['undated']+=1;continue
   assert datetime.date.fromisoformat(dt).isoformat()==dt;n['dated']+=1
   if k in keys or a in acts:n['excluded']+=1;continue
   row=(cc,e['lang'],e['aid'],*e['src'],dt);G[k].add(row);n['after']+=1;w[k,row]+=1
  assert cnt['links']==q['counts']['eu_links']
 n['assertions']=sum(map(len,G.values()));n['targets']=len(G)
 assert n['links']==25152 and n['dated']==14099 and n['after']==sum(w.values())
 return G,n,w,hashes

def detect(G):
 out={};agg=C()
 for k,group in G.items():
  byact=D(set);langs=set();countries=set();texts=set();days=set()
  for c,l,a,p,h,d in group:byact[c,a].add(d);langs.add(l);countries.add(c);texts.add(h);days.add(d)
  agg.update(multi_act=len(byact)>1,multi_lingual=len(langs)>1,multi_country=len(countries)>1,any_variation=len(days)>1,mixed_acts=sum(len(d)>1 for d in byact.values()))
  if len(days)==1:continue
  for row in group:
   c,l,a,p,h,d=row;local=cross=translated=False;votes={};other={};seen=set();away=set()
   for z,m,b,r,t,x in sorted(group):
    if (c,a)==(z,b) or h==t:continue
    if x!=d:
     local|=z==c;cross|=z!=c;translated|=m!=l
    if len(byact[z,b])==1:
     if (x,t) not in seen:votes[z,b]=x;seen.add((x,t))
     if c!=z and (x,t) not in away:other[z,b]=x;away.add((x,t))
   if local or cross:
    v=C(votes.values());o=C(other.values());top,n=v.most_common(1)[0] if v else (None,0)
    out[k,row]=dict(local=local,cross=cross,translated=translated,conflict=True,majority=bool(top!=d and n>=2 and 2*n>len(votes)),unanimous=bool(d not in o and len(other)>=2 and len(o)==1))
 return out,agg

def check(G,out,w):
 assert sha('reg.json')=='4eb1146b7070ae7f59edf21d01be473256f939d25c9c1b20185899e60a09e2dc'
 R=json.load(open('reg.json'))['reg'];groups=D(set);rows={};diff=C()
 for k,g in G.items():
  day=R[k][0];assert datetime.date.fromisoformat(day).isoformat()==day
  for r in g:
   groups[k,day==r[-1]].add(r);rows[k,r]=day!=r[-1]
   if day!=r[-1]:diff[r[0]]+=w[k,r]
 # Independent conflict check by generating incompatible pairs of date buckets
 for k,g in G.items():
  buckets=D(list)
  for r in g:buckets[r[-1]].append(r)
  flags=D(set)
  for d,B in buckets.items():
   for f,A in buckets.items():
    if d==f:continue
    for r in B:
     for q in A:
      if (r[0],r[2])!=(q[0],q[2]) and r[4]!=q[4]:
       flags[r].add('cross' if r[0]!=q[0] else 'local')
       if r[1]!=q[1]:flags[r].add('translated')
  for r in g:
   got=out.get((k,r),{})
   assert bool(flags[r])==bool(got) and flags[r]=={x for x in ('local','cross','translated') if got.get(x)}
 summary={}
 for name in ['conflict','local','cross','translated','majority','unanimous']:
  verdict=set(t for t,v in out.items() if v[name]);desc={}
  for unit,weight in [('mentions',w),('assertions',{t:1 for t in rows})]:
   stats=C({'different_flag':0,'same_flag':0,'different_miss':0,'same_clear':0})
   for t,b in rows.items():stats[(('different_flag' if t in verdict else 'different_miss') if b else ('same_flag' if t in verdict else 'same_clear'))]+=weight[t]
   assert sum(stats.values())==sum(weight.values());desc[unit]=stats
  desc.update(targets=len({k for k,r in verdict}),different_targets=len({k for k,r in verdict if rows[k,r]}),different_acts=len({(r[0],r[2]) for k,r in verdict if rows[k,r]}));summary[name]=desc
 return dict(results=summary,different_mentions=diff,different_targets=sum(not b for k,b in groups),both_days=sum(not b and (k,True) in groups for k,b in groups))
if __name__=='__main__':
 G,n,w,hashes=load();out,agg=detect(G);result=check(G,out,w)
 print(json.dumps(dict(load=n,scan=agg,script=sha(__file__),input=hashes,**result),sort_keys=True,indent=1))
