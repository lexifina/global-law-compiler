from pathlib import Path as P
import re,subprocess as u,os,json,hashlib,gzip
r=P('proofs/register');p=P('compose/Compose.lean');s=p.read_text();h=hashlib.sha256(s.encode()).hexdigest();l=r/'TryCompose.lean';end='end Compose';assert s.strip().endswith(end)
ns=re.findall('^theorem (\\S+)',s,re.M)
tests=[('base','',''),('negateScale','c * eval ρ x','(-c) * eval ρ x'),('dropStrict','.cmp (.add a (.lit 1)) b','.cmp a b'),('grantAvailable','| .may => r.live','| .may => .always'),('unknownAlways','| .unknown k => .hole k','| .unknown _ => .tru'),('wrongClash','decide (n > m)','decide (n ≥ m)'),('cutLoss','s then .ceil k n else .floor k (n+1)','s then .ceil k n else .floor k n'),('strictVote','| .lt a b => a.eval ρ < b.eval ρ','| .lt a b => a.eval ρ ≤ b.eval ρ')]
for k in ['hk','hd','hb']:
 m=re.search(r'^    \('+k+r' : .*?\)(?=\s*[:\n])',s[s.index('theorem slice'):],re.M);tests.append(('remove'+k,m[0],''))
tests.append(('wrongWeight','t.lin (k*c)','t.lin (k+c)'))
tests.append(('bothFlip','c * eval ρ x','(-c) * eval ρ x'))
summary=[]
with gzip.open(r/'cone.log.gz','wt')as logs:
 for tag,a,b in tests:
  assert not a or s.count(a)==1,(tag,a)
  src=end.join(s.replace(a,b,1).rsplit(end,1)[:-1]) + ('\n'.join('#print axioms '+n for n in ns)+'\n'+end);l.write_text(src)
  if tag=='bothFlip':l.write_text(src.replace('t.lin (k*c)','t.lin (k*(-c))'))
  z=u.run([os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1',str(l)],capture_output=True,text=True,timeout=110);log=z.stdout+z.stderr;print(tag,log,file=logs)
  summary.append(dict(sha=h,tag=tag,rc=z.returncode,axioms=log.count('axioms'),err=[k[:150] for k in log.splitlines()if 'error:'in k][:4]));print(tag,z.returncode,summary[-1]['err'][:1],flush=True)
  (r/'cone.json').write_text(json.dumps(summary))
l.unlink()
