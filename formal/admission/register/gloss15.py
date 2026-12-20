import json,hashlib,sys,pathlib,collections
import pyarrow.parquet as pq
b=pathlib.Path(__file__).parent
legend={'members present':'P','sitting members':'S','for before casting':'F','against before casting':'A','not voting':'N'}
for x in 'abcdefghij':legend['seats in item '+x]=x
def render(d):
 if 'atoms' not in d:return None
 owners=set()
 def val(v):
  if type(v)!=dict:return str(v)
  if 'terms' in v:return '('+'+'.join([str(v['constant'])]+[str(n)+'*'+val(var) for n,var in v['terms']])+')'
  owners.add(tuple(sorted((k,u) for k,u in v.items() if k!='measure')))
  assert v['when']=='case-day' and v['unit'] in ['people','bool']
  return legend.get(v['measure'],'['+v['measure']+']')
 def expr(x):
  if type(x)==list:return '('+x[0]+' '+' '.join(expr(y) for y in x[1:])+')'
  a=d['atoms'][x];return val(a['var'])+a['op']+val(a['value'])
 r='; '.join(expr(v) for l in [d['slice'],d['q']['test']] for _,v in l)
 assert len(owners)==1,owners
 return r
def packet(rr):
 txt='Each numbered line is a separate conjunction; semicolon means AND. One subject, one day within each line. [..] Boolean, other symbols integers counting people. '+', '.join(v+'='+k for k,v in legend.items())+'\n'
 signatures={};rows={}
 for r in rr:
  if r['family'].split(':')[-1] not in ('split','entailment','turnout'):continue
  s=render(json.loads(r['evidence']))
  if s is not None:rows[r['id']]=signatures.setdefault(s,str(len(signatures)+1))
  else: rows[r['id']]=None
 return txt+''.join(n+'  '+s+'\n' for s,n in signatures.items()),rows
if __name__=='__main__':print(packet(pq.read_table(b/'followup.parquet',use_threads=False).to_pylist())[0],end='')

def apply(rr):
 txt,m=packet(rr);assert hashlib.sha256(txt.encode()).hexdigest()=='923a52f20f22456c3b95309656b3ab028105fc226da5957c0fa5ede911f66999'
 gloss=json.load(open(b/'gloss15.json'));assert set(gloss)==set(map(str,range(1,35))) and len(m)==128 and list(m.values()).count(None)==28
 for r in rr:
  if r['id'] not in m:continue
  n=m[r['id']]
  if n is None:
   assert 'TRACE' in r['codes'];r['reader']='No blind reading possible from this record; condition identifiers lack definitions. Recover the same-version atom map first.';continue
  r['reader']='Blind conjunction '+n+' (h16, identifiers normalized): '+gloss[n]
