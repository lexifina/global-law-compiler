from inputs import *
from branches import branches
import replay
from ties import ties
from release import release
from review import job,review
from first_cells1 import plan
import first_profile1 as fp
assert __debug__ and home.name=='z3-first-mixed-unk-716b5a1b6d7d'
J=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))
def source(k,r,e,f):
 s=r['statement'].encode();b=(R.parent/e['file']).read_bytes();start=sum(map(len,b.splitlines(True)[:e['line']-1]));end=start+len(s)
 assert all(e[key]==f[key]for key in ('line','sha','label','file'))
 assert H(b)==e['sha'] and H(s)==f['formula_sha'] and b[start:end]==s and b[end:].startswith(b'\n(check-sat)')
 decl=dr.HEAD[e['file']]['decl'];assert decl.encode()in b[:start]
 return dict(id=k,kind=f['type'],file=e['file'],line=e['line'],file_sha=e['sha'],span=[start,end],formula_sha=H(s),smt=s.decode(),header=decl,stem=f['stem'],deck=f['deck'])

def terms(r):
 t,D=ex.language(r);return ([t] if '(exists ' in r['statement'] else dr.parts(t)),{n:D[n] for n in sorted(dr.free(t))}

def pair(k,s,A,D):
 n=s['stem'];dest=k[-1];idx={'Z15':1,'Z24':2,'Z35':1,'Z44':1,'Z56':5,'Z65':4,'Z74':3,'Z75':1,'Z84':3}.get(n+dest)
 if s['kind']!='twin or variant':assert idx==None;return None
 key=f'first:{n}:{n}:{idx}';B,E=terms(rows[key]);assert E==D
 x=profile_status(B,D);y=profile_status(A,D);w=fp.diff(B,A,D);assert w
 return dict(base=key,flip=x!=y,base_sat=x,variant_sat=y,witness=w,
    qualification={'Z35':'also fixes m; both SAT','Z84':'also fixes c','Z24':'repeats Z2:1'}.get(n+dest,'producer comparison only'))

def profile_status(A,D):return (1<<len(A))-1 in fp.profile(A,D)[0]
def cert(k,s,r,e,q,c,prev,controls,typed):
 A,D=terms(r);a=fp.inspect(A,D,e);z=e['double'][0];atoms=list(map(repr,A));assert len(e['double'])==1
 assert e['r']==e['output'] and q['query']==[e['r']] and dr.replay6(r)==c
 assert r['codes'].split()==q['original'] and q['version']=='v3' and q['q']==0 and not q['excellent'] and q['diagnostic']=='plain'
 if k in prev:
  v=prev[k];assert v['cores']==a['cores'] and atoms==v['atoms']
  assert sorted(x['delete']for x in v['corrections'])==sorted(x['delete']for x in a['corrections'])
 cached=dict(box=e['box'],goal=e['goal'],status=e['r'],core=e['core'],facts=e['facts'],drops=e['drops'],tied=e['erased'],split=z['erased'][0],slots=z['slots'],slot_core=z['core'],slot_drop=z['drop'])
 u=fp.attack(A,D);wins=release(A,D,z)
 assert (not wins)==(e['r']=='sat'or k=='first:Z6:Z6:3')
 return dict(id=k,atoms=atoms,sorts=D,analysis=a,unit=u,positive_releases=wins,tie_test=ties(A,D,cached,wins),control=controls.get(k),cached=cached,
    contrast=pair(k,s,A,D),same_typed_assertion=[i for i in typed[repr((A,D))] if i!=k],
    direct6=c['cert'],matched_explain37=k in prev,erasure_disagrees=cached['tied']!=cached['split'])

