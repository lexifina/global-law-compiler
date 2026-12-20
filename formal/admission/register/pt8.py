'''Independent PT projection attacks. No producer-imported helpers. Recheck an unresolved joint projection via arithmetic consequence certificates.'''
import json,hashlib,gzip,collections as C,time,sys,os,cvc5,z3,re
from pathlib import Path as P
ROOT=P('proofs/register').resolve();os.chdir('compose');H=lambda b:hashlib.sha256(b).hexdigest()
def frozen(f,h):
 b=P(f).read_bytes();assert H(b)==h;return b
p=json.loads(frozen('p.test','b4fe201cc5de910fb9ed692f78812f4bd59c31f2a611a80142874e5e1bddbc71'));q=p['projection'];D=p['source'];lines=json.loads(frozen('review9/2024_11.json','ef31cc62bd395d23be779104f74e51002d7d2da8769cb4fe0f45edb378c66cc7'))['pp'];rows=p['rows'];sp=D['spans']
for u in sp.values():
 b=lines[u['pp']]['text'].encode();a=b[u['start']:u['end']];assert H(b)==u['text'] and a.decode()==u['words'] and H(a)==u['sha256']
trials=list(map(json.loads,gzip.decompress(frozen('profiles.jsonl.gz','01d74bf6fd342aa6af53a5e338797ad28e16de37e6df76846927758ec420ced5')).splitlines()));T=q['steps'];F=q['assertions'];header=q['header'];script=lambda ts:header+''.join('(assert '+x+')\n'for x in ts)
for k,u in T.items():assert H(script([F[t]for t in u['terms']]).encode())==u['sha256']
assert len(rows)==46 and sum(t[4]for t in rows)==144 and len(set(tuple(t[:4])for t in rows))==46
I=range(46);X=lambda i:'principal_'+str(i);Y=lambda i:'alternate_'+str(i);groups=C.defaultdict(list)
for i,t in enumerate(rows):groups[t[0],t[2]].append(i)
print('joint groups',[(k,sum(rows[i][4]for i in iv))for k,iv in groups.items()]);G=[];terms=[]
for k,iv in groups.items():
 w=sum(rows[i][4]for i in iv);assert w%2==0 and w>0;e='(+ 0 '+' '.join(map(X,iv))+')';G.append((w,e));terms.append(f'(= {e} {w//2})')
# Given half seats, if x_i > w_i / 2 then some x_j < w_j / 2. Thus w_i(x_j+1) <= w_i*w_j/2 < w_j*x_i violates ranking. All x_i = w_i /2, and conversely. No ties at boundary.
# Exact consequences for base and joint. Groups cover each cell once. Check by dual arithmetic over small abstract counts.
log=[]
def dual(tag,f,want,clock=4000):
 z=z3.SolverFor('QF_LIA');z.set(timeout=clock);z.from_string(f);a=str(z.check());sv=cvc5.Solver(cvc5.TermManager());sv.setOption('tlimit-per',str(clock));u=cvc5.InputParser(sv);u.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,f,'audit')
 while True:
  c=u.nextCommand()
  if c.isNull():break
  assert not c.invoke(sv,u.getSymbolManager()).startswith('(error')
 b=str(sv.checkSat());print(tag,a,b,want,flush=True);log.append([tag,H(f.encode()),a,b,want]);assert want in (a,b) and {a,b}<={want,'unknown'}
def lemma(key):
 g=C.Counter()
 for i,x in enumerate(rows):g[key(x)]+=x[4]
 assert all(not w%2 for w in g.values());ws=list(g.values());iv=list(range(len(ws)));a=['(set-logic QF_LIA)']+[f'(declare-const x{i} Int)'for i in iv]+['(assert (= 72 (+ '+' '.join(f'x{i}'for i in iv)+')))'];a.extend(f'(assert (>= (* {ws[i]} (+ x{j} 1)) (* {ws[j]} x{i})))'for i in iv for j in iv if i!=j);a.append('(assert (not (and '+' '.join(f'(= x{i} {ws[i]//2})'for i in iv)+')))');dual(str(ws),'\n'.join(a),'unsat')
for c in [lambda t:t[0],lambda t:t[2],lambda t:(t[0],t[2])]:lemma(c)
for k,t in T.items():dual(k,script([F[n]for n in t['terms']]),t['result'])
# joint ratio enforced by new subgroup constraints. Also implies region and field apportionments. Check UNSAT on reduced script with ratio, 9-islands, parity, cap and stock.
reduced=[F[n] for n in ['stock','everyLocal','equal','ratio','limit']]+terms;dual('joint-half',script(reduced),'unsat',10000)
# stronger per-author formula extension: source body from exact sister file to cross-check joint original hash via separate trusted driver. Optional.
V=C.Counter()
for v in trials:
 k=v['key'];z=v['projection'];u=z['steps']['positive'];w=z['values'];V[z['mode'],u['result']]+=1
 if z['mode']!='base':continue
 edits={}
 if k!='base':
  tag,word=k.split('=');s=next(v for n,v in sp.items()if n.endswith(':'+tag));b=lines[s['pp']]['text'].encode();b=(b[:s['start']]+word.encode()+b[s['end']:]).decode();value=({'quinto':5,'sexto':6,'sétimo':7,'oitavo':8,'nono':9,'vigésimo':20}[word]if tag=='frac'else int(word));assert word in b;edits[tag]=value
 assert w==dict(D['values'],**edits);a=72//w['frac'];assert 3<=a<=14
 # min four alternates so C=(28+a-4) upper bound on women, maximal proportion increases in a. achievers need no more than 10 alternates.
 bound=100*(28+a-4)>=w['min']*(72+a);sat=56*100<w['trigger']*144 or bound
 # a<4 and waiver would require separate check (none here).
 assert a>=4 or not sat;assert (u['result']=='sat')==sat and u['result']!='unknown',(k,w,a,u['result'])
 for m in ('z','c'):
  if not sat:continue
  y=u[m]['model'];assert len(y)==92;P0=y[:46];A=y[46:];assert all(0<=P0[i] and 0<=A[i] and P0[i]+A[i]<=rows[i][4]for i in I);assert sum(P0)==72 and sum(A)<=a
  for ax in (0,2):
   for x in set(t[ax]for t in rows):assert sum(2*P0[i]-rows[i][-1]for i in I if rows[i][ax]==x)==0
  cnt=lambda j,x:sum(P0[i]+A[i]for i in I if rows[i][j]==x)
  assert cnt(0,'Açores')==cnt(0,'Madeira') and all(cnt(1,t[1]) for t in rows) and (56*100<w['trigger']*144 or min(cnt(3,s)for s in 'FM')*100>=w['min']*sum(y))
print(V);(ROOT/'pt8.json').write_text(json.dumps(log))
