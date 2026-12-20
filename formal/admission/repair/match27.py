from span16 import *
import span16 as s
from groups16 import groups
from read27 import lex
joints=[('at least ',' and at most ',''),('mindestens ',' und höchstens ',''),('not less than ',' nor more than ',''),('um mínimo de ',' e um máximo de ',''),('','배수 이상 ','배수 이하'),('','명 이상 ','명 이하')]
# Exact slot grammar, after freeze. No claim to extract referent or a complete rule.
def confirm(q,w,reported):
 b=q['template']=='bands';need(b or q['template']=='impossible','type')
 rx=(r'Only these two putative rows near (\d+):(\d+) on a common axis; not tested for defaults or unit validity\.' if b else r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+), one subject and origin\. Nonnegative; above (\d+) fails cap\. No other tests or alternatives\. If inverted, fractions cannot help\.')
 m=re.fullmatch(rx,q['scope']);need(m,'scope');a,z,*num=map(int,m.groups());need(0<=a<z<=len(w.t),'bounds');a+=w.lo;z+=w.lo
 fs=sorted([f for f in w.pick('number')if a<=f['start']<f['end']<=z],key=lambda x:x['start']);t=w.whole
 for f,g in zip(fs,fs[1:]):need(f['end']<=g['start'],'overlapping candidates')
 vs=[f['value']['n'] for f in fs];p=a;parts=[]
 for f in fs:parts.append(t[p:f['start']]);p=f['end']
 parts.append(t[p:z]);mode='digits';ctx=None
 if b:
  if parts==['menos de ',' años de edad o más de ','']:
   need([f['value']['how'] for f in fs]==['es','es'],'words');mode='es';x,y=vs;rows=[[0,x-1],[y+1,y+2]]
  elif parts==['менее ',' человек - проводится собрание граждан, при численности жителей более ',' человек']:
   x,y=vs;rows=[[0,x-1],[y+1,y+2]]
  elif parts==['',' bis ',' | Arbeitnehmern ein Betriebsratsmitglied, |\n| ',' bis ',''] and t[z:].startswith(' | Arbeitnehmern'):
   x,y,u,v=vs;rows=[[x,y],[u,v]]
  elif parts==['',' et ',' % du plafond.\n\nSi le dépassement est supérieur à ','%']and t[:a].endswith('entre '):
   x,y,u=vs;rows=[[x,y],[u+1,u+2]]
  else:raise Reject('mixed or unsupported projection')
  domain=[rows[0][0],rows[1][-1]];hit=rows[0][1]+1<rows[1][0]
  need(0<=domain[0]<=rows[0][1]<rows[1][0]<=domain[1],'order')
 else:
  need(len(vs)==2 and parts[0]==parts[-1]=='','shape');x,y=vs
  matches=[(l,r)for l,j,r in joints if parts[1]==j and t[:a].endswith(l)and t[z:].startswith(r)];need(len(matches)==1,'joint');l,r=matches[0];ctx=[l,r]
  top=y+1;need(num==[x,y,top] and x<=y,'equation');rows=[[x,top],[0,y]];domain=[0,top];hit=x>y
 if mode=='digits':need(all(f['value']['how']=='digits' for f in fs),'digits')
 need(dict(rows=rows)==q['rules']and domain==q['domain'],'model');need(reported is hit,'answer')
 return dict(items=[w.point(f)for f in fs],domain=domain,rows=rows,hit=hit,mode=mode,context=ctx)
def run():
 s.reads={x['source']['sha256']:x for x in load('read27.gz')};need(len(s.reads)==45,'source')
 for d in load('src27.gz'):need(lex(d)==s.reads[d['key']],'drift')
 ids={x['id']:x for x in load('match25.gz')if x.get("reason")};g=groups();mine={l.split()[0]for l in open('held27.locks')}
 keys={x['id']:x['keys'] for x in load('map17.gz')if x['id']in ids};refs={x['key']:x['ref']for x in load('refs17.gz')};r={x['id']:x for x in load('route4.gz')};got=set()
 for x in load('records17.gz'):
  i=receipt(x)
  if i not in ids:continue
  u=ids[i];q=x['question'];doc=q['doc'];need(g[i]in mine and i not in got and u['origin']==x['id']and q['second'] is None,'map');got.add(i)
  w=Window(doc);k,=keys[i];d=dict(file=doc['file'],**anchor(doc,w.b));need(d==refs[k]and k==H(json.dumps(d,sort_keys=True).encode()),'pointer')
  need(r[i]['reported']is not None and r[i]['family']=='kit:'+q['template'],'plain');row=dict(id=i,index=u['index'],origin=x['id'])
  try:row.update(confirm(q,w,r[i]["reported"]))
  except Reject as e:row.update(reason=str(e))
  yield row,q,w
 need(got==ids.keys()and len(ids)==115,'set')
if __name__=='__main__':
 rows=[r for r,q,w in run()];print(collections.Counter(r.get('reason',r.get('mode'))for r in rows));print(sorted({r['index']for r in rows if 'items'in r}))
 out=[dict(id=r['id'],clear=['L014'],two_readings=True,used=False,search=False,reason='Conditional numerals only, not shared units or legal bounds.',evidence=['READ27.md','freeze27.sha','match27.gz','bound17.sha'])for r in rows if 'items'in r];print(len(out),len({r['origin']for r in rows if 'items'in r}))
 if sys.argv[1:]==['emit']:
  need(not Path('match27.gz').exists(),'frozen');write('match27.gz',rows);open('overlay27.json','x').write(json.dumps(out)+'\n')
 need(rows==list(load('match27.gz'))and json.load(open('overlay27.json'))==out,'output')
