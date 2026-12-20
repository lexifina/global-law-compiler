"""External sources only. Run on lint; this run's registration is a proposal, never evidence."""
from origin import *
from collections import Counter
import json,copy,tempfile
EU=Path('/data/lint/corpora/european-union-law/decision')
CARDS=ROOT.parent.parent/'proofs/gate/cards'

def single(p):
 clean(p);need(p.is_file() and p.stat().st_nlink==1,'not regular unique file')

def evidence(p):
 single(p);need(any(p.is_relative_to(base) for base in (s.UK,EU,CFR,CARDS)),'checker or unknown source')

def exact(blob,original):
 check(blob,original)
 rows=list(map(json.loads,blob.splitlines()));who=Counter();seen=set()
 for r in rows:
  p=Path(r['path']);evidence(p);owner=r['issuer'];who[owner]+=1
  if owner=='proof-audit':
   num,panel,pin=r['ref'].split(':');need(int(num) in s.CURRENT and s.CURRENT[int(num)]==pin,'card pin')
   q=CARDS/(num+'.json');evidence(q);need(H(q.read_bytes())==pin,'outside version')
  else:
   roots={'UK-Lex':s.UK,'cfr':CFR,'CFR-Para':CFR,'CFR-Table':CFR}
   need(owner in roots and p.is_relative_to(roots[owner]),'issuer and collection')
  raw=p.read_bytes();need(H(raw)==r['file'],'source changed')
  offs=[]
  for atom in r['spans']:
   a,z=atom['start'],atom['end'];slice_=raw[a:z];offs.append((a,z))
   need(slice_==atom['bytes'].encode('ascii') and H(slice_)==atom['sha'] and H(raw[max(0,a-32):z+32])==atom['near'],'binding')
  key=(r['file'],tuple(offs));need(key not in seen,'duplicate slice');seen.add(key)
 print('outside evidence',len(rows),'selections;',dict(who))
 return rows

def replay():
 need(Path.cwd()==ROOT/'strict','directory')
 for p in [ROOT/'src/panel.json',ROOT/'bound/data.jsonl',ROOT/'strict/supplement.jsonl']:single(p)
 for num in s.CURRENT:evidence(CARDS/(str(num)+'.json'))
 os.chdir('../bound')
 try:before=s.emit([*s.held(),*s.traffic()])
 finally:os.chdir('../strict')
 after=s.emit([*paragraphs(),*bands()]);old=Path('../bound/data.jsonl').read_bytes();new=Path('supplement.jsonl').read_bytes()
 need(old==before and new==after,'outside replay failed');fixed=before+after;rows=exact(old+new,fixed)
 return rows,fixed

def refuse(f,tag,why):
 try:f()
 except ValueError as e:need(str(e)==why,'wrong refusal '+str(e));print('refusal',tag,why)
 else:raise ValueError('accepted '+tag)

def challenges(rows,fixed):
 # Even a new, rehashed proposal and matching self-declared manifest do not change an external replay.
 for tag,edit in [('self',{'issuer':'lawspec'}),('borrowed',{'issuer':'proof-audit'}),('rewrite',{'label':'90.6'}),('claim',{'vote':True}),('source',{'path':str(ROOT/'strict/registry.py')}),('literal',{})]:
  other=copy.deepcopy(rows[233]);other.update(edit)
  if tag=='literal':
   a=other['spans'][0];a['bytes']='(4)';a['sha']=H(b'(4)')
  forged=rows[:233]+[other]+rows[234:];p=s.emit(forged)
  need(p!=fixed,'test setup');refuse(lambda:exact(p,fixed),tag,'not an outside replay')
 with tempfile.TemporaryDirectory(dir=Path.cwd()) as t:
  p=Path(t)/'data';p.write_bytes(b'(1)')
  refuse(lambda:evidence(p),'self file','checker or unknown source')
  q=Path(t)/'q';q.symlink_to(rows[233]['path']);refuse(lambda:evidence(q),'aliased outside file','path');q.unlink()
  os.link(p,q);refuse(lambda:evidence(q),'hard-linked file','not regular unique file')
  q.unlink();(Path(t)/'SEALED.md').touch();refuse(lambda:evidence(p),'marker','path')

if __name__=='__main__':
 rows,fixed=replay();challenges(rows,fixed)
 need(len(rows)==881,'count');print('source replay OK',H(fixed))
