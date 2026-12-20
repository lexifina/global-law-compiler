"""Replay the producer decision, not the standard or Lean. Run without -O."""
from pathlib import Path as P
from collections import Counter,defaultdict
import json,hashlib,sys
if not __debug__: raise RuntimeError('require assertions')
def digest(b): return hashlib.sha256(b).hexdigest()
def sha(p): return digest(P(p).read_bytes())
def norm(s): return ' '.join(s.split())
prev=P('../premise-v1'); route=P('../route-v1'); src=route/'src'
parent=prev/'manifest.jsonl'
assert sha(parent)=='8b3defb53ddb823bcebf759ddf570f2d88f45f7f24ccda97a9ee3b8c81955c8b'
assert sha(prev/'SHA256SUMS')=='f1d9387681abf61ed98afcf166c46b440c071f71c5371c36026f0a41eb6d20f5'
assert sha(route/'manifest.jsonl')=='0a87d62817adf54c1728237257517689f27d0bf85b54768c01d0683fd00ce50e'
assert sha('../manifest.jsonl')=='4b5a97db71ba00866b207339dfc831b8dbae2ecc044a28e91850394d6ff65b7b'
for path,root in [('inputs.sha',route),('build.sha',P('.'))]:
 for line in P(path).read_text().splitlines():
  h,name=line.split(); assert sha(root/name)==h
rows=parent.read_bytes().splitlines(keepends=True)
items=[json.loads(x) for x in rows]
ids=[x['original_id'] for x in items]; names=[x['registered_name'] for x in items]
assert ids==(route/'queue.txt').read_text().splitlines()
order=[s.split()[2] for s in (src/'Audit.lean').read_text().splitlines() if s.startswith('#print axioms ')][:100]
assert set(order)==set(names) and len(set(names))==len(set(ids))==len(items)==len(order)==100
assert P('Checks.lean').read_text()==P('Checks.in').read_text()+'\n#transfers '+','.join(order)+'\n'
mods=(route/'result/modules').read_text().splitlines()+['Checks']
assert len(set(mods))==41 and Counter(P('out/kernel').read_text().splitlines())==Counter('replaying '+x for x in mods)
reg=P('../../../../register/r37.json'); assert sha(reg)=='0184d7b90da58c1b9ad65446e42b1ebaabfa89353d52a4cfc0688b14fcf40af4'
wanted=set(ids); selected=[x for x in json.loads(reg.read_bytes()) if x['id'] in wanted]
R={x['id']:x for x in selected}; assert len(selected)==len(R)==100
pairs={}; chunks={}; families=Counter()
for i,n in zip(ids,names):
 r=R[i]; assert i==r['path']+':'+r['name'] and (n==r['name'] or n.endswith('.'+r['name']))
 f=src/P(r['path']).name; assert sha(f)==r['sha']; families[f.stem]+=1
 assert '\n'.join(f.read_text().splitlines()[r['line']-1:]).startswith(r['chunk'])
 s,v=r['statement'],r['proof']; assert s.strip() and v.strip()
 assert norm(r['chunk'])==norm('theorem '+r['name']+' '+s+' := '+v),n
 chunks[n]=(r['name'],norm(r['chunk']))
 pairs[n]=s,v
assert families==dict(GeneralTheorems=80,CertificateTheorems=8,PrintTests=4,ClaimTheorems=4,DispatchTheorems=4)
base={}; cross={}; free=defaultdict(list); label={}
for line in P('out/transfer').read_text().splitlines():
 kind,n,*args=line.split(); assert n in names
 if kind=='base':
  assert n not in base and args[:3]==['reject']*3 and len(args)==6
  assert set(args[3:5])<={'true','false'}; base[n]=args[3:]
 elif kind=='cross':
  assert n not in cross and len(args)==1
  bits=args[0]; assert len(bits)==100 and set(bits)<={'+','-'} and bits[order.index(n)]=='+'
  cross[n]=[m for m,code in zip(order,bits) if code=='+' and m!=n]
 elif kind=='logical':
  k,result=args; free[n].append([k,result])
 elif kind=='label':
  assert not label; label[n]=args
 else: raise ValueError(line)
