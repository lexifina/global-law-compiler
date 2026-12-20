import json,hashlib,re,duckdb,collections,unicodedata as u,functools
from pathlib import Path as P
r=P('proofs/register');root=P('formal');q=duckdb.connect(':memory:',config={'threads':'1'})
L={x['name'][2:]:x['statement'] for x in json.load(open(r/'lean.json')) if x['name'].startswith('q_')};assert len(L)==177
sha=lambda b:hashlib.sha256(b).hexdigest();H=lambda a:sha(json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode());idn=lambda a:' '.join(u.normalize('NFKC',a).casefold().split())
@functools.lru_cache(maxsize=4)
def read(f):
 assert not P(f).is_absolute() and '..' not in P(f).parts and f.startswith(('corpora/','local/corpora/'));b=(P('..')/f).read_bytes();return b,sha(b)
def ref(f,field,text,digest,a,b,body):
 data,h=read(f);i=data.find(body);j=data.find(text);return dict(path=f,fileSha=h,field=field,fieldSha=digest,start=a,end=b,textSha=sha(text),bodyOffset=i,textOffset=j,uniqueBody=i!=-1 and data.find(body,i+1)==-1,hits=data.count(text))
def origin(p):
 cc=p['cc'];assert re.fullmatch('[a-z]{2}',cc)and cc not in ['cl','at','au'];idx=P('../index')/cc;d=json.load(open(idx/'META.json'))['corpus_repo'];field=p['field'];assert field in ['text','label_raw']
 for lab,body in q.execute('select label_raw,text from read_parquet(?) where act_id=? and file=? and prov_id=?',[str(idx/'provisions.parquet'),p['act'],p['file'],p['source']]).fetchall():
  v=lab if field=='label_raw'else body;a,b=p['start'],p['end'];t=p['text']
  if isinstance(v,str)and sha(v.encode())==p['sha'] and v[a:b]==t and 0<=a<b<=len(v):return ref('corpora/'+d+'/'+p['file'],field,t.encode(),p['sha'],a,b,(body or '').encode())|dict(cc=cc,act=p['act'],source=p['source'])
 raise ValueError('no indexed match')
def document(p):
 left,ref0=p['ref'].split(' / ',1);f,coords=ref0.rsplit(' @',1);loc,h=coords.split(' #');a,b=map(int,loc.split(':'));t=p['text'].encode();assert sha(t)==p['sha']
 d=ref(f,'doc',t,p['sha'],a,b,t);bs,fh=read(f);assert h==fh and bs[a:b]==t;d.update(reference=h,hashOfFile=h==fh);d.update(atByte=bs[a:b]==t,atChar=bs.decode()[a:b]==p['text'],source=left);return d
res={};C=collections.Counter();spec=dict(skipped='jump_spec',labels='duplicate_spec',doubled='doubled_spec',omission='omission_spec',figures='compare_spec',locator='compare_spec',calendar='calendar_spec',bands='gap_verified',fine='limit_spec',eligibility='ages_spec')
for folder in ['validation','events']:
 route=json.load(open(root/folder/'routed.json'))
 for i,h in json.load(open(root/folder/'locked.json')).items():
  p=json.load(open(root/'locks'/(h+'.json')));c=p['candidate'];e=c['evidence'];t=route[i];answer=t['check_result'];k=c['type'];st=L[h];a=c['approval'];assert H({i:v for i,v in p.items()if i!='sha256'})==p['sha256']==t['sha256']==h;assert a['faithful'] is True and a['receipt']==c['receipt']==H(c['reader_card']);assert idn(a['reader'])not in map(idn,[c['extractor'],c['second_by']]);assert c['second']==c['rows'];assert st.startswith(': verifiedClaim ('+spec[k]+' ')and st.endswith(str(answer).lower())
  nums=[]
  for x in sum(c['rows'],[]):
   if k=='calendar':nums.extend(map(int,x.split('-')))
   elif k=='eligibility':nums.append(int(re.fullmatch('Age(\\d+)',x)[1]))
   elif k in ('skipped','bands','fine'):nums.append(int(x))
   else:nums.extend(map(ord,x))
  assert list(map(int,re.findall('-?\\d+',st)))==nums
  edited=bool(e.get('change'))
  if folder=='validation':
   assert H(e['parts'])==e['origin_sha'];assert H(e['texts'])==e['changed_sha'] if edited else e['texts']==[x['text']for x in e['parts']];assert c['reader_card']['texts']==e['texts'];docs=list(map(origin,e['parts']))
  else:docs=list(map(document,e['docs']))
  C[folder,edited]+=1;res['q_'+h]=dict(folder=folder,id=i,path=f'formal/locks/{h}.json',edited=edited,route=t['method'],extract=c['extractor'],second=c['second_by'],receipt=c['receipt'],independence='different reader field, not authenticated; operands shared',sources=docs)
for x in map(json.loads,open(r/'method.jsonl')):
 if x['id'][0]=='P':continue
 h=H([x['typ'],x['rows']]);assert L[h].endswith(str(x['answer']).lower());res['q_'+h]=dict(folder='Control',id=x['id'],derived='bridge.controls: expected by position, name hash over type and rows, matches method answer; no law input')
assert len(res)==177
for folder in ['validation','events']:
 D=[d for x in res.values()if x['folder']==folder for d in x['sources']];print(folder,len(D),len(set(x['path'] for x in D)),collections.Counter((x['field'],x['bodyOffset']>=0,x['uniqueBody'],x['hits']>0)for x in D),collections.Counter((x.get('atByte'),x.get('atChar')) for x in D))
print(C);(r/'provenance.json').write_text(json.dumps(res))
