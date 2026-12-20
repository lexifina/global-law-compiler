import re,hashlib,datetime
months='tammi helmi maalis huhti touko kesä heinä elo syys loka marras joulu'.split()
date=re.compile(r'Tämä laki tulee voimaan (\d{1,2}) päivänä ([a-zä]+)kuuta (\d{4})\.')
idpat=r'\(([1-9]\d{0,3}/(?:18|19|20)\d{2})\)'
end=re.compile(r'(?m)^Tällä lailla kumotaan [^\n.;:§()]{0,140}laki '+idpat+r'(?: siihen myöhemmin tehtyine muutoksineen)?\.(?=\s|$)')
host=re.compile(r'\b[\w-]*lai(?:ssa|n|sta|lla|lle|in) '+idpat+r' (?:(?:\d+[ a-z]*§[:a-zä]* )?(?:säädetään|tarkoitet\w+|mukaan|mukais\w+|nojalla)|\d+ ?[a-z]? §(?:[:a-zä]+)?)(?!\w)')
neg=re.compile(r'(?i)kumot|voimaan|siirtymä|aikaisemmin|ennen |edelleen|lakann|viittau|sijasta|sijaan|muutetta|muuttamisesta|voimassa ol|päätty|sovellettiin|aiemmin')
def detect(t):
 ds=date.findall(t)
 if len(ds)==1 and ds[0][1] in months:
  d,m,y=ds[0]
  try: dt=datetime.date(int(y),months.index(m)+1,int(d))
  except ValueError:return
  for x in end.finditer(t):
   if int(x[1][-4:])<dt.year<=2025 and t.count(x[1])==1: yield 'end',x[1],x[0],dt.isoformat()
 if neg.search(t):return
 for x in host.finditer(t):
  if t.count(x[1])==1:yield 'host',x[1],x[0],None
H=lambda b:hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 import gzip,json,collections
 by=collections.defaultdict(list)
 for c,a,p,f,y,u,l,m,t in map(json.loads,gzip.open('pool.gz')):
  if c!='fi' or not re.search(r'#(?:chap:\d+/)?par:\d+[a-z]?$',p):continue
  for r,k,w,dt in detect(t):by[r,k].append(dict(act=a,prov=p,file=f,level=l,commit=m,ph=H(t.encode()),w=w,dt=dt))
 rows=[]
 for (r,k),hs in list(by.items()):
  es=by['end',k]
  if r!='host' or len(es)!=1:continue
  for h in hs:
   if h['act']!=es[0]['act']:rows.append(dict(target=k,host=h,end=es[0]))
 print(len(rows),len(set(x['target'] for x in rows)))
 json.dump(rows,open('cand.json','w'))
