"""Independent recall named over a precisely delimited, all-language date notation.
Uses a year-first search then reverse lookup of manually specified full forms vs actual D spans,
and an independent integer bound vs actual detect hits. Operates over every policy-passing
provision even if no digits/facts. Exhaustive raw input, not a re-count of detector positives.
"""
import json,os,sys,hashlib,runpy,gzip,time,re
from pathlib import Path
from collections import Counter,defaultdict
import pyarrow as pa,pyarrow.parquet as pq
D=runpy.run_path('detect');home=Path('../data');save=Path('../named');save.mkdir(exist_ok=True)
V=hashlib.sha256(Path('named.py').read_bytes()).hexdigest()
lexicon={
'en':'january february march april may june july august september october november december',
'fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
'pt':'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro',
'pl':'stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia',
'de':'januar februar märz april mai juni juli august september oktober november dezember',
'it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
'nl':'januari februari maart april mei juni juli augustus september oktober november december',
'ro':'ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie',
'ru':'января февраля марта апреля мая июня июля августа сентября октября ноября декабря',
}
lookup={l:{z:i for i,z in enumerate(s.split(),1)} for l,s in lexicon.items()}
years=re.compile(r'(?<![0-9])(?:1[6789]|2[01])[0-9][0-9](?!\d)')
# One plain space between tokens; month inflected for genitive when applicable.
# Surface day (possibly trailing .), month, year or English month day[,] year. Optional Spanish/Portuguese de links.
def walk(t,l):
 months=lookup[l]
 for y in years.finditer(t):
  end=y.start()
  if end<6 or t[end-1]!=' ':continue
  right=end-1
  if l in ('pt','es') and t[right-3:right].lower()==' de':right-=3
  if right<4:continue
  if l=='en' and t[right-1]==',':right-=1
  sep=t.rfind(' ',max(0,right-14),right)
  if sep<=0:continue
  m=t[sep+1:right].lower();flipped=l=='en' and m.isascii() and m.isdecimal()
  if not flipped:
   if m not in months:continue
   if l in ('pt','es') and t[sep-3:sep].lower()==' de':sep-=3
  if sep<=0:continue
  stop=sep
  if not flipped and t[stop-1]=='.':stop-=1
  a=stop
  if flipped:
   while a and t[a-1].isalpha() and stop-a<12:a-=1
   d=m;m=t[a:stop].lower()
  else:
   while a and t[a-1] in '0123456789' and stop-a<3:a-=1
   d=t[a:stop]
  if not 1<=len(d)<=2 or not 1<=int(d)<=32 or m not in months:continue
  if a and (t[a-1].isalnum() or t[a-1] in '_/'):continue
  yield a,y.end(),int(y[0]),months[m],int(d)
def impossible(y,m,d):
 last=[0,31,28+(y%400==0 or y%4==0 and y%100!=0),31,30,31,30,31,31,30,31,30,31][m];return d>last

def unit(x,b,c,problems,langs):
 base=Path('results')/b/x['part']/x['unit'];meta=json.load((base/'done.json').open());p=home/x['path'];D['safe'](p);assert D['sig'](p)==meta['sig'];acts=D['acts'](p,x);total=0
 flags=Counter()
 with gzip.open(base/'hits.gz') as f:
  for line in f:
   h=json.loads(line)
   if h['k']=='fbcal' and h['rule'] in ('date dmy','date mdy'):flags[h['fp'],h['a']]+=1
 with gzip.open(base/'facts.gz') as stream:
  for ids,aa,ts,_ in D['batches'](p,acts,x):
   D['ready']()
   for i,a,t in zip(ids,aa,ts.to_pylist()):
    k,l,q,_=acts[a]
    if q!='ok' or not t or len(t)>1500000:continue
    total+=1;line=stream.readline();assert line
    if l not in lookup or ' ' not in t:continue
    found=list(walk(t,l))
    if not found:continue
    r=json.loads(line);fp=r[0];assert r[1:5]==[k,l,a,i] and fp==hashlib.blake2b(('\0'.join([x['cc'],k,l,a,i or '',t])).encode(),digest_size=16).hexdigest()
    targets=set(found);observed=[tuple(z[1:6]) for z in r[-1] if z[0]=='D' and z[-1]!='iso' and tuple(z[1:6]) in targets]
    expected=Counter(found);have=Counter(observed);n=len(found);agreed=sum((expected&have).values());langs[l]+=n
    c.update(instances=n,joined=agreed,duplicate=sum((have-expected).values()),containing=int(n>0),covered=int(agreed>0),full=int(n>0 and agreed==n))
    if expected!=have and len(problems)<20:problems.append([fp,'span',n,agreed])
    for pos,end,y,m,d in found:
     bad=impossible(y,m,d);c['bad']+=bad
     if bool(flags[fp,pos])!=bad:
      c['different']+=1
      if len(problems)<20:problems.append([fp,'calendar',pos])
  assert not stream.readline()
 assert total==meta['formal']['facts'].get('provision',0);c['screened']+=total;c['units']+=1

def main():
 for l,s,y,m,d in [('es','31 de febrero de 1998',1998,2,31),('en','December 2, 2017',2017,12,2),('de','1. März 2000',2000,3,1),('pl','31 czerwca 1998',1998,6,31),('ru','9 января 2001',2001,1,9)]:
  assert list(walk(s,l))==[(0,len(s),y,m,d)],s
 assert not list(walk('x31 December 1995 321 June 2010 10 June 19000 /1 March 2023','en'))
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
