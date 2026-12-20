from match19 import *
from read19 import dec
def bind2(k,r,t,ref,a,b,f):
 if r['id']not in ref or r.get('changed')or r.get('type') not in [None,'source scenario']:return
 L,slot=tie(k,a,b,f)
 def exact(j,i,n,pre,post,u,scale=1):
  p=b[k][j];s=a[p['key']];x=f[p['key']][i];l,h=x['start'],x['end']
  assert x['role']=='number'and x['value']==dict(n=n) and s[:l].endswith(pre) and s[h:].startswith(post) and dec(s[l:h])==n
  L.append(dict(segment=j,field=i,n=n,unit=u,scale=scale,left=pre,right=post,**locate(p,s,l,h)))
 s=set(map(int,re.findall(r'\d+(?:\.\d+)?',t.replace('25.5','99'))));scope=''
 if k=='first/Z3':
  assert {3,6}<=s<={0,2,3,6};slot(0,'month',3,times=2);slot(0,'month',6,times=4)
  exact(0,18,3,'nga tre (',') deri në gjashtë (6) muaj','month')
  scope='Bare first bound of second interval takes the shared trailing unit. 2 probe, not fee amounts, comparison endpoints or fees payable.'
 elif k=='first/Z5' and not r['label'].startswith('a: '):
  for i,n,pre,post in [(16,5000,'menos de ',' habitantes'),(19,5001,'entre ',' y '),(20,10000,' y ',' habitantes'),(22,10001,'entre ',' y '),(23,50000,' y ',' habitantes'),(25,50001,'entre ',' y '),(26,150000,' y ',' habitantes'),(28,150001,'entre ',' y '),(29,300000,' y ',' habitantes'),(31,300001,'entre ',' y '),(32,1000000,' y ',' de habitantes')]:exact(0,i,n,pre,post,'people')
  if 8000 in s:exact(0,34,8000,'al menos ',' firmas','signatures')
  if 100 in s:exact(0,21,100,'al menos ',' firmas','signatures')
  assert s-{0,4000}<={x['n']for x in L};scope='0, 4000 and domain cap are probes. No interpretation of fallback; archival prompt digest mismatch.'
 elif k=='first/Z6':
  p=b[k][1];z=f[p['key']];idx=[i for i,x in enumerate(z)if x['role']=='number' and x['value']['n']==25 and a[p['key']][x['end']:].startswith(' toneladas')]
  assert len(idx)==2 and 25 in s and s<={25,24,0,99}
  for i,w in zip(idx,['inferior a ','superior a ']):exact(1,i,25,w,' toneladas','toneladas')
  scope='25 capacity only. 24, 25.5 probes. Special-case switch not interpreted.'
 elif k=='first/Z7':
  p=b[k][0];z=f[p['key']];cuts=[x['value']['n']for x in z if x['role']=='quantity'and x['value']['unit']=='population-cue'][:13]
  assert cuts[0]==[1000]and cuts[-1][-1]==1000000 and set(sum(cuts,[]))==s-{999,1}
  for c in cuts:slot(0,'population-cue',c)
  scope='1 and domain ceiling are probes, as is 999. No treatment above ceiling; no coverage or remuneration claim.'
 elif k=='first/Z8':
  for i,n,tail in [(5,25000,' euro'),(9,25001,' deri në'),(10,50000,' euro'),(14,50001,' euro'),(15,100000,' euro'),(19,100000,' euro')]:exact(1,i,n,'(',')'+tail,'EUR',100)
  assert s-{0,100,2400000,2500050}=={x['n']*100 for x in L}
  scope='Figures only. Whole euros scaled to cents; 25001 takes trailing unit. 100 is scale, 2400000/2500050 are probes. No exclusivity or complement claim.'
 elif k=='nation/hours:sk':
  assert s=={0,48}
  for j,i in [(0,3),(1,16)]:exact(j,i,48,'do ',' hodín','hours')
  scope='First 48 on each side only; other periods and exceptions present; no equivalence claim.'
 elif k=='nation/T1':
  assert s=={0,2,36};slot(0,'hour',36);slot(1,'hour',36);slot(2,'hour',36,times=2)
  scope='0..2 voyage bound hypothetical, only 36 magnitude in both contexts. No clock equivalence.'
 elif k=='nation/N5':
  assert s=={0,10,3};slot(1,'term',3);scope='0..10 test bound; 3 magnitude for state text only. No federal conclusion.'
 elif k=='nation/N1':
  assert s=={18};slot(0,'year',18);exact(1,0,18,'saanud ','-aastaseks','year');scope='18 only, polling day and eligibility not decided.'
 else:return
 return dict(fields=L,scope=scope,stmt=H(t.encode()))

def main():
 a,b,ids=get();f=json.load(gzip.open('read19.gz'));ref=set(load('link19')['held']);out=[]
 for key,name in [('first7','first'),('nation9','nation')]:
  for r in load(key)['rows']:
   k=name+'/'+r['deck'];z=(Path('../..')/r['file']).read_bytes();assert H(z)==r['sha'];t='\n'.join(z.decode().splitlines()[r['line']-1:]).split('(check-sat)')[0];m=bind2(k,r,t,ref,a,b,f)
   if m:out.append(dict(deck=k,id=r['id'],formula=r['formula_sha'],**m))
 print(len(out),Counter(x['deck']for x in out));ov=[dict(id=x['id'],clear=['L014'],two_readings=True,used=False,search=False,reason='Literal slots only. '+x['scope'],evidence=['READ19.md','freeze19.sha','link19.json','plus19.json','read19.gz'])for x in out]
 for nm,o in [('plus19',out),('overlay19b',ov)]:
  if 'emit'in sys.argv:json.dump(o,open(nm+'.json','x'),sort_keys=True)
  else:assert o==load(nm)
if __name__=='__main__':main()
