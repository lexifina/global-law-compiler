"""Verify overlay v1 directly against frozen register plus original bytes. Run held, A-practice, A-final, B-practice, B-final separately. No labels, output of passages or comparison between panels."""
import sys,gzip,hashlib,json,collections
from pathlib import Path as P
import pyarrow as pa,pyarrow.parquet as pq
pa.set_io_thread_count(1);pa.set_cpu_count(1)
if not __debug__:raise RuntimeError()
mode=sys.argv[1]; held=mode=='held';assert held or mode in ('A-practice','A-final','B-practice','B-final')
b=P('proofs/register');p=P('proofs/repair');m=p/'address.sha';H=lambda s:hashlib.sha256(s).hexdigest();assert H(m.read_bytes())=='314b6139cedce7d290adfdc88aa8cbfe04ae84e3137ea57995b276ef277a3b66'
manifest={v:k for k,v in map(str.split,m.read_text().splitlines())};z='held.gz'if held else f'panel-{mode}.gz'
for name in (z,'overlay.json'):assert H((p/name).read_bytes())==manifest[name]
assert H((b/'audit.parquet').read_bytes())==manifest['base.parquet']; rows={x['id']:x for x in pq.read_table(b/'audit.parquet',use_threads=False).to_pylist()if x['kind']=='Z3' and 'L018'in x['codes']}
O={d['id']:d for d in json.loads((p/'overlay.json').read_bytes())if d['evidence'][0]==z};c=collections.Counter();dirs=P('/data/lint');fn=None
if not held:
 a,s=mode.split('-');D=P('kit/cases');M=(D/'SHA256SUMS').read_bytes();assert H(M)=='fa50f3d21f99f59513b8a4cb603cb98093a94e87e21f6078aa09ac6b2d127560';pins={v:k for k,v in map(str.split,M.decode().splitlines())}
for n,t in enumerate(map(json.loads,gzip.open(p/z)),1):
 i=t['id']
 if i not in O:continue
 x=rows[i];r=json.loads(x['evidence'])['record'];assert i=='kit:'+r['receipt'];q=r['question'];assert O.pop(i)['reason'].startswith(t['kind']+' row '+str(n)+':');c['rows']+=1
 refs=[q['doc']]+([q['second']]if q['second']else[])
 if not held:
  f=t['path'];assert f.endswith(f'/{s}-{a}.parquet')and '..'not in f and (D/f).resolve().is_relative_to(D.resolve())
  if fn!=f:
   fn=f;assert H((D/f).read_bytes())==pins[f];tb=pq.read_table(D/f,columns=['doc','text','second','second_text','wave'],use_threads=False).to_pylist();pairs={v['doc']['file']:v for v in tb};assert len(tb)==len(pairs)
  pair=pairs[refs[0]['file']];assert t['sha']==pins[f]and pair['wave']==t['wave']
 for j,(u,d)in enumerate(zip(refs,t['refs'],strict=True)):
  f=u['file'];lo=u['start'];hi=u['end'];assert(d['file'],d['start'],d['end'],d['sha'])==(f,lo,hi,u['sha']);c['slices']+=1
  if held:
   loc=dirs/f;assert loc.resolve()==loc and loc.is_relative_to(dirs)and 'corpora'in loc.parts and not any((l/'SEALED.md').exists()for l in loc.parents)
   if fn!=f:fn=f;data=loc.read_bytes();digest=H(data)
  else:
   key,v=('doc','text')if j==0 else('second','second_text');data=pair[v].encode();digest=H(data);assert pair[key]['file']==f and pair[key]['start']<=lo<hi<=pair[key]['end']
  assert 0<=lo<hi<=d['size']==len(data)and digest==d['sha']and H(data[lo:hi])==d['span'];data[lo:hi].decode()
assert not O;print(mode,c)
