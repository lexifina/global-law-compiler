# Supplied locations, post-exposure; no promotion.
from pathlib import Path as P
import hashlib,json,re,subprocess,collections as C
H=lambda b:hashlib.sha256(b).hexdigest();g=P('proofs/register');e=P('formal-wave/wlform-lean/evidence');p=P('proofs/repair');S=(e/'Six.lean').read_text();assert __debug__
def extract(t,k):
 # Positive resident counts; retain verbatim separators to target number changes.
 if 'en adelante' in t:
  m=re.search(r'[0-9.]+',t);return [[int(m[0].replace('.','')),None]],[m.span()],None
 seq=list(re.finditer(r'[0-9]+(?:[ .][0-9]{3})*(?:,[0-9])?',t));n=[int(re.sub('[ .,]','',m[0])) for m in seq]
 # Romanian list index not a limit; percent and representatives not counts used here
 if k=='ro':seq.pop(0);n.pop(0)
 pos=0 if k in ('nl','br') else -1;out=seq.pop(pos).span();n.pop(pos);spans=[m.span()for m in seq]
 if len(n)==2:a,b=n
 else:
  a,=n
  if any(w in t for w in ['beneden','moins de']):a,b=1,a-1
  elif any(w in t for w in ['Hasta','até','enintään','până la']):a,b=1,a
  elif 'au-dessus'in t:b=None
  else:assert any(w in t for w in ['boven','acima','yli','peste']);a,b=a+1,None
 return [[a,b]],spans,out
def render(v):return '['+', '.join('⟨'+str(l-1)+','+('none' if u is None else 'some '+str(u))+'⟩'for l,u in v)+']'
def disagree(v,w=()):
 # Sweep in actual counts at every row entry and just after every exit
 pts={1}|{l for l,u in [*v,*w]}|{u+1 for l,u in [*v,*w] if u};return {r:sum(l<=r and (u is None or r<=u) for l,u in v) for r in sorted(pts) if sum(l<=r and (u is None or r<=u) for l,u in v)!=1}
def run(data):
 proc=subprocess.run([str(P('~/.elan/bin/lean').expanduser()),'+leanprover/lean4:v4.35.0','-j1','--stdin'],input=data.encode(),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=65)
 if proc.returncode:raise ValueError(proc.stdout[-500:]);
 assert not any(z in proc.stdout for z in (b'sorry',b'error:',b'panic'));return H(data.encode())
summary={};checks=[]
for k,src in json.loads((p/'read18.json').read_bytes()).items():
 f=P('..')/src['file'];b=f.read_bytes();assert H(b)==src['sha'] and (e/(k+'.md')).read_bytes()==b
 ts=[];v=[];parameters=[];edits=[]
 for i,r in enumerate(src['rows']):
  t=b[r['start']:r['end']];assert H(t)==r['span'];t=t.decode();ts.append(t);one,spots,out=extract(t,k);v.extend(one);parameters.append((spots,out))
 assert 'def '+k.upper()+' : List Band := '+render(v) in S
 lost=disagree(v);assert lost==({100000:2,8000001:0} if k=='br' else {})
 counter=C.Counter();
 for i,(spots,out) in enumerate(parameters):
  t=ts[i];l,r=spots[0];raw=t[l:r];n=int(re.sub('[ .]','',raw));sep='.' if '.'in raw else ' 'if ' 'in raw else ''
  for delta in (-2,-1,1,2):
   part=f'{n+delta:,}'.replace(',',sep);edits.append((i,t[:l]+part+t[r:],'edge'))
  if out:
   a,z=out
   for digit in '123456789':
    if digit!=t[z-1]:edits.append((i,t[:z-1]+digit+t[z:],'output'));break
 for i,change,kind in edits:
  a0,b0=src['rows'][i]['start'],src['rows'][i]['end'];buf=b[:a0]+change.encode()+b[b0:];rows=[]
  for j,r in enumerate(src['rows']):
   s=len(buf)-len(b);off=r['start']+(s if j>i else 0);end=r['end']+(s if j>=i else 0);rows.extend(extract(buf[off:end].decode(),k)[0])
  base=disagree(v,rows);diff=disagree(rows,v);assert (diff!=base)==(kind=='edge'),(k,i,diff,lost)
  if kind=='output':assert rows==v
  counter[kind]+=1
  # Test what changed, even if the all-or-nothing check is already false.
  if kind=='edge':
   pt=next(x for x in sorted(set(base)|set(diff))if base.get(x,1)!=diff.get(x,1));a=diff.get(pt,1)
   checks.append(f'example : count {render(rows)} {pt-1} = {a} := by decide')
  else:checks.append('example : check '+render(rows)+' = '+str(not lost).lower()+' := by decide')
 summary[k]=dict(file=src['file'],sha=H(b),rows=len(v),discrepancies=lost,edits=counter)
print(len(checks),[(k,v['edits'])for k,v in summary.items()],flush=True)
summary['batch']=run(S+'\n'+'\n'.join(checks)+'\n');tmp=g/'cuts62.new';tmp.write_text(json.dumps(summary,indent=1)+'\n');tmp.replace(g/'cuts62.json')
