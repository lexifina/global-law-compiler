"""Post-freeze join: no digit/list/quantity extraction changes. See SCOPE5.md."""
from route4 import *
from blind_extract import literal,ROM

def field(d,a,b,v):
 t=d['text'];base=d['source']['locator']['start'];s=base+len(t[:a].encode());e=s+len(t[a:b].encode())
 need(0<=a<b<=len(t),'range')
 return dict(start=s,end=e,sha=H(t[a:b].encode()),value=v)

def linked(k,s,d):
 a=s['ref'];need(d['source']['locator']==a and s['key']==k,'ref')
 need(d==literal(dict(text=d['text'],ref=a,key=k)),'extraction')
 for f in d['fields']:
  p=field(d,f['start'],f['end'],None)
  need([p['start'],p['end']]==[f['start_byte'],f['end_byte']],'offset')
 return d

def labels(d):
 # post-freeze: intersect enumerated candidates with line starts. Retain both
 # readings of (i) etc; only whole runs typed Roman or arabic here.
 by={'roman':[],'arabic':[]};t=d['text']
 for f in d['fields']:
  if f['role']!='list' or f['value']['separator']!='round':continue
  i=f['start'];j=f['end'];tok=t[i+1:j-1]
  if t[t.rfind('\n',0,i)+1:i].strip() or tok!=f['value']['token']:continue
  for cat in by:
   v=f['value'][cat]
   if v is not None:by[cat].append(field(d,i+1,j-1,v))
 return by

def seven(d,side,e,operation,args):
 r=e['reader'];variant=e['label'];need(variant in ['held','clean','one_change'],'scenario')
 need(side['ref']['sha']==r['sha']and [side['x'],side['y']]==r['offsets'],'anchor')
 # align only on shared window (address of duplicated token; extents). No
 # search for some subsequence which matches the supplied values.
 left,right=r['offsets'];w=r['tokens'].split();i=next(j for j,v in enumerate(w[:-1]) if w[j+1]==v)
 pool=[(k,ls,j-i)for k,ls in labels(d).items()for j,p in enumerate(ls)if p['start']==left]
 need(len(pool)==1,'unique family');cat,ls,start=pool[0];need(start>=0,'short')
 spans=ls[start:start+len(w)];need(len(spans)==len(w) and spans[i+1]['start']==right,'window')
 printed=[p['value']for p in spans];fmt=lambda x:ROM[x-1] if cat=='roman'else str(x)
 need([fmt(x)for x in printed]==w and printed==r['held'],'disagreement')
 clean=list(range(printed[0],printed[0]+len(printed)))
 wrong=[j for j,x in enumerate(printed)if clean[j]!=x];need(len(wrong)==1,'not a single change')
 j=wrong[0];need(clean==r['clean']and j+1==r['position']and printed==r['one_change']and r['equals_observed'],'controls')
 v=clean if variant=='clean'else printed
 need(args==([v,printed[0]]if operation=='next'else v),'statement')
 return dict(spans=[spans],kind='list',convention=cat,scenario=variant,
             controlled_slot=j,printed=printed[j],repaired=clean[j],replacement=fmt(clean[j]))

def nearby(d,side):
 topic=side['t'];units={'age':['year'],'term':['year','month'],'vote':['share'],'custody':['day','hour'],'promulgation':['day','month','week'],'emergency':['day','month','week','hour','year']}
 opts=[]
 for f in d['fields']:
  v=f['value'];dist=abs(f['start']-side['pos'])
  if dist>220:continue
  if f['role']=='quantity':
   n,u=Fraction(v['value']),v['unit']
   if u=='percent':n/=100;u='share'
  elif f['role']=='number' and isinstance(v,dict)and 'fraction'in v:
   if v['fraction'].split('/')[-1]=='0':continue
   n,u=Fraction(v['fraction']),'share'
  else:continue
  if u not in units[topic] or not 0<n<=(1 if u=='share'else 999):continue
  opts.append((dist,field(d,f['start'],f['end'],[str(n),u])))
 if not opts:return None,'no nearby quantity'
 opts.sort(key=lambda o:o[0]);a=opts[0]
 if len(opts)>1 and a[0]==opts[1][0]:return None,'ambiguous distance'
 if a[1]['value']!=side['val']:return None,'different nearest value'
 return a[1],None

def six(ds,sides,e,args):
 b,a=sides;v,w=b['val'],a['val'];m=b['t'] in ('age','vote') or a['low']
 need([b['t'],v[0],w[0],bool(m)]==[e['reader'][k]for k in ['type','low','high','minimum']],'reader')
 need(args==[v[0],*(['<=','>']if m else['>=','<']),w[0]],'wave6')
 if v[1]!=w[1]:return dict(reason='different units')
 matches=[nearby(d,s)for d,s in zip(ds,sides,strict=True)]
 if any(r for p,r in matches):return dict(reason=' / '.join(r or 'located'for p,r in matches))
 return dict(spans=[[p]for p,r in matches],kind='quantity',scenario='point',topic_positions=[s['pos']for s in sides])

