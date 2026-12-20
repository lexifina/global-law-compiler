from span16 import *
import span16 as s
# Adjudication keys fixed after extraction. Never used to generate fields.
SLOTS={317:([83,104],[136,172]),318:([466],[505]),319:([529],[558]),320:([150,156],[193,207]),321:([646],[756]),322:([739],[720]),323:([72,77,85],[94,101]),324:([754],[795]),325:([5180],[6691]),340:([1629,1637],[3633,3650])}
UNIT={'years':'year','months':'month','days':'day','hours':'hour','person':'people','money':'EUR'}
def joint(w,q,out):
 a=q['scope'];kind=q['template'];b=kind=='bands';need(kind in ('bands','impossible'),'type')
 rx=(r'Only these two putative rows near (\d+):(\d+) on a common axis; not tested for defaults or unit validity\.' if b else r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+), one subject and origin\. Nonnegative; above (\d+) fails cap\. No other tests or alternatives\. If inverted, fractions cannot help\.')
 mat=re.fullmatch(rx,a);need(mat,'format');l,r,*nums=map(int,mat.groups());l+=w.lo;r+=w.lo
 need(w.lo<=l<r<=w.lo+len(w.t),'edge');fs=[f for f in w.pick('band') if f['value']['left']['a']>=l and f['value']['right']['b']<=r];vs=[f['value']for f in fs];digits=[f for f in w.pick('quantity')if l<=f['value']['a']and f['value']['b']<=r]
 out.update(status='partial',items=[w.point(f)for f in fs],tokens=[w.point(f)for f in digits]);need(len(fs)==(2 if b else 1),'no complete reading');need(fs[0]['start']<=l<=vs[0]['left']['a']and r in (vs[-1]['right']['b'],fs[-1]['end']),'edge differs')
 rows=[[v[k]['n']for k in ('left','right')]for v in vs];x=rows[0][0];y=rows[-1][-1]
 need(all(c[k]['group']in (None,' ')for k in ('left','right')for c in vs),'grouping')
 if b:
  need(x<=rows[0][1]<rows[1][0]<=y,'order');model=rows;domain=[x,y];hit=rows[1][0]>rows[0][1]+1
 else:
  top=max(x,y)+1;need(nums==[x,y,top],'scope mismatch');model=[[x,top],[0,y]];domain=[0,top];hit=x>y
 need(q['rules']==dict(rows=model)and domain==q['domain'],'shape');need(hit==out['reported'],'reported')
 out.update(status='literal numeric',derived=dict(domain=domain,rows=model,hit=hit))
 need(x<=y,'inversion / possible clock wrap');need(not any(v['right']['unit']=='hour'and v['left']['n']>v['right']['n'] for v in vs),'clock')
 units={v[k]['unit'] for k in ('left','right')for v in vs};units.discard(None);need(len(units)==1 and 'conflict'not in units and all(v['right']['unit']in units and v['same'] for v in vs),'unresolved unit');u,=units;g=q['unit'].split(';')[0]
 need(g in ('one common printed unit, whole ticks','unsure')or UNIT.get(g,g)==u,'unit differs')
 need(not b or not any(f['value']['a']>=vs[0]['right']['b']and f['value']['b']<=vs[1]['left']['a']for f in digits) or u=='people'and all(v['right']['group']==' 'for v in vs),'intervening figures')
 out.update(status='propose literal',unit=u,basis='Two closed whole-tick rows at named slots only; common axis stipulated.' if b else 'Two named digits as closed inclusive lower and upper over nonnegative ticks; common subject assumed.')

def limits(q,idx,out):
 if idx==329:idx=318
 need(idx in SLOTS,'manual or constructed');out['items']=[];both=[]
 for f,starts in zip(('doc','second'),SLOTS[idx]):
  w=Window(q[f]);vs=[]
  for p in starts:
   a=[x for x in w.pick('number')if x['start']==p+w.lo];need(len(a)==1,'digit unavailable');x,=a;vs.append(x['value']['n']);out['items'].append(w.point(x))
  if idx==340:need(vs.pop()==1981 and 'June'in w.t[starts[0]:starts[1]],'month')
  if idx==317:rs=[vs]
  elif idx==318:rs=[[0,vs[0]]]
  else:
   rs=[]
   for n in vs:
    if rs and rs[-1][1]+1==n:rs[-1][1]=n
    else:rs.append([n,n])
  both.append(rs)
 a,b=both;hi=max(t for r in a+b for t in r)+1;domain={325:[0,4],340:[1,30]}.get(idx,[0,hi]);need(q['template']=='limits'and q['rules']==dict(a=a,b=b,mode='either')and q['domain']==domain,'comparison')
 pred=lambda t,rs:any(l<=t<=h for l,h in rs)
 hit=any(pred(t,a)!=pred(t,b)for t in range(domain[0],domain[1]+1));need(out['reported']==hit,'answer')
 out.update(status='propose literal',derived=dict(a=a,b=b,hit=hit,domain=domain),basis='Digits in corresponding named excerpts selected in adjudication, not independently aligned clauses, authority, translation or legal meaning.')
def batch():
 refs={};s.reads={}
 for r in load('read17.gz'):validate(r);s.reads[r['source']['sha256']]=r
 for r in load('refs17.gz'):
  d=r['ref'];need(H(json.dumps(d,sort_keys=True).encode())==r['key'],'reference key');refs[r['key']]=d
 rows={x['id']:x for x in load('map17.gz')};route={x['id']:x for x in load('route4.gz')};seen={};used=set()
 for j,x in enumerate(load('records17.gz')):
  i=receipt(x);q=x['question'];row=rows[i];need(i not in used and route[i]['family']=='kit:'+q['template'],'ledger');used.add(i)
  for d,k in zip(filter(bool,(q['doc'],q['second'])),row['keys'],strict=True):
   w=Window(d);need(dict(file=d['file'],**anchor(d,w.b))==refs[k],'pointer')
  h=x['id'];idx=seen.setdefault(h,j);out=dict(id=i,channel=row['channel'],origin=h,index=idx,reported=route[i]['reported'],status='hold')
  try:
   if q['scope'].startswith(('Literal joint','Only these two')):joint(Window(q['doc']),q,out)
   elif q['template']=='limits':limits(q,idx,out)
   elif q['template']=='countries':raise Reject('constructed cases')
   elif row['channel']=='w02':raise Reject('withdrawal stipulated')
   else:raise Reject('bespoke transformations')
  except Reject as e:out['reason']=str(e)
  yield out
 for i,row in rows.items():
  if i not in used:yield dict(id=i,channel=row['channel'],status='hold',reason=row.get('reason','scope whole'))
 need(len(rows)==712 and len(used)==342 and len(seen)==179,'coverage')
if __name__=='__main__':
 data=list(batch());print(collections.Counter((x['status'],x.get('reason'))for x in data));print(collections.Counter(x['channel']for x in data if x['status']=='propose literal'))
 if sys.argv[1:]==['emit']:need(not Path('match17.gz').exists(),'frozen');write('match17.gz',data)
 need(list(load('match17.gz'))==data,'drift')
