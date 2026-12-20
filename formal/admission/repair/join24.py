from stage24 import *
from verify16 import test_states
from groups16 import groups
import tiers

def parsed(text):
 a=json.load(open('args24.json'));calls=set(x['call']for x in a['ids']);got={};traces={};docs={}
 for l in text.splitlines()[2:]:
  m=re.fullmatch('R24 ([0-9]+) (true|false)',l);need(m,'format');i=int(m[1]);need(i not in got,'dup');got[i]=(m[2]=='true')
 need(got.keys()==calls,'missing')
 for x in a['data']:docs[x['doc']]=x
 for row in a['ids']:
  d=row['doc'];xs=tuple(row['targets']);j=row['call'];ys={k for branch in docs[d]['tree']for k,on in branch if on}
  need(all(n in ys for n in xs)is got[j],'index mismatch');traces[d,xs]=(j,got[j])
 return docs,traces

def connect(x,q,r,z,t):
 test_states(x,q);arg=x['items'][0];w=q['doc'];d=w['sha'];a=r['text'].encode();need(not q['second']and q['unit']=='table row','scope')
 anchor(w,a);need(not any(r['fields'][j]['start_byte']<w['start'] for j,_ in z['heads']+z['refs'])and not a[w['end']:].strip(),'partial')
 def pin(y,j):
  f=r['fields'][j];s,e=f['start_byte'],f['end_byte'];need((y['file'],y['sha'],y['start'],y['end'],y['span'],y['value'])==(w['file'],d,s,e,H(a[s:e]),f['value']),'pin')
 p,c=[arg['value'][u]for u in ['label','item']];k=key(p,c);refs=[j for j,n in z['refs'] if n==k];need(refs,'shape');pin(arg,refs[0]);tab=ast.literal_eval(q['law'].removeprefix('Destination table '));supply=[];seen=set();e=x['entries']
 need(len(e)==len(z['heads'])==len(set(tab))==len(tab),'length')
 for item,(j,label),kids in zip(e,z['heads'],z['children']):
  need(label not in seen and label in tab,'domain');seen.add(label);pin(item['head'],j);need(len(kids)==len(item['children']),'kids')
  for kid,(child,v)in zip(item['children'],kids):
   pin(kid,child)
   if v==c:supply.append(label)
 n=len(set(supply));u=tab.index(p);need(sorted(set(supply))==x['printed']==x['prefix']==sorted(tab[:n]),'supplied')
 need(q['rules']==dict(rows=[[u,u],[0,n-1]]) and q['domain']==[0,len(tab)-1]and q['template']=='impossible','formula')
 h,res=t[d,(k,)];need((u<n)==res and x['reported']is not res,'result')
 return dict(doc=d,h=h,key=k,occurrences=refs,present=res)

def run():
 docs,t=parsed(Path('batch24.log').read_text());calls=dict(t.values());print('calls',collections.Counter(calls.values()),'refs',collections.Counter(b for (d,xs),(k,b)in t.items() if len(xs)==1))
 args={x['id']:x for x in load('span16.gz')if x.get('status')=='full local label table'};origin={x['id']:x.get('reason','already')for x in load('verify16.gz')};out={};claims=[];g=groups();keys={l.split()[0]for l in open('held24.locks')}
 survey=Path('../../waves/w03/survey.trace.gz');need(H(survey.read_bytes())==open('locks16.sha').readlines()[1].split()[0],'survey')
 rd={r['source']['sha256']:r for r in load('read16.gz')if r['source']['sha256']in docs}
 for v in load(survey):
  r=v[0]if type(v)==list else v;i='kit:'+r['receipt'];q=r['question'];d=q['doc']['sha']
  if i not in args or i in out:continue
  need(receipt(r)==i and g[i]in keys,'pin');a={'v16':origin[i]};out[i]=a
  try:
   need(d in docs,'grammar');a.update(connect(args[i],q,rd[d],docs[d],t))
   if origin[i] not in ('already','extra labels'):claims.append(dict(id=i,clear=['L014'],two_readings=True,search=False,used=False,reason='Physical-line index membership and reference labels only. All occurrences of the same key coalesced. No hierarchy or role assertion.',evidence=['READ24.md','freeze24.sha','index16.sha','match24.json','args24.json','batch24.log']))
  except Reject as e:a['reason']=str(e)
 need(len(out)==len(args)==144,'coverage');print(collections.Counter(x.get('reason',x.get('present'))for x in out.values()),'new',len(claims),collections.Counter(x['v16'] for x in out.values()if 'reason'not in x));return out,claims
if __name__=='__main__':
 out,a=run();commit('match24.json',json.dumps(out).encode());commit('proposal24.json',json.dumps(a).encode())
 v,_=tiers.partition(tiers.base(),{x['id']:x for x in a});print(v['sound'],v['strong'])