assert list(base)==list(cross)==order
assert label=={'Juris.missing_fact':['accept']}
assert {n:ms for n,ms in cross.items() if ms}=={'Fixture.swapped':['Fixture.incomplete'],'Fixture.incomplete':['Fixture.swapped']}
assert Counter(tuple(a) for a in base.values())=={('false','false','accept'):20,('false','true','proof'):5,('true','true','proof'):68,('true','false','reject'):2,('true','true','reject'):4,('true','true','accept'):1}
assert base['Juris.missing_fact']==['true','true','accept']
assert Counter(r for xs in free.values() for _,r in xs)==dict(domain=2,proof=84,reject=16)
assert all(free[n][-1][1] in ('proof','reject') for n in names)
page=P('out/page'); assert sha(page)==sha('../evidence/challenges/page.log')=='8f3c1564f55361083fc2b7ceb40f948d483f95ba68fe38ebfb476f4da95dea74'
U='?unbound print order or edition'; S='?separate reading required'
pages=json.loads(page.read_bytes()); assert pages==['8',U,U,S,'6','10',S,'5','8',U,U,U,'?x','!y']
a,b,c,d,e=P('out/samples').read_text().splitlines()
flags=json.loads(a); sent=b.strip('[]').split(', '); cleared=json.loads(c); changed=d.strip('[]').split(', '); edits=json.loads(e)
assert flags==[False,True]*4 and sent==['some false','some true','none']*4
assert cleared==[U,S] and changed==['none','none','some true','none'] and edits==['5','8','8','8']
extras={}
for j,(family,tag,swap) in enumerate(zip(['Numbering','Bounds','Calendar','Week'],['seq','band','cal','week'],['cal','week','seq','band'])):
 flag=dict(clean=flags[2*j],edited=flags[2*j+1]); tbl=dict(clean=sent[3*j],edited=sent[3*j+1],empty=sent[3*j+2],mode=tag,alternate=swap,alternate_result=changed[j])
 extras[family+'.correct']=dict(flag=flag,via_dispatch=tbl); extras[family+'.sent']=dict(dispatch=tbl,underlying_flag=flag)
for j,suffix in enumerate(['printed','swapped','incomplete','proposed']):
 extras['Fixture.'+suffix]=dict(clean=pages[j],empty_steps=cleared[int(j==3)],edit=['exchange bodies','restore order','restore last step','use printed reading'][j],edited=edits[j],same_status_as=[k+1 for k,v in enumerate(pages[:4]) if v==pages[j] and k!=j])
result=[]; counts=Counter(); table=[]
for r,line,i,n in zip(items,rows,ids,names):
 assert r['action']=='retain_prior_retirement' and r['new_id'] is None and not r['candidate_score']
 assert set(r['challenge_notes'])=={f'L{k:03}' for k in range(1,20)} and len(r['angles'])==5
 before,after=[r['scores_on_original'][k] for k in ('before','after')]
 assert before==after and before['id']==i and before['q']==0 and not before['excellent'] and before['version']=='v3'
 s,v=pairs[n]; others=[m for m in names if m!=n]
 def source_match(stmt,proof):
  return norm('theorem '+chunks[n][0]+' '+stmt+' := '+proof)==chunks[n][1]
 assert source_match(s,v)
 pair=[m for m in others if source_match(*pairs[m])]
 pv=[m for m in others if source_match(s,pairs[m][1])]
 ps=[m for m in others if source_match(pairs[m][0],v)]
 es=source_match('',v); ev=source_match(s,'')
 raw=[m for m in others if pairs[m][1]==v]
 assert set(raw)<=set(pv)
 assert not pair and not ps and not es and not ev
 counts.update(proof_normalized=len(pv),proof_equal=len(raw),accepted=len(cross[n]),pair=len(others),fields=2)
 dt,dv,code=base[n]; lit=dict(type_changed=dt=='true',term_changed=dv=='true',outcome=code)
 kern=dict(clean='accept',replace_claim={'Not':'reject','True':'reject','False':'reject'},other_proofs=99,accepted_others=cross[n],rejected_others=99-len(cross[n]),erase_literals=lit,free_constant=free[n],arbitrary_bool_label=label.get(n))
 ident=dict(others=99,equal_pairs=pair,same_statement=ps,same_proof=raw,same_proof_normalized=pv,erase_statement_equal=es,erase_proof_equal=ev,source_sha=R[i]['sha'],source_line=R[i]['line'])
 assert (r['class_of_use']!='copy')==(n in extras)
 r['coverage_v1']=dict(status='complete',premise_v1_row_sha256=digest(line),register=ident,kernel=kern,plain=extras.get(n))
 result.append(json.dumps(r,sort_keys=True,ensure_ascii=False))
 typ='claim' if dt=='true' else 'proof only' if dv=='true' else 'unchanged'
 table.append(f"| `{i}` | complete | {r['class_of_use']} | {len(r['census']['keys'])} | {len(pv)} | {', '.join(cross[n]) or '—'} | {typ}: {code} | {free[n][-1][0]}: {free[n][-1][1]} |")
assert counts==dict(proof_normalized=22,proof_equal=18,accepted=2,pair=9900,fields=200)
assert sum(len(r['census']['keys']) for r in items)==46
if sys.argv[1:]==['--table']:
 print('| Original ID | Status | Reason class | Deleted premises | Other normalized proof matches | Other transferable proofs | Literal erase | Constant freed (last trial) |')
 print('|---|---|---|---:|---:|---|---|---|')
 print(*table,sep='\n')
elif not sys.argv[1:]: print(*result,sep='\n')
else: raise SystemExit('usage: verify.py [--table]')
