"""Independent recall census over a precisely delimited, all-language date notation.
Uses a hyphen-pair walker with character tests (no date regex or gate) vs actual D spans,
and an independent integer bound vs actual detect hits. Operates over every policy-passing
provision even if no digits/facts. Exhaustive raw input, not a re-count of detector positives.
"""
import json,os,sys,hashlib,runpy,gzip,time,re
from pathlib import Path
from collections import Counter,defaultdict
import pyarrow as pa,pyarrow.parquet as pq
D=runpy.run_path('detect');home=Path('../data');save=Path('../census');save.mkdir(exist_ok=True)
V=hashlib.sha256(Path('census.py').read_bytes()).hexdigest()
def walk(t):
 pos=3
 while 1:
  k=t.find('-',pos+1)
  if k<0 or k+6>len(t):return
  pos=k
  if t[k+3]!='-':continue
  a=k-4;b=k+6
  if not (t[a:k].isascii() and t[a:k].isdecimal() and t[k+1:k+3].isascii() and t[k+1:k+3].isdecimal() and t[k+4:b].isascii() and t[k+4:b].isdecimal()):continue
  if a and (t[a-1].isalnum() or t[a-1] in '_-/'):continue
  if b<len(t) and (t[b].isalnum() or t[b] in '_-/'):continue
  y=int(t[a:k]);m=int(t[k+1:k+3]);d=int(t[k+4:b]);
  if 1600<=y<=2199 and 1<=m<=12 and 1<=d<=32:yield a,b,y,m,d

def impossible(y,m,d):
 last=[0,31,28+(y%400==0 or y%4==0 and y%100!=0),31,30,31,30,31,31,30,31,30,31][m];return d>last

def unit(x,b,c,problems,langs):
 base=Path('results')/b/x['part']/x['unit'];meta=json.load((base/'done.json').open());p=home/x['path'];D['safe'](p);assert D['sig'](p)==meta['sig'];acts=D['acts'](p,x);total=0
 flags=Counter()
 with gzip.open(base/'hits.gz') as f:
  for line in f:
   h=json.loads(line)
   if h['k']=='fbcal' and h['rule']=='date iso':flags[h['fp'],h['a']]+=1
 with gzip.open(base/'facts.gz') as stream:
  for ids,aa,ts,_ in D['batches'](p,acts,x):
   D['ready']()
   for i,a,t in zip(ids,aa,ts.to_pylist()):
    k,l,q,_=acts[a]
    if q!='ok' or not t or len(t)>1500000:continue
    total+=1;line=stream.readline();assert line
    if '-' not in t:
     assert b'"iso"' not in line or not any(z[0]=='D' and z[-1]=='iso' for z in json.loads(line)[-1]);continue
    found=list(walk(t))
    if not found and b'"iso"' not in line:continue
    r=json.loads(line);fp=r[0];assert r[1:5]==[k,l,a,i] and fp==hashlib.blake2b(('\0'.join([x['cc'],k,l,a,i or '',t])).encode(),digest_size=16).hexdigest()
    observed=[tuple(z[1:6]) for z in r[-1] if z[0]=='D' and z[-1]=='iso' and t[z[1]:z[2]].isascii()]
    expected=Counter(found);have=Counter(observed);n=len(found);agreed=sum((expected&have).values());langs[l]+=n
    c.update(instances=n,joined=agreed,unexpected=sum((have-expected).values()),containing=int(n>0),covered=int(agreed>0),full=int(n>0 and agreed==n))
    if expected!=have and len(problems)<20:problems.append([fp,'span',n,agreed])
    for pos,end,y,m,d in found:
     bad=impossible(y,m,d);c['bad']+=bad
     if bool(flags[fp,pos])!=bad:
      c['different']+=1
      if len(problems)<20:problems.append([fp,'calendar',pos])
  assert not stream.readline()
 assert total==meta['formal']['facts'].get('provision',0);c['screened']+=total;c['units']+=1

def main():
 assert list(walk('abc 2100-02-29 2000-02-29 and 2099-04-31!'))==[(4,14,2100,2,29),(15,25,2000,2,29),(30,40,2099,4,31)]
 assert not list(walk('X1990-12-31 2000-02-10z 2020-13-11 /2005-11-09 2001-10-11/'))
 assert impossible(2100,2,29) and not impossible(2000,2,29)
 for b in sys.argv[1:]:
  D['ready']();file=save/(b+'.json');marker=Path('shipped')/b
  if not marker.exists():continue
  receipt=marker.read_text()
  if file.exists():
   obj=json.load(file.open())
   if (obj['scanner'],obj['receipt'])==(V,receipt):continue
  clock=time.process_time();c=Counter();problems=[];langs=Counter();print(b,'begin',flush=True)
  for x in json.load(open('../plans/'+b+'.json')):unit(x,b,c,problems,langs)
  cpu=round(time.process_time()-clock,3);print(b,dict(c),cpu,flush=True);assert marker.read_text()==receipt
  q=file.with_suffix('.new');q.write_text(json.dumps(dict(scanner=V,receipt=receipt,cpu=cpu,counts=c,problems=problems,languages={l:n for l,n in langs.items() if n})));q.replace(file)
if __name__=='__main__':main()
