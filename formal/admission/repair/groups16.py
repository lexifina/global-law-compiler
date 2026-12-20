from receipts import *
from datetime import datetime,timezone
root=Path('../improved/LOCKS')
def groups():
 k={}
 for g,ids in json.load(open('gid16.json')).items():
  need(re.fullmatch('[a-zA-Z0-9-]+',g),'bad group')
  for i in ids:need(i not in k,'duplicate');k[i]=g
 return k
def acquire(keys,fn):
 stamp='proof-repair '+datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')+'\n'
 mine=set();busy=set()
 with open(fn,'x')as o:
  for g in sorted(set(keys)):
   need(re.fullmatch('[a-zA-Z0-9-]+',g),'unsafe')
   try:
    with (root/(g+'.lock')).open('x')as f:f.write(stamp)
   except FileExistsError:busy.add(g);continue
   print(g,stamp,end='',file=o,flush=True);mine.add(g)
 print('ours',len(mine),'busy',len(busy));return mine
def check(fn,release=False):
 out=set()
 for line in open(fn):
  g,v=line.split(' ',1);p=root/(g+'.lock');need(v.startswith('proof-repair ') and p.read_text()==v,'lost')
  if release:p.unlink()
  out.add(g)
 return out
if __name__=='__main__':
 if sys.argv[1]=='release':print(len(check(sys.argv[2],True)))
 elif sys.argv[1]=='wave':
  d=groups();vv=collections.Counter()
  for ps,i,q,_ in targets():
   w=ps[0].split('/')[1];a=q['doc']
   if ps[0].startswith('waves/') and w in sys.argv[3:] and a['part'] in ('national','sub','local'):vv[d[i]]+=1
  own=acquire(vv,sys.argv[2]);print(sum(vv[k]for k in own),sum(vv.values()))
