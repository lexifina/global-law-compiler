from pathlib import Path as P
import hashlib,runpy,sys,traceback
r=P('proofs/register');s=r/'series.sha';f=P('compose');wide=f/'wide';h=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
for p in [f/'v2'/i for i in ['vote.proof.gz','replay.proof.gz']]+sorted(wide.rglob('*.proof.gz')):
 if p.parent.name!='replay' and not p.with_suffix('').with_suffix('.stats').exists() or p.stat().st_size<=35:continue
 item=h(p)+'  '+str(p)+'\n'
 if s.exists() and item in s.read_text():continue
 id=('compose2'if p.parent.name=='v2'else 'wide-'+('rep-'if p.parent.name=='replay' else ''))+p.name.split('.')[0];print(id,flush=True)
 if (r/(id+'.gz')).exists():print('REVISED',id);continue
 try:
  sys.argv=[str(r/'against.py'),id,str(p)];runpy.run_path(sys.argv[0]);assert item.startswith(h(p))
  with s.open('a')as q:q.write(item)
 except Exception:traceback.print_exc()
