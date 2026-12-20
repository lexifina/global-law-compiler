from pre19 import *
from archive19 import squish
import re,gzip,read19
from collections import Counter
# original offsets and mapping for typed fields
def locate(z,s,a,b):
 a0=z['start'];T=lambda t:len(t.encode());prefix=lambda i:T(s[:i]) if z['format']=='plain'else T(s[:i].encode().decode('cp1252'))
 if z['format']=='literal':
  side=load('span8')['decks']['T1']['side']['0'];assert z['sha']==side['sha'];k=0;out=[]
  for l,h in side['ranges']:
   u,v=max(a,k),min(b,k+h-l)
   if u<v:out.append([l+u-k,l+v-k])
   k+=h-l
  assert sum(y-x for x,y in out)==b-a
  return dict(inflated=out)
 return dict(start=a0+prefix(a),end=a0+prefix(b))

def tie(k,pages,idx,f):
 s=lambda j:pages[idx[k][j]['key']];L=[]
 def slot(j,u,n,rep=None,times=1,at=None):
  p=idx[k][j];fields=f[p['key']];sel=[i for i,x in enumerate(fields) if x['role']=='quantity' and x['value']['unit']==u and x['value']['n']==n and (not rep or x['value']['form']==rep)]
  assert len(sel)==times,(k,j,u,n,len(sel));rr=sel if at is None else [sel[at]]
  for i in rr:
   x=fields[i];L.append(dict(segment=j,field=i,n=n,unit=u,**locate(p,s(j),x['start'],x['end'])))
 return L,slot

def bind(k,r,stmt,t):
 L,slot=t;d=k.split('/')[1];l=r['label'];numbers=list(map(int,re.findall(r'\d+',stmt)))
 if r.get('changed')or r.get('type') not in [None,'scenario','source scenario']:return None
 context='zero = model domain bound, point equalities = probes; no claim about legal selection or meaning'
 if d.startswith('hours:') and d not in ('hours:sk','hours:ee'):
  # per side index for ordinary limits, excluding the transport, judicial review etc. durations
  y=re.fullmatch(r'\(assert \(and \(<= 0 x (\d+)\) \(> x (\d+)\)\)\)',stmt);assert y and y[1]==y[2];n=int(y[1]);u=d[6:];cfg={'co':[(0,1),(1,3)],'cz':[(0,1),(1,1)],'in':[(0,1),(1,1)],'it':[(0,2),(2,2)],'lt':[(0,1),(1,3)],'pk':[(0,1),(1,2)],'pl':[(0,1),(1,1)],'pt':[(0,1),(1,1)],'ro':[(0,1),(1,1)],'ua':[(0,2),(1,1)],'za':[(0,3),(1,3)]}
  for j,c in cfg[u]:slot(j,'hour',n,times=c)
  context+='; common magnitude only, not same clock, scope, exception, stage or remedy'
 elif k.startswith('nation/N')and d in ['N2','N3','N4']:
  y=re.fullmatch(r'\(assert \(xor \(>= x (\d+)\) \(>= x (\d+)\)\)\)',stmt);assert y and y[1]==y[2]
  for j in [0,1]:slot(j,'year',int(y[1]))
 elif k=='nation/F3':
  assert numbers==[515,725];slot(2,'cent:$',515);slot(1,'cent:$',725);context+='; cents, applicability switch is assumed'
 elif k=='nation/M1':
  assert numbers==[75000,75000];slot(1,'EUR',750);slot(2,'EUR',750);slot(3,'cent:EUR',75000);context+='; whole euros × 100. Reject scanner false suffix 00 € in 750,00 €'
 elif k=='nation/M2':
  assert numbers==[100000,100000];slot(2,'JPY',100000);slot(3,'JPY',100000);slot(1,'JPY',50000);context+='; choice of specific rather than general ceiling NOT certified'
 elif k in ('intl/T1','intl/T2','intl/T3'):
  y=re.fullmatch(r'\(assert \(and \(>= age (\d+)\) \(< age (\d+)\) (?:true|\(= age \d+\))\)\)',stmt);assert y
  slot(0,'year',int(y[2]));slot(1,'year',int(y[1]),times=2 if d=='T3'else 1);context+='; C138 compressed PDF literals only, no dates, school age, exceptions, declaration or transition'
 elif d in ['E1','E2']and l.endswith(' EU'):
  y=re.fullmatch(r'\(assert \(and \(= loss \d+\) \(> loss (\d+)\)\)\)',stmt);assert y
  slot(0,'ECU',int(y[1]));context+='; ECU only. No euro conversion, interpretation of threshold or domestic comparison'
 elif k=='first/Z1' and len(numbers)>1:
  assert numbers[:3]==[0,18,20];slot(0,'year',18);slot(1,'year',20);slot(2,'year',18)
 elif k=='first/Z2':
  assert numbers in [[50000,50000],[0,50000,10],[0,50000,10000000],[50000,10]]
  slot(1,'lek',50000,'fig',2,0);slot(1,'lek',50000,'spell',2,0)
  if numbers[-1]!=50000:slot(1,'lek',numbers[-1],'fig' if numbers[-1]==10 else 'spell')
  context+='; figures and words distinguish different readings of upper amount'
 elif k=='first/Z4':
  assert numbers[0]==0 and set(numbers[1:])<={400,600}
  for j in [0,2]:
   for rep in ['word','digit']:
    slot(j,'bed',400 if j or rep=='word'else 600,rep,times=2 if j==0 and rep=='digit'else 1)
    if j or rep=='word':slot(j,'bed',600,rep)
  context+='; title and section, separate words and digits. Direction of change not certified'
 else:return None
 return dict(fields=L,scope=context,stmt=H(stmt.encode()))
def main():
 a,b,ids=get();f=json.load(gzip.open('read19.gz'));assert f==json.loads(json.dumps(read19.packet(a)));bindings=[];holds=[];review={}
 for k,d in load('archive19').items():
  s=[a[z['key']]for z in b[k]]
  if k.startswith('first/'):
   v=load('first7')['decks'][k.split('/')[1]];s=[s[x['segment']].encode()[x['start']-b[k][x['segment']]['start']:x['end']-b[k][x['segment']]['start']].decode()for x in v['quotes']]
  review[k]=[squish(''.join(s))==h or any(squish(t)==h for t in s)for h in d['quoted']]
 for nm,name in [('first7','first'),('nation9','nation'),('span8','intl')]:
  for r in load(nm)['rows']:
   k=name+'/'+r['deck'];data=(Path('../..')/r['file']).read_bytes();assert H(data)==r['sha'];lines=data.decode().splitlines()[r['line']-1:];stmt=next(x for x in lines if '(assert'in x)
   m=bind(k,r,stmt,tie(k,a,b,f));i=r['id'];ids.remove(i)
   if m:bindings.append(dict(id=i,deck=k,formula=r['formula_sha'],**m))
   else:holds.append(i)
 assert not ids;print(len(bindings),len(holds),Counter(z['deck']for z in bindings));print('not matched',[(k,v)for k,v in review.items()if not all(v)])
 overlay=[dict(id=z['id'],clear=['L014'],two_readings=True,used=False,search=False,reason='Conditional printed numerical magnitudes only. '+z['scope'],evidence=['READ19.md','freeze19.sha','link19.json','read19.gz'])for z in bindings]
 for p,val in [('link19',dict(index=b,bindings=bindings,held=holds,archive_matches=review)),('overlay19',overlay)]:
  if 'emit'in sys.argv:json.dump(val,open(p+'.json','x'),sort_keys=True)
  else:assert load(p)==val
if __name__=='__main__':main()
