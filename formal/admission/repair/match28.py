from verify22 import *
import surface28
from tiers import partition,base,dump

def bind(r,x,q):
 z=x['items'];validate(r);w=Window(q['doc']);d=w.d;t=w.whole;b=t.encode();need(r['text']==t and r['source']['sha256']==d['sha'],'doc')
 need(len(z)==2 and z[0]['value']['term'] in ('article','child'),'marks');p=z[0]['value']['label'];kind=z[0]['value']['term']
 cs=[f for f in r['fields']if f['role']=='reference'and f['value']['number_at']==w.lo+z[0]['relative']];need(len(cs)==1,'no exact anchored pair');c,=cs;v=c['value'];need(v['unit']==kind and p==v['label'],'kind and label')
 a,h=v['head'];m=[f for f in r['fields']if f['role']=='list'and [f['start'],f['end']]==[a,h]and f['value']==dict(unit=kind,label=p)];need(len(m)==1,'head');head,=m
 need(a<h<c['start'] and w.lo<=c['start']and c['end']<=w.lo+len(w.t),'outside');need(v['qualified']is x['suffix'],'suffix')
 for item,f in zip(z,[c,head]):
  l,u=item['start'],item['end'];i,j=f['start_byte'],f['end_byte'];need(0<=i<=l<u<=j<=len(b)and H(b[l:u])==item['span'] and b[l:u].decode().strip('().°')==p,'member')
  need(i==len(t[:f['start']].encode())and j==len(t[:f['end']].encode()),'offset')
 need(not q['second']and q['template']=='circle' and q['domain']==[0,1] and q['rules']==dict(steps=[dict(no=[[0,0]],otherwise='copy',yes=[[1,1]] if v['qualified']else [])]),'encoding');test_states(x,q)
 return dict(key=H(b),fields=[w.point(f)for f in [head,c]],basis='Equal numeral marks at leading typed title or bare leading number / numbered line and explicit reference; adjacent parenthetical suffix bit. Bare number has no independent unit name. No legal meaning. Binary scenario conditional only.')

IDS=set(json.load(open('ids28.json')))
def run():
 s.reads={r['source']['sha256']:r for r in surface28.stream()};d={r['id']:r for p in ['verify16.gz','verify22.gz']for r in load(p)if r['id'] in IDS};x={r['id']:r for p in ['span16.gz','verify22.gz']for r in load(p)if r['id']in d};need(len(d)==len(x)==188,'size');seen=set()
 for f in ['formal.locks.gz','tests.locks.gz','uk.lock','un.lock']:
  p=Path('../../waves/w09')/('field' if f=='formal.locks.gz'else'formal')/f;need(H(p.read_bytes())+'  '+f in Path('locks16.sha').read_text().splitlines(),'pin')
  for v in (load(p)if f.endswith('gz')else [json.load(open(p))]):
   r=v[0]if type(v)==list else v;i='kit:'+r['receipt']
   if i not in d or i in seen:continue
   need(receipt(r)==i,'receipt');seen.add(i);q=r['question'];t=s.reads[q['doc']['sha']];out=dict(id=i)
   try:out.update(bind(t,x[i],q))
   except Reject as e:out['reason']=str(e);yield out;continue
   for fault in ['heading','coordinate','branch','negative','header','suffix']:
    v=deepcopy(t);y=deepcopy(x[i]);u=deepcopy(q)
    if fault=='header':y['items'][1]['start']+=1
    if fault=='suffix':y['suffix']=not y['suffix']
    if fault=='heading':v['fields']=[f for f in v['fields']if f['role']!='list']
    if fault=='coordinate':y['items'][0]['start']+=1
    if fault=='branch':a=u['rules']['steps'][0];a['yes']=[]if a['yes']else [[1,1]]
    if fault=='negative':y['reported']=not y['reported']
    try:bind(v,y,u)
    except Reject:continue
    raise RuntimeError(fault)
   yield out
 need(seen==d.keys(),'coverage')
if __name__=='__main__':
 data=list(run());print(collections.Counter((x.get('reason')or(x['fields'][1]['value']['unit'],x['fields'][1]['value']['qualified']))for x in data));ok=[dict(id=x['id'],clear=['L014'],two_readings=True,used=False,search=False,reason=x['basis'],evidence=['READ28.md','surface28.gz','match28.gz','freeze28.sha','locks16.sha'])for x in data if 'reason'not in x]
 v,_=partition(list(base()),{x['id']:x for x in ok});print(v['sound'],v['strong'])
 if sys.argv[1:]==['emit']:
  need(not any(Path(p).exists()for p in ['match28.gz','overlay28.json']),'frozen');write('match28.gz',data);dump('overlay28.json',ok)
 need(data==list(load('match28.gz'))and ok==json.load(open('overlay28.json')),'replay')