def generate():
 scores=select(map(json.loads,subprocess.check_output([sys.executable,'-B',R/'standard/lookup.py'],input=Path('ids').read_bytes()).splitlines()))
 F=select(json.loads((rep/'first7.json').read_text())['rows']);cache=select(map(json.loads,gzip.open(rep/'direct6.gz')))
 prev={k:v for k,v in json.loads((rep/'explain37.json').read_text()).items() if k in ids};assert len(prev)==2
 typed=collections.defaultdict(list)
 for k in ids:typed[repr(terms(rows[k]))].append(k)
 stream,index=plan();assert stream==Path('cells.smt2').read_bytes()
 assert Path('cells.out').read_bytes()==''.join(x['expect']+'\n' for x in index).encode()
 decks,controls=branches(rows,F);S=[];P=[];M=[]
 for k in ids:
  try:
   r=rows[k];q=scores[k];e=json.loads(r['evidence']);s=source(k,r,e,F[k]);S.append(s)
   p=cert(k,s,r,e,q,cache[k],prev,controls,typed);P.append(p);M.append(review(k,s,q,p))
  except Exception:print('failure:',k,file=sys.stderr);raise
 forms={s["id"]:replay.read(s["smt"])for s in S}
 for p in P:replay.check(forms,p)
 def count(f):return sum(f(x) for x in P)
 summary=dict(group=home.name,run=job,score_source='standard/lookup.py, no new admission',retired=len(M),
    usages=collections.Counter(s['kind'] for s in S),calibration=[x['expect']for x in index],profiles=len(P),
    plain_layers=dict(controls=len(controls),unsigned_bases=len(decks),vectors=sum(len(x['rule']['all_vectors'])for x in decks.values()),
      missed=sum(len(x['unprobed_vectors']) for x in decks.values()),typed_trees=len(typed),mod=count(lambda p:'mod'in str(p['atoms'])),
      order=count(lambda p:'old'in str(p['atoms']) and any('old' in t and 'new'in t for t in p['atoms'])),real=count(lambda p:'Real'in p['sorts'].values())),
    statuses=collections.Counter(p['cached']['status']for p in P),clause_deletions=count(lambda p:len(p['atoms'])),
    cores=count(lambda p:len(p['analysis']['cores'])),corrections_unsat=count(lambda p:len(p['analysis']['corrections']) if p['analysis']['cores'] else 0),
    negation_detected=count(lambda p:sum(x['negation_killed_at']!=None for x in p['analysis']['edits'])),
    adds_inputs=count(lambda p:sum(x['drop_adds']!=None for x in p['analysis']['edits'])),
    unit_separations=count(lambda p:p['unit']['separation']!=None),unit_status_changes=count(lambda p:p['unit']['sat_before']!=p['unit']['sat_after']),
    variants=count(lambda p:p['contrast']!=None),variant_flips=count(lambda p:bool(p['contrast'] and p['contrast']['flip'])),
    rank_visits=count(lambda p:p['tie_test']['ranks'] if p['tie_test'] else 0),tied_vs_split=count(lambda p:p['erasure_disagrees']),occurrences=count(lambda p:len(p['cached']['slots'])),
    release_inputs=count(lambda p:len(p['positive_releases'])),cache=fp._profile.cache_info()._asdict())
 tables={'sources.jsonl':S,'evidence.jsonl':P,'manifest.jsonl':M,'decks.json':[decks],'lemmas.jsonl':index,'summary.json':[summary]}
 print(J(summary),flush=True)
 return {k:''.join(J(x)+'\n'for x in v).encode()for k,v in tables.items()}

def own():
 lock=home.parents[1]/'LOCKS'/(home.name+'.lock')
 assert lock.read_text().strip()==job+' 2026-12-17T09:00:49Z'
 assert H(Path('ids').read_bytes())=='716b5a1b6d7d2eb8f2d5608bf89385f23cfc172bbfa9e0699f171650951e3ecc'

def main():
 mode,=sys.argv[1:];assert mode in ['check','test','publish'];data=generate()
 if mode=='test':return
 if mode=='check':
  for k,v in data.items():assert Path(k).read_bytes()==v,k
  print('byte replay OK:',len(data));return
 own(); files=['ids','inputs.py','release.py','branches.py','review.py','build.py','calibration.py','cells.smt2','cells.out','replay.py','ties.py','reject.py','check.sh','README.md','../tools/first_profile1.py','../tools/first_cells1.py']
 files.extend('../../../repair/'+p for p in ['direct6.py','explain37.py','declarations6.json','plain.py','tiers.py','receipts.py','groups16.py'])
 assert all(not Path(k).exists()for k in [*data,'SHA256SUMS'])
 pins={f:H(Path(f).read_bytes())for f in files};pins.update({k:H(v)for k,v in data.items()})
 manifest=data.pop('manifest.jsonl');data['SHA256SUMS']=''.join(f'{v}  {k}\n'for k,v in pins.items()).encode()
 for k,v in data.items():
  with Path(k).open('xb')as file:file.write(v)
 own();assert all(H(Path(k).read_bytes())==v for k,v in pins.items()if k!='manifest.jsonl')
 staged=Path('.manifest.'+job)
 with staged.open('xb')as file:file.write(manifest)
 own();os.link(staged,'manifest.jsonl');staged.unlink()
if __name__=='__main__':main()
