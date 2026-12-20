from span16 import *
import span16 as s
from groups16 import groups
from read25 import lex
units={'mm':'mm','Conseillers':'people','assalariats':'people','wahlberechtigten':'qualifier only','tonnes':'tonnes','tons':'tons'}
def confirm(q,w,reported):
 b=q['template']=='bands';need(b or q['template']=='impossible','type')
 rx=(r'Only these two putative rows near (\d+):(\d+) on a common axis; not tested for defaults or unit validity\.' if b else r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+), one subject and origin\. Nonnegative; above (\d+) fails cap\. No other tests or alternatives\. If inverted, fractions cannot help\.')
 m=re.fullmatch(rx,q['scope']);need(m,'scope');a,z,*num=map(int,m.groups());need(0<=a<z<=len(w.t),'bounds');a+=w.lo;z+=w.lo
 fs=[f for f in w.pick('band')if f['value']['ranges'][0][0]>=a and f['value']['ranges'][-1][-1]<=z];need(len(fs)==1+b,'band count');vs=[f['value']for f in fs]
 need(a==vs[0]['ranges'][0][0]and z==vs[-1]['ranges'][-1][-1],'span')
 names={v['r'].strip()for v in vs};need(len(names)==1 and next(iter(names))in units,'unit tag');name,=names
 pairs=[]
 for v in vs:
  (i,j),(k,h)=v['ranges'];t=w.whole
  need(t[i:j].isdigit()and t[k:h].isdigit()and t[j:k]==v['via'],'chars');need([int(t[i:j]),int(t[k:h])]==v['pair'],'fields')
  need(tuple(s.strip().lower()for s in (v['l'],v['via']))in {('de','à'),('de','a'),('at least','mm and at most'),('between','to'),('','bis')},'relation');need(v['pair'][0]<=v['pair'][1],'order');pairs.append(v['pair'])
 g=q['unit'].split(';')[0];need(g=='one common printed unit, whole ticks'or (g=='people'and units[name]in ('people','qualifier only')),'units')
 x=pairs[0][0];y=pairs[-1][-1]
 if b:
  need(not re.search('\\d',w.whole[vs[0]['ranges'][1][-1]:vs[1]['ranges'][0][0]]),'intervening');need(pairs[0][1]<pairs[1][0],'row order')
  rows=pairs;domain=[x,y];hit=pairs[0][1]+1<pairs[1][0]
 else:
  top=y+1;need(num==[x,y,top],'equation');rows=[[x,top],[0,y]];domain=[0,top];hit=x>y
 need(dict(rows=rows)==q['rules']and domain==q['domain'],'model');need(reported is hit,'answer')
 return dict(items=[w.point(f)for f in fs],tail=name,domain=domain,rows=rows,hit=hit)
def run():
 s.reads={x['source']['sha256']:x for x in load('read25.gz')};need(len(s.reads)==49,'source')
 for d in load('src25.gz'):need(lex(d)==s.reads[d['key']],'drift')
 ids={x['id']:x for x in load('match17.gz')if x.get('reason')in ('no complete reading','unresolved unit')};g=groups();mine={l.split()[0]for l in open('held25.locks')}
 keys={x['id']:x['keys'] for x in load('map17.gz')if x['id']in ids};refs={x['key']:x['ref']for x in load('refs17.gz')};r={x['id']:x for x in load('route4.gz')};got=set()
 for x in load('records17.gz'):
  i=receipt(x)
  if i not in ids:continue
  u=ids[i];q=x['question'];doc=q['doc'];need(g[i]in mine and i not in got and u['origin']==x['id']and q['second'] is None,'map');got.add(i)
  w=Window(doc);k,=keys[i];d=dict(file=doc['file'],**anchor(doc,w.b));need(d==refs[k]and k==H(json.dumps(d,sort_keys=True).encode()),'pointer')
  need(r[i]['reported']is u['reported']and r[i]['family']=='kit:'+q['template'],'plain');row=dict(id=i,index=u['index'],origin=x['id'])
  try:row.update(confirm(q,w,u['reported']))
  except Reject as e:row.update(reason=str(e))
  yield row,q,w
 need(got==ids.keys()and len(ids)==151,'set')
if __name__=='__main__':
 rows=[r for r,q,w in run()];print(collections.Counter(r.get('reason',r.get('tail'))for r in rows));print(sorted({r['index']for r in rows if 'items'in r}))
 out=[dict(id=r['id'],clear=['L014'],two_readings=True,used=False,search=False,reason='Conditional digits only, not shared units or legal bounds.',evidence=['READ25.md','freeze25.sha','match25.gz','bound17.sha'])for r in rows if 'items'in r];print(len(out))
 if sys.argv[1:]==['emit']:
  need(not Path('match25.gz').exists(),'frozen');write('match25.gz',rows);open('overlay25.json','x').write(json.dumps(out)+'\n')
 need(rows==list(load('match25.gz'))and json.load(open('overlay25.json'))==out,'output')
