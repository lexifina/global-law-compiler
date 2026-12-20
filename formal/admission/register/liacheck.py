from pathlib import Path as P
import re,subprocess,hashlib,gzip,json,time
r=P('proofs/register');d=P('compose');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert [h(x)for x in (d/'Compose.lean',d/'Lia.leanpart',d/'review6/fm.json')]==['a6b7962562972dece94839ade25ed1b6cbd70f88fbaac8e17068db9b226f79d3','c8b4b119f6db0e7946a344e0475b929c488f601fd08f83f239d41ab5d58ad8bf','d33c53b9bdfeb2b0d2795a0f32b496eb1fd2c6d2c5158cc11bcf9d73efc7c66a']
raw=(d/'Compose.lean').read_text();t=(d/'Lia.leanpart').read_text();probe=(r/'LiaProbe.txt').read_text();F=r/'LP.lean';lean=P.home()/'.elan/bin/lean';data=[]
with gzip.open(r/'lia.log.gz','wt') as o:
 def test(name,s,ok=False):
  F.write_text(s);st=time.time();p=subprocess.run([lean,'+leanprover/lean4:v4.35.0','-j1',str(F)],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=112)
  print(name,p.returncode,round(time.time()-st,2),file=o);o.write(p.stdout);o.flush();errs=re.findall(r'LP.lean:(\d+):\d+: error: ([^\n]+)',p.stdout);print(name,p.returncode,errs[:1],flush=True)
  flag=p.returncode==0;assert flag==ok and (ok or errs) and (not ok or 'sorry' not in p.stdout) and not re.search('timeout|low on memory',p.stdout),(name,p.stdout[:300]);data.append(dict(name=name,accepted=flag,sha=h(F),errors=errs))
 # The maximum over a full week is lag+3. This projection to the worst admissible delay
 # is exact for existential timing here, not for a fixed weekday. Read words directly.
 x=json.loads((d/'review6/fm.json').read_bytes())['pp'];assert 'first Tuesday following' in x[1]['text']
 def take(i,s,pat,j=0):
  m=list(re.finditer(pat,s))[j];return m.start(1),m.end(1),int(m[1])
 after=r'occur (\d+) days after receipt';before=r'[Nn]ot less than (\d+) days\s+prior';edits=[];lines='\nnamespace Compose.Lia\n'
 for i,ns in [(1,[1,42,44,45,47,49,54,55,56,57,58,59,60,999]),(19,[1,49,50,51,52,53,54,55,56,57,61,999])]:
  z=x[i]['text'];a,b,n=take(i,z,after if i==1 else before);assert n==(50 if i==1 else 60)
  for m in ns:
   p=[f['text'] for f in x];p[i]=z[:a]+str(m)+z[b:];lag=take(1,p[1],after)[2];lead=take(19,p[19],before)[2]
   # Python independent calendar, not +3 shortcut
   from datetime import date,timedelta
   cut=[]
   for day in range(1,8):
    start=date(2024,1,day);D=start+timedelta(days=lag)
    if D.weekday()>=5:
     while D.weekday()!=1:D+=timedelta(days=1)
    cut.append((D-start).days-lead)
   result=max(cut)<0;edits.append([i,len(z[:a].encode()),n,m,lag,lead,result]);lines+=f'example : verify (visit {lag} {lead}) [unitH] = {str(result).lower()} := by decide\n'
   if result:lines+=f'example (a : Env) : ¬(visit {lag} {lead}).holds a c0 := certificate _ [unitH] (by decide) a _\n'
   else:lines+=f'example : (visit {lag} {lead}).holds (days 0 {max(cut)+lead}) c0 := by simp [visit,rule,Guard.holds,post,due,latest,days,Term.eval]\n'
 lines+='end Compose.Lia\n';print('edits',len(edits),'flip',sum(not a[-1]for a in edits),flush=True)
 test('base, witnesses, hypothesis drops, bad hints and text-edit arithmetic',raw+t+probe+lines,True)
 for a,b in [('if i == j','if i != j'),('k*x+y','k*x-y'),('x ++ y','x'),('(.lit 1)','(.lit 2)'),('y.lin (-m)','y.lin (m)'),('0 < v','0 ≤ v'),('dead r h &&','dead r h ||'),('true g.compile','false g.compile')]:
  assert t.count(a)==1;test(a+' to '+b,raw+t.replace(a,b))
 for name,ty in dict(peel='Nat → Sum → Int × Sum', reduce='Nat → Sum → Option Int',trueRow='Env → Row → Prop',possible='Env → Cases → Prop',join='Cases → Cases → Cases',unfoldRows='Bool → Formula → Cases',combine='Branch → Hint → Sum',dead='Branch → Hint → Bool',accepts='Cases → List Hint → Bool',verify='Guard → List Hint → Bool').items():
  a=t.index('def '+name+' ');b=re.search(r'^(?:theorem|def|abbrev) ',t[a+1:],re.M).start()+a+1
  w=re.sub(r'\b'+name+r'\b','impl'+name,t[a:b]);u=t[:a]+w+'opaque '+name+' : '+ty+' := impl'+name+'\n'+t[b:];test('hide '+name,raw+u)
 both=raw.replace('ρ.bit k = true','ρ.bit k = false').replace('yes k => a.bit k = true','yes k => a.bit k = false').replace('no k => a.bit k = false','no k => a.bit k = true')
 test('shared inversion; no external case',both+t,True)
 test('shared inversion; held interface',both+t+probe)
 F.unlink()
(r/'liacheck.json').write_text(json.dumps(dict(tests=data,edits=edits,probe=h(r/'LiaProbe.txt'),source=h(d/'review6/fm.json'),lean=h(d/'Compose.lean'),part=h(d/'Lia.leanpart')),indent=1))
