"""Optional strong/1 profile. Extract text only; no claims or solver inputs.
All offsets in packet text are Unicode; evidence exported as UTF8 byte offsets.
"""
from copy import deepcopy
import datetime,json,re,hashlib,importlib.util
from pathlib import Path
from fractions import Fraction
from strong import require,rule,add,validate,ROLES
PROFILE='strong/1:exact/1'
RATES={'floor','ceiling','nearest_even','nearest_away','none','unstated'}
CMP={'<','<=','=','>=','>','!='}
WORD={'who','what','effect','population','reference','definition','event','scope','exception','condition','unit','list','priority'}
MODES={'may','must','must_not'}

def js(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))
def word(v):require(type(v)==str and v.strip(),'empty words')
def number(v):
 require(type(v)==int or type(v)==str and re.fullmatch(r'-?(?:0|[1-9]\d*)(?:\.\d+|/[1-9]\d*)?',v,re.A),'exact number')
 return Fraction(v)
def schema(v,*keys):require(type(v)==dict and set(v)==set(keys),'object keys')
def date(v):
 word(v);require(datetime.date.fromisoformat(v).isoformat()==v,'Gregorian date')
def span(s,t):
 i=s['start'];j=s['end'];require(type(i)==type(j)==int and 0<=i<j<=len(t) and t[i:j]==s['quote'] and bool(s['quote'].strip()),'unanchored quote')
 return i,j

def form(role,v):
 require(role in ROLES,'role')
 if role in WORD:word(v)
 elif role=='mode':require(type(v)==str and v in MODES,'mode')
 elif role=='number':number(v)
 elif role=='date':date(v)
 elif role=='quantity':
  schema(v,'value','unit','round');number(v['value']);word(v['unit']);require(v['round'] in RATES,'round')
 elif role=='period':
  schema(v,'duration','unit','start');require(number(v['duration'])>=0,'duration');word(v['unit']);word(v['start'])
 elif role=='band':
  schema(v,'lower','upper','unit');word(v['unit'])
  for key,ops in [('lower',{'>','>='}),('upper',{'<','<='})]:
   x=v[key];schema(x,'cmp','value');require(x['cmp'] in ops,'bound');number(x['value'])
 elif role=='when':expr(v)
 else:raise ValueError('unsupported role')

def expr(v,depth=0):
 require(depth<24 and type(v)==dict and v,'condition tree')
 if set(v)=={'subject','cmp','value','unit'}:
  word(v['subject']);require(v['cmp'] in CMP,'test');number(v['value']);word(v['unit']);return
 if set(v)=={'atom'}:word(v['atom']);return
 require(set(v)<={'all','any','unless'} and len({'all','any'}&set(v))==1,'connective')
 for xs in v.values():
  require(type(xs)==list and xs,'empty branch')
  for x in xs:expr(x,depth+1)

def leaves(v,p=''):
 if type(v)==dict:
  for k,x in v.items():yield from leaves(x,p+'/'+k)
 elif type(v)==list:
  for i,x in enumerate(v):yield from leaves(x,p+'/'+str(i))
 else:yield p,v

def checked(f,t):
 # Scalars use the field span. For composite values also bind EACH leaf.
 require(type(f)==dict,'field');v=f['value'];composite=type(v)==dict
 schema(f,'role','value','start','end','quote',*(['parts'] if composite else []))
 i,j=span(f,t);form(f['role'],v)
 if not composite:return
 a=f['parts'];schema(a,*(p for p,_ in leaves(v)))
 for p,x in a.items():
  schema(x,'start','end','quote');u,w=span(x,t);require(i<=u<w<=j,'leaf outside field')
  if p=='/round' and v.get('round')=='unstated':require((u,w)==(i,j),'unstated rounding scope')

def empty(r):
 require(validate(r) and r['fields']==[],'send unannotated original')
 return r['text']

def read(r,fields,reader,channel='words'):
 word(reader);t=empty(r);out=deepcopy(r);require(channel in ('words','tree','literal'),'channel')
 require(type(fields)==list and fields,'empty reading')
 seen=set()
 for f in deepcopy(fields):
  checked(f,t);sig=(f['role'],f['start'],f['end']);require(sig not in seen,'duplicate claim');seen.add(sig)
  if channel=='words':require(f['role'] in WORD|{'mode','when'} and all(type(v)==str and p.split('/')[-1]!='value' for p,v in leaves(f['value'])),'words only')
  if channel=='tree':require(r['source']['origin']=='tree','tree required')
  add(out,**f,profile=PROFILE,reader=reader,via=channel)
 return out

def blind(r,reader,reader_id):
 t=empty(r);require(callable(reader),'reader');return read(r,reader(t),reader_id)

def claims(r):
 require(validate(r) and r['fields'],'input');raw=rule(r['text'],**r['source']);rows=deepcopy(r['fields']);reader=rows[0]['reader'];channel=rows[0]['via']
 for f in rows:
  require(f.pop('profile')==PROFILE and f.pop('reader')==reader and f.pop('via')==channel,'profile')
 require(js(read(raw,rows,reader,channel))==js(r),'revalidation')
 return reader,rows

def agree(r,s):
 require(r['text']==s['text'] and js(r['source'])==js(s['source']),'source conflict')
 a,x=claims(r);b,y=claims(s);require(a.strip().casefold()!=b.strip().casefold(),'reader identity')
 require(sorted(map(js,x))==sorted(map(js,y)),'field conflict')
 return sorted(x,key=js)

PIN='64af5256baf6c176ef8031ecd4c0cf3b249113f31868b3acf71e890a0f243ae2'
def boundary():
 p=Path(__file__).resolve().parent.parent/'proofs/repair/boundary.py';buf=p.read_bytes()
 require(hashlib.sha256(buf).hexdigest()==PIN,'boundary changed: review required')
 mod=importlib.util.module_from_spec(importlib.util.spec_from_file_location('_boundary',p))
 exec(compile(buf,str(p),'exec'),mod.__dict__);return mod

def evidence(raw,file,base,r,module):
 # The caller must independently authenticate this complete file and the base offset.
 word(file);t=r['text'];data=raw[file];s=t.encode();src=r['source']
 require(type(data)==bytes and type(base)==int and 0<=base and data[base:base+len(s)]==s,'source mismatch')
 if src['origin']=='tree':
  require(src['blob']==hashlib.sha256(data).hexdigest() and (base,base+len(s))==(src['start_byte'],src['end_byte']),'tree span')
 def link(role,v,anchor):
  a,b=span(anchor,t);i=base+len(t[:a].encode());j=base+len(t[:b].encode())
  return module.field(raw,file,i,j,role,v)
 out=[]
 for f in claims(r)[1]:
  role=f['role'];v=f['value'];out.append(link(role,v,f))
  if type(v)==dict:
   for key,val in leaves(v):out.append(link(role+key,val,f['parts'][key]))
 return out

def preflight(raw,file,base,r,s,graph):
 agree(r,s);module=boundary();a=evidence(raw,file,base,r,module);b=evidence(raw,file,base,s,module)
 module.screen(raw,a,b,graph);return a,b
