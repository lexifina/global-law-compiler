"""Enumerate every policy unit, act, map type and country in scope; derive from signed ledgers."""
from pathlib import Path
from collections import defaultdict,Counter
import hashlib,gzip,json,time,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(f,v):
 path=Path(f);q=path.with_suffix('.new');q.write_text(json.dumps(v,indent=1)+'\n');q.replace(path)
def emit(f,v):f.write(json.dumps(v,separators=(',',':'))+'\n')
def read(p):return json.loads(Path(p).read_bytes())
def dispatch():
 m=read('../routes.json');assert m['map_sha256']==sha(Path('../../formal/map.json').read_bytes());out={};state=Counter()
 ext=dict(year=['fbyear'],direction=['fbchange'],pinpoint=['fblocus','fbpin'],figures=['fbwritten','fbchange'],calendar=['fbyear','fbexpiry'],bands=['fbsteps','fbcorridor'],doubled=['fbrepeat'],impossible=['fbscalar','fbtick'])
 for t in read('../../formal/map.json')['types']:
  k=t['id'];v=m['types'][k];assert t['requires']==v['requires'];sym=v['partial_symptoms']+ext.get(k,[]);a=Path('../../formal/autoform',k,'translate.py');valid=sha(a.read_bytes())==v['dispatcher']
  status='in progress' if sym else 'not started';state[v['decision']+' / '+status]+=1
  out[k]=dict(wave=t['wave'],question=t['question'],decision=v['decision'],field_map=v.get('fields'),status=status,related=sym,still_needed=v['requires'],control=v.get('controls'),dispatcher_matches=valid)
 assert len(out)==len(m['types']);save('map_scope.json',out);return dict(counts=state,map=m['map_sha256'],match=sum(x['dispatcher_matches'] for x in out.values()),paired=sum(bool(x['control']) for x in out.values()),detail='anchor/map_scope.json; controls are not applications to law; in progress = a related question, not verified preconditions')
levels={'national':'n','sub':'s','local':'l','intl':'i','nat2':'2'}
code=lambda x:levels[x['part']]+':'+x['unit']
versions=['..','../broad','../extra','../literal','../locus','../transit'];cases=['v2','v3','v4','v5','v6','v7']
def process():
 start=time.process_time();stamp=hashlib.sha256();frame=Counter();allc=defaultdict(Counter);seen=set();nplans=Counter();frtime=0;reach=defaultdict(Counter);layers=Counter();cctypes=defaultdict(Counter);ccparts=defaultdict(Counter);fver=set();stat=Counter();sc=Counter();root=Path('frame')
 for i in range(78):
  b='b%03d'%i;files=[root/(b+'.json')]+[Path(d)/'roll'/(b+'.json') for d in versions];receipt=read(files[0]);fver.add(receipt['version']);frtime+=receipt['cpu'];frame.update(receipt['counts']);shards=[]
  for p in files:
   if p.exists():stamp.update(p.read_bytes())
  for case,path in zip(cases,files[1:]):
   if not path.exists():break
   ds=read(path);assert not ds.get('missing');d={code(x):x for x in ds['rows']};assert len(d)==len(ds['rows']);shards.append(d);nplans[case]+=1
  assert len(shards)>=4
  with gzip.open(root/(b+'.units.gz')) as f:
   nr=na=0
   for line in f:
    cc,u,sig,a,y,n,k,e=json.loads(line);na+=a;nr+=n;assert u not in seen;seen.add(u);t=allc[cc];t.update(dict(units=1,eligible_acts=a,active_acts=y,screened=n,file=k,policy_out=e));ccparts[cc][u[0]]+=1
    for j,d in enumerate(shards):
     row=d.pop(u);assert row['cc']==cc and row['sig']==sig and row['formal']['facts'].get('provision',0)==n
     case=cases[j];layers[case]+=n;t[case]+=1
     if j==0:t['nominal']+=row['n']
     for z,v in row['formal']['questions'].items():cctypes[cc][z.split('|')[0]]+=v
    st='complete' if len(shards)==6 else 'in progress';stat[st]+=1;sc['no eligible rows']+=int(n==0)
   assert na==receipt['acts'] and nr==receipt['scanned'] and not any(shards)
 assert len(fver)==1 and layers['v2']==49196673
 summary={}
 for cc,t in sorted(allc.items()):
  summary[cc]=dict(status='complete' if t['v7']==t['v6']==t['units'] else 'in progress',**t,parts=ccparts[cc],questions=cctypes[cc])
 save('countries.json',summary);c=Counter();[c.update(t) for t in allc.values()]
 scope=dict(status='complete' if len(layers)==6 and nplans['v7']==nplans['v6']==78 else 'in progress',frame=frame,totals=c,plans=nplans,by_layer=layers,countries=len(allc),unit_status=stat,screen_coverage_only=sc,frame_version=fver.pop(),frame_cpu=round(frtime,3),stamp=stamp.hexdigest(),program=sha(Path(__file__).read_bytes()),routes=dispatch(),cpu=round(time.process_time()-start,3),detail='anchor/countries.json per country. frame/bNNN.units.gz [CC,unit,sig,eligible acts,acts with screened rows,screened rows,has file,excluded acts]; frame/bNNN.acts.gz [unit,BLAKE2b-128(act_id),level,language,screened rows]; unit prefix n national, 2 nat2, i intl, s sub, l local. All eligible act and unit entries in a plan inherit layer screening completion, including explicit zeroes (no eligible input); a zero is not a test. Completion denotes screening only; legal grounding in progress throughout. Questions by detector overlap, not error counts.')
 save('scope.json',scope);print(c,nplans,stat,len(allc),scope['routes'],scope['cpu'])
if __name__=='__main__':process()
