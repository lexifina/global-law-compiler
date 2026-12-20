from pathlib import Path as P
import json,subprocess as sp,os,re,sys,time,hashlib,collections,gzip
r=P('proofs/register');H=lambda t:hashlib.sha256(t.encode()).hexdigest();R=lambda x:(r/x).read_text();A={z['id']:z for f in ['second','relay']for z in map(json.loads,R(f+'.jsonl').splitlines()) if z['hyp']};L=json.loads(R('lean.json'));C=json.loads(R('counter.json'));F={x['path']:x['sha']for x in L}
for f,h in F.items():assert hashlib.sha256(P(f).read_bytes()).hexdigest()==h,f
G={};out={};s='import Lean\nimport Std\n'+R('Drop.txt')+'\n';assert len(A)==59
for k,z in A.items():
 f,n=k.split(':');p='J' if f.startswith('formal/Juris/') else f;G.setdefault(p,[]).extend([(k,n,i) for i in z['hyp']]); out[k]={}
def add(t):return re.sub('^import .*','',t,flags=re.M)+'\n'
def cut(name,start):
 t=R(name+'.lean');return t[t.index(start):]
files=['formal/Juris/'+a+'.lean'for a in 'Reading Intervals Parts Literal Finite Checks Table Walk Diff Certificate Paths'.split()];assert set(files)==set(f for f in F if f.startswith('formal/Juris/'))
for f in files:s+=add(P(f).read_text())
for j,(p,occ) in enumerate(G.items()):
 groups={C[n+'.'+i][0] for _,n,i in occ if n+'.'+i in C}
 assert len(groups)==1,(p,groups)
 g=groups.pop();neg=R('Neg'+g+'.txt');w=''; start=s.count('\n')+1
 if g=='Witness':s+=add(R('Witness.lean').replace('yes : State','yes : Juris.State'))+'namespace Audit\n'
 else:
  raw=P(p).read_text();s+=f'namespace Mut{j}\n'
  if g=='CaseSign': raw=raw.split('theorem q_')[0];w=cut(g,'example := checked')
  if g=='CaseBulk':w=cut(g,'-- projections ID 20')
  if g=='CaseSeats':w=cut(g,'-- L2 excess');raw=raw.split('\nexample ')[0]
  if g=='CaseBirth':w=cut(g,'-- ID insured')
  if g=='CaseRelay':
   w=cut(g,'open Macro')
   y=cut('Simpler','private theorem listing').split('#print')[0]
   w+='\nnamespace Macro\nvariable {Country Chapter : Type} (roster : List Country) (S : Country → Country → Chapter → Prop) (t k : Nat)\n'+y+'\nexample : (dropOf exact_criterion nd) := @simpler_criterion\nend Macro\n'
  if g=='CaseKit':
   raw=raw.split('\nexample ')[0];names={n for k,n,i in occ}
   if not 'steady'in names:neg=neg[neg.index('example : ¬(dropOf boundaries'):];w+='example := boundaries 2009 7 (by decide) (by decide)\n'
   elif not 'boundaries'in names:neg=neg[:neg.index('example : ¬(dropOf boundaries')];w+='example := steady [⟨91,some 136⟩,⟨136,some 181⟩] 134 (by decide)\n'
   else:w=cut(g,'example := steady')+'\nexample : (dropOf overOthers h) := by\n  intro v t a; unfold majority; cases a <;> simp <;> omega\n'
  s+=add(raw)+w+'\n'
 s+='\n'+neg+'\n';end=s.count('\n');sl='\n'.join(s.splitlines()[start-1:end]);
 for k,n,i in occ:
  key=n+'.'+i;red=key in ('overOthers.h','exact_criterion.nd');dep=key=='checked.cert';q='checkedUnfold' if dep else n
  target=(''if red else '¬')+'(dropOf '+q+' '+i+')'; assert sl.count(target)==1,(p,key,target)
  out[k][i]=dict(line=start+sl[:sl.index(target)].count('\n'),outcome='expendable' if red else 'necessary after unfolding' if dep else 'necessary',block=[start,end],positive='jointly impossible by design' if n=='replay_spec' else 'projection only; see premise test block',source=F[k.split(':')[0]])
 s+=('' if g=='Witness' else f'end Mut{j}\n')
print(len(s),len(G),len(out),collections.Counter(t['outcome']for x in out.values()for t in x.values()),flush=True);p=r/'StrictDrop.lean';p.write_text(s);t=time.monotonic();a=sp.run(['timeout','250',os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1',str(p)],stdout=sp.PIPE,stderr=sp.STDOUT);l=a.stdout.decode();gzip.open(r/'StrictDrop.log.gz','wb').write(a.stdout);e=[x for x in l.splitlines() if 'error' in x or 'sorry'in x];z=dict(test='StrictDrop.lean',sha=H(s),log=H(l),seconds=round(time.monotonic()-t,4),rc=a.returncode,files=F,groups=len(G),predicates=len(out),results=dict(collections.Counter(t['outcome']for x in out.values()for t in x.values())),calibration='explicit proof arguments, not conditions inside definitions; witness exercises abstract arithmetic projections, not full text; replay_spec is a disjointness statement');print(z['seconds'],a.returncode,len(e),e[:10]);assert a.returncode==0 and not e
(r/'strictdrop.json').write_text(json.dumps(out,indent=1)+'\n');(r/'dropsummary.json').write_text(json.dumps(z,indent=1)+'\n')