def one(d,e,f,args,ix,scenario,base):
 t=base['text'];a=base['a'];b=base['b'];changed=t.replace(a,b,1);orig=changed if ix in ('30','46')else t
 if d['text'].count(orig)!=1:return dict(reason='no unique template')
 i=d['text'].index(orig);j=i+len(orig)
 templ=field(d,i,j,orig);digits=[p for p in d['fields'] if p['role']=='number'and isinstance(p['value'],str)]
 x,y=base['x'],base['y'];record=[templ];word=[]
 if f=='w01:sum':
  # Explicit leaf indexes after the freeze (not a blind hierarchy or sum).
  idx={'25':[1,4,5,7,8,10,11,13,14],'49':[1,2,3,4],'30':[],'46':[]}[ix]
  if idx:
   for k in idx:
    p=digits[k];record.append(field(d,p['start'],p['end'],int(p['value'])))
   parts=[p['value']for p in record[1:]]
  else:
   word=[p for p in d['fields'] if p['role']=='number'and i==p['start']and isinstance(p['value'],dict)]
   p,=word;parts=[p['value']['word']];record.append(field(d,p['start'],p['end'],parts[0]))
  need(parts==e['reader']['parts'] and sum(parts)==x==e['reader']['n'],'parts')
  need(args==[parts,[x,y][scenario]],'sum')
 else:need(args==[[x,y][scenario],x],'equal')
 if ix=='6':
  import datetime
  year,day=[int(next(p['value']for p in digits if i<=p['start']<j and len(p['value'])==n))for n in (4,2)]
  need(x==datetime.date(year,12,day).weekday()and y==x+1 and (a,b)==('jeudi','vendredi'),'day')
 else:
  dt=[int(p['value'])for p in digits if i<=p['start']<j]
  need(dt[0]==(y if orig==changed else x),'digits')
  if ix in ('30','46'):need(any(p['role']=='number' and p['start']==i and p['value']==dict(word=x) for p in d['fields']),'word')
 return dict(kind='manual',spans=[record],scenario='printed'if orig==[t,changed][scenario]else 'derived',controls=[t,changed])

def build():
 s=json.loads(Path('stage5.json').read_text());ks={a['key']for v in s.values()for a in v}
 ds={d['source']['source_key']:d for d in map(json.loads,gzip.open('literals.gz')) if d['source']['source_key']in ks}
 rs=[r for r in rows()if r['family'].startswith('w')];out=[]
 bases={r['id'].split(':')[2]:json.loads(r['evidence'])['reader']for r in rs if r['family']=='w01:equal' and r['id'].endswith(':0')}
 for r in rs:
  p=wave(r);e=json.loads(r['evidence']);f=r['family'];ch,op=f.split(':');ix,*j=e['id'].split(':');i=ch+':'+ix
  need(p['id']==f+':'+e['id'],'id');item=dict(id=p['id'],args=p['args'],query=p['query'])
  if i not in s:item.update(reason='not staged')
  else:
   sides=s[i];data=[linked(a['key'],a,ds[a['key']])for a in sides];item.update(refs=[a['ref']for a in sides])
   if ch=='w07':result=seven(data[0],sides[0],e,op,p['args'])
   elif ch=='w06':result=six(data,sides,e,p['args'])
   else:result=one(data[0],e,f,p['args'],ix,int(j[0]),bases[ix])
   item.update(result)
  out.append(item)
 need(len(out)==len(set(i['id']for i in out))==144,'inventory')
 return out

def propose(row):
 if 'reason'in row:return None
 full=row['kind']=='list'and row['scenario']=='held'
 reason={'list':'address of original labels; clean/one_change are controls ONLY, not distinct originals',
  'manual':'original phrase address; manual framing and edits, no second reading of the full calculation',
  'quantity':'printed quantities located; direction, comparability and legal meaning NOT confirmed'}[row['kind']]
 if full:reason='independent literal labels incl first in supplied window; ordinal convention only; no parent, sequencing duty or legal interpretation'
 return dict(id=row['id'],clear=['L018','L014','L008']if full else['L018'],reason=reason,evidence=['wave5.json','stage5.py','wave5.py','SCOPE5.md'],two_readings=full,search=False,used=False)
if __name__=='__main__':
 out=build();v=list(filter(None,map(propose,out)))
 print(collections.Counter((x['id'][:3],x.get('reason',x.get('kind')))for x in out));print(len(v),collections.Counter(c for i in v for c in i['clear']))
 for p,x in [('wave5.json',out),('overlay5.json',v)]:
  data=json.dumps(x,sort_keys=True,ensure_ascii=False)+'\n'
  if sys.argv[1:]==['write']:Path(p).open('x').write(data)
  else:need(Path(p).read_text()==data,'drift')
