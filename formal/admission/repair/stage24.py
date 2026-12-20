"""Only the archived second reading. One physical-line index per full text, no formulas."""
from span16 import *
from filter16 import safe16

def key(p,c):
 need(re.fullmatch('[1-9][0-9]*',p) and re.fullmatch('[a-z]',c),'key');return int(p)*32+ord(c)-96

def parse(r):
 validate(r);t=r['text'];b=t.encode();need(safe16(t),'scope');d=r['source']['sha256']
 def term(f):
  l,h=f['start_byte'],f['end_byte'];need(0<=l<h<=len(b) and len(t[:f['start']].encode())==l and t[f['start']:f['end']]==b[l:h].decode(),'byte');return b[l:h].decode()
 heads=[];refs=[];levels=[]
 for j,f in enumerate(r['fields']):
  v=f['value'];a=f['start'];p=v.get('label');k=v.get('kind')
  if f['role']=='list' and k in ('child','parent'):
   if k=='parent':
    if not re.fullmatch('[1-9][0-9]*',p)or term(f)!='('+p+')':return
    heads.append((j,p));levels.append([])
   elif heads:
    if not re.fullmatch('[a-z]',p)or not re.fullmatch(r'\('+p+r'\)|'+p+r'[.)]',term(f),re.I|re.ASCII):return
    levels[-1].append((j,p))
  if f['role']=='reference' and re.fullmatch('[1-9][0-9]*',p) and re.fullmatch('[a-z]',v.get('item','')):
   c=v['item'];raw=term(f);g=re.search(r'(?i)(?:\bsubsections?\s*\(|\bayat\s*\(|\bodseku\s*)$',t[:a]);
   if not g or not re.fullmatch(p+r'(?:\)[ \t]*\(|[ \t]+písm\.[ \t]+|\)[ \t]+huruf[ \t]+)'+c,raw,re.I):continue
   if t[f['end']:f['end']+1].isalnum():continue
   refs.append((j,key(p,c)))
 if not refs or len(heads)<2:return
 tree=[]
 for (j,p),children in zip(heads,levels):
  tree.append([[key(p,c),True]for i,c in children]or[[32*int(p),False]])
 payload=dict(heads=heads,children=levels,refs=refs,tree=tree,targets=sorted({n for j,n in refs}))
 return dict(doc=d,**payload)

def arrays():
 # canonical order, freeze once per held object; no filtering on outcomes
 seen=set()
 for r in load('read16.gz'):
  a=parse(r)
  if a:
   need(a['doc'] not in seen,'duplicate');seen.add(a['doc']);yield a

def lean(t):
 if len(t)==1:
  if type(t[0][0])is int:
   n,b=t[0];return f'(.leaf {n} {str(b).lower()})'
  return lean(t[0])
 m=len(t)//2;return '(.fork '+lean(t[:m])+' '+lean(t[m:])+')'

def batches(a):
 # check original implementations once per distinct query and once per target set
 src=['import Resolve','set_option maxRecDepth 10000', '#print axioms indexOk','#print axioms resolveAll'];calls={};trees={};ids=[]
 for row in a:
  t=lean(row['tree']);ns=row['targets'];asks=sorted({tuple(ns),*((n,)for n in ns)})
  if t not in trees:
   trees[t]=len(trees);src.append('def bundle'+str(trees[t])+' : Tree := '+t)
  for xs in asks:
   arg=f'bundle{trees[t]} {list(xs)}'
   if arg not in calls:
    n=len(calls);calls[arg]=n
    src.extend([f'def decision{n} := resolves {arg}', f'theorem cert{n} : decision{n} = true ↔ ∀ i ∈ {list(xs)}, Has i bundle{trees[t]} := resolveAll {arg}',f'#eval IO.println ("R24 {n} " ++ toString decision{n})'])
   ids.append(dict(doc=row['doc'],bundle=trees[t],targets=xs,call=calls[arg]))
 return ids,'\n'.join(src)+'\n'

def commit(p,b):
 f=Path(p)
 if sys.argv[1:]==['emit']:
  with f.open('xb')as o:o.write(b)
 need(f.read_bytes()==b,'drift '+p)
if __name__=='__main__':
 a=list(arrays());i,b=batches(a);print('docs',len(a),'occurrences',sum(len(r['refs'])for r in a),'apps',len(i),'distinct',len(set(x['call']for x in i)))
 commit('args24.json',json.dumps(dict(data=a,ids=i),separators=(',',':')).encode());commit('Batch24.lean',b.encode())
