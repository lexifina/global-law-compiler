from span16 import *
import span16 as s
from groups16 import groups
from read27 import lex
def confirm(q,w,reported):return {}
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
