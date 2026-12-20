"""narrow lexical vetoes only; no approvals."""
from pathlib import Path as P
from hashlib import sha256
from collections import Counter,defaultdict
import json,sys,re
assert __debug__ and sys.argv[1:] in [['create'],['check']]
H=lambda b:sha256(b).hexdigest()
# Keep offsets in bytes. Parse in a bounded neighborhood, not the clipped right numeral.
num=rb'[0-9]+';cur='£'.encode();ge='≥'.encode()
L=re.compile(b'<'+cur+b'('+num+rb')(k|m|bn)\b')
R=re.compile(ge+cur+b'('+num+rb')(k|m|bn)\b')
subject=re.compile(rb'\b([A-Z]{2,5})\s*\Z')
def axis(b,i):
 m=subject.search(b,0,i);return m and m[1]
def slots(b,i,j):
 l=L.match(b,i);r=next((v for v in R.finditer(b,i) if v.end(1)==j),None)
 return l,r
def veto(b,i,j):
 l,r=slots(b,i,j)
 if not (l and r):return 'incomplete'
 if l[2]!=r[2]:return 'different suffix'
 a,z=axis(b,i),axis(b,r.start())
 if a!=z:return 'different labels'
 if not a:return 'no paired labels'
 return 'same label only'

def check(d,s,q):
 a,h=d['start'],d['end'];p=(P('/data/lint')/d['file']).resolve();assert p.is_relative_to(P('/data/lint/corpora'))
 b=p.read_bytes();assert H(b)==s['full']==d['sha'] and d['part']=='national'
 cut=s['char_projection'];i,j=cut['start'],cut['end'];assert H(b[i:j])==cut['sha']
 b=b[:h];l,r=slots(b,i,j);assert l and r and l[2]==r[2] and a<=i<l.end()<r.start()<j<r.end()<=h
 def span(i,j):
  assert a<=i<j<=h;return dict(lo=i,hi=j,text=b[i:j].decode(),sha=H(b[i:j]))
 def mark(m):
  lab=subject.search(b,a,m.start());return dict(token=span(*m.span()),suffix=span(*m.span(2)),label=span(*lab.span(1)) if lab else None)
 x,y=q['rules']['rows'];assert (x[1]+1,y[0])==(int(l[1]),int(r[1]))
 v=veto(b,i,j);o=dict(full=s['full'],left=mark(l),right=mark(r),veto=v,tests=[])
 def test(name,expected,z):
  actual=veto(z,i,j);assert z!=b and actual==expected
  o['tests'].append(dict(name=name,predicted=expected,actual=actual,changed_window_sha=H(z[a:])))
 test('clipped', 'incomplete', b[:j]);k=r.end()
 test('replace right suffix','different suffix',b[:j]+(b'm' if l[2]==b'k' else b'k')+b[k:])
 test('pad inside pair',v,b[:l.end()]+b' '+b[l.end()+1:]) if b[l.end()]!=32 else test('tab inside pair',v,b[:l.end()]+b'\t'+b[l.end()+1:])
 if v=='different labels':
  assert (axis(b,i),axis(b,r.start()))==(b'GWP',b'GTP')
  pos=o['right']['label']['lo'];test('rename right','same label only',b[:pos]+b'GWP'+b[pos+3:])
  prev=list(re.compile(rb'GTP\s*'+re.escape(r[0].replace(ge,b'<'))).finditer(b,a,i))
  o['nearest_prior']=span(*prev[-1].span());n=re.compile(rb'GWP\s*'+re.escape(l[0].replace(b'<',ge))).search(b,k)
  o['subsequent']=span(*n.span()) if n else None
  o['explain']='At the supplied missing tick, the lower comparison is on GWP, the upper on GTP. Substituting one coordinate for both is not warranted. No inference on complete tables.'
 return o

def load(n):return map(json.loads,P(n+'.jsonl').read_bytes().splitlines())
C=Counter();A=defaultdict(dict);out=[];labs=set()
for src,c,m in zip(load('sources'),load('cards'),load('manifest'),strict=True):
 q=src['record']['question'];i=c['original_id'];assert i==src['original_id']==m['original_id']
 o=dict(original_id=i,admit=False,packet=m['same_input_first']);out.append(o)
 if not q['unit'].startswith('£'):
  o.update(veto='outside currency grammar');C['outside']+=1;continue
 o.update(check(q['doc'],c['span'],q));C[o['veto']]+=1;C['tests']+=len(o['tests']);labs.add(o['left']['token']['lo'])
 A[o['packet']].setdefault(o['left']['suffix']['text'],i)
 assert (o['veto']=='different labels')==bool(c['base']['answer']);C['both_contexts']+=bool(o.get('subsequent'))
for o in out:
 a=A[o['packet']]
 if len(a)>1:o['same_array_different_scales']=a;C['collision']+=1
assert len(out)==126 and len(labs)==53 and C['different labels']==6 and C['collision']==12
raw=''.join(json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n' for o in out).encode()
if sys.argv[1]=='check':assert P('axes.jsonl').read_bytes()==raw
else:
 with open('axes.jsonl','xb') as f:f.write(raw)
print('axes',dict(C))
