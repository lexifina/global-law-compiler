"""Councils: read held markdown only. Source coordinates are absolute UTF-8 bytes."""
from receipts import *
import ast
E=ROOT/'work/formal-wave/wlform-lean/evidence'
def inputs():
 paths=ast.literal_eval((E/'collect.py').read_text().splitlines()[2][6:]);need(set(paths)==set('es ro nl fi fr br'.split()),'sources')
 for k,v in paths.items():
  f='corpora/'+v;b=safe(f).read_bytes();need(b==(E/(k+'.md')).read_bytes(),'archive')
  yield k,f,b
D=r'(?:[1-9][0-9]{0,2}(?:\.[0-9]{3})*|0)';W=D.replace('\\.',' ');N=r'[1-9][0-9]?'
def grammar(k):
 if k=='es': return [
  ('through',rf'\| Hasta ({D}) residentes \| ({N}) \|'),('closed',rf'\| De ({D}) a ({D})(?: residentes)? \| ({N}) \|'),
  ('span',rf'De ({D}) en adelante, (un) Concejal más por cada ({D}) residentes o fracción, añadiéndose (uno) más cuando el resultado sea un número par\.')]
 if k=='ro':return [(x,rf'[0-9]+\. {p} ({N})')for x,p in [('through',rf'până la ({D}), inclusiv'),('closed',rf'între ({D}) și ({D}), inclusiv'),('over',rf'peste ({D}) cu excepția municipiului București')]]
 if k=='nl':return [(x,rf'({N}) leden in een gemeente {p} inwoners[;.]')for x,p in [('below',rf'beneden de ({W})'),('closed',rf'van ({W})- ?({W})'),('over',rf'boven de ({W})')]]
 if k=='fr':return [(x,rf'{p}\n\n\|\n\n({N})')for x,p in [('below',rf'De moins de ({W}) habitants'),('closed',rf'De ({W}) à ({W}) habitants'),('from',rf'Et de ({W}) et au-dessus')]]
 if k=='fi':return [('through',rf'enintään ({W}) \| ({N})'),('closed',rf'({W})–({W}) \| ({N})'),('over',rf'yli ({W}) \| ({N})')]
 need(k=='br','country');note=r' \([^()\n]+\)'
 return [(x,rf'[IVX]+ - ([0-9](?:,[0-9])?)%{note} para Municípios com população {p}{note}(?: de)? habitantes[;.]')for x,p in [('through',rf'de até ({D})'),('between',rf'entre ({D}){note} e ({D})'),('over',rf'acima de ({D})')]]

def parse(k,f,b):
 t=b.decode();sha=H(b);result={}
 def mark(lo,hi):
  s=len(t[:lo].encode());e=len(t[:hi].encode());return dict(start=s,end=e,span=H(b[s:e]))
 for role,r in grammar(k):
  for m in re.finditer('^'+r+'$',t,re.M):
   atoms=[]
   for j,w in enumerate(m.groups(),1):
    if w in ('un','uno'):num=1
    elif k=='br' and j==1:num=int(w.replace(',',''))*(1 if ','in w else 10)
    else:num=int(re.sub(r'[. ]','',w))
    atoms.append(dict(n=num,**mark(*m.span(j))))
   if k in ['nl','br']:atoms.append(atoms.pop(0))
   need(m.start()not in result,'ambiguous');result[m.start()]=dict(**mark(*m.span()),role=role,atoms=atoms)
 rows=[result[j] for j in sorted(result)];need(len(rows)==dict(es=10,ro=10,nl=17,fr=19,br=6,fi=7)[k],'coverage '+k+' '+str(len(rows)))
 # Separate scope clauses. These are conditions on the reading, not operative date claims.
 cues=dict(es=['régimen de concejo abierto'],ro=['1 ianuarie','55 de consilieri generali'],nl=['eerstvolgende periodieke verkiezing'],fr=['23 et 30 mars 2014'],br=['exercício anterior'],fi=['Valtuutettuja vähintään','pariton','marraskuun 30 päivän'])
 scope=[]
 for cue in cues[k]:
  need(t.count(cue)==1,'scope cue');a=t.index(cue);scope.append(mark(a,a+len(cue)))
 return dict(file=f,sha=sha,size=len(b),rows=rows,scope=scope,unit={'fi':'minimum seats','br':'tenths of percent'}.get(k,'seats'))

def build():return {k:parse(k,f,b)for k,f,b in inputs()}
if __name__=='__main__':
 x=build();p=Path('read18.json');encoded=json.dumps(x,sort_keys=True,separators=(',',':'))+'\n'
 if sys.argv[1:]==['emit']:
  with p.open('x')as out:out.write(encoded)
 need(p.read_text()==encoded,'drift')
 print(H(p.read_bytes()),{k:len(a['rows'])for k,a in x.items()})
