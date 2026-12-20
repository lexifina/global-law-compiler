"""After exposure. Locate literals, not an independent reading or meaning."""
from receipts import *

def locate(side,ph):
 a=side['ref'];b=held(a['file']);full=anchor(a,b);need(dict(file=a['file'],**full)==a and not blocked(b.decode()),'ref')
 t=b[a['start']:a['end']].decode();need(t.count(ph)==1,'absent/ambiguous');i=a['start']+len(t[:t.index(ph)].encode());j=i+len(ph.encode());need(b[i:j]==ph.encode(),'offset')
 return dict(file=a['file'],**anchor(dict(sha=a['sha'],start=i,end=j),b))

phrases={
 'c1b8':('du Rapporteur du CNEL est de 8 ans','avant la troisième année de la législature','CNEL term vs restriction on dissolution; ordinal not a maximum term'),
 '5aa8':('nationale est de 5 ans renouvelable','avant la troisième année de la législature','term vs restriction on dissolution; ordinal not a maximum term'),
 '3f00':('la cinquième année de leur élection','avant la troisième année de la législature','different events, both ordinal not duration'),
 '9c73':('veinticuatro horas, declarará el estado de quiebra','un plazo que no exceda de seis horas','declaration clock not unambiguously custody clock'),
 '29c4':('cuarenta (40) días siguientes','los últimos diez días de sesiones','joinder time and decrees in last session days; neither a custody maximum')}

def build():
 s=json.load(open('stage5.json'));d={};out=[]
 for r in json.load(open('wave5.json')):
  if 'nearby' not in r.get('reason',''):continue
  i=r['id'];sides=s[i.replace('real:','')];need([a['ref']for a in sides]==r['refs'],'sides');l,h=sides
  v,w=l['val'],h['val'];need(r['args']==[v[0],'>=','<',w[0]] and v[1]==w[1],'formula')
  a,b,reason=phrases[i[-4:]];spans=[locate(l,a),locate(h,b)]
  d[i]=dict(operands=[v,w],spans=spans,sites=[(x['key'],x['t'],x['pos'])for x in sides],block=reason)
  out.append(dict(id=i,clear=['L018'],reason='Manual literal locations only; BLOCK: '+reason,evidence=['locate15.py','locations15.json','wave5.json','stage5.json','MISSING15.md'],two_readings=False,search=False,used=False))
 need(len(d)==len(out)==5,'inventory');return d,out
if __name__=='__main__':
 for p,x in zip(['locations15.json','overlay15.json'],build()):
  t=json.dumps(x,sort_keys=True)+'\n'
  if sys.argv[1:]==['write']:Path(p).open('x').write(t)
  else:need(Path(p).read_text()==t,'drift')
 print('5 locations, all blocked')
