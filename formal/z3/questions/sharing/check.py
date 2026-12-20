"""Compile mathematical obligations on successful synthetic cells. Do not credit as translations."""
import json,pathlib,subprocess,resource,time,re,os
from meet import prepare
P=pathlib.Path('sharing')
def show(x):return str(x).lower()
def side(t):return '⟨'+','.join(map(show,t))+'⟩'

def obligations():
 qs=json.loads((P/'unit.json').read_text());results=json.loads((P/'unit.out').read_text());rows=[];seen=set()
 for (tag,q,_,_),(name,d) in zip(qs[:33],results,strict=True):
  assert tag==name
  if d['status']=='unknown':continue
  bs=prepare(q);assert json.dumps(bs)==json.dumps([(a,b) for a,b,w in d['cert']]);more=False
  for a,b,w in d['cert']:
   e='none' if w is None else f'some {w}'
   ok=a[0]==b[0] and max(a[1],b[1])<=min(a[2],b[2]);more|=ok
   if (repr(a),repr(b)) in seen:continue
   seen.add((repr(a),repr(b)));rows.append((side(a),side(b),e))
  assert more==(d['status']!='not comparable')
 return rows

def compile(name,text,want):
 p=P/(name+'.lean');p.write_text(text)
 env={**os.environ,'LEAN_PATH':'.'};r=subprocess.run(['timeout','40',os.path.expanduser('~/.elan/bin/lean'),'-j1','-DwarningAsError=true',str(p)],env=env,capture_output=True)
 a=(r.stdout+r.stderr).decode();errs=a.count('error:');print(name,r.returncode,errs,len(a),a.count('any axioms'))
 if not want:
  assert r.returncode==0 and not re.search(r'sorry|axiom[^\n]*_unsafe',a);(P/(name+'.log')).write_text(a);return
 p.unlink();assert r.returncode==1 and errs==want and a.count('is false')>=want,a[-400:]
 (P/(name+'.log')).write_text(a)
if __name__=='__main__':
 prev=resource.getrusage(-1);t=time.process_time()
 raw=(P/'Bridge.lean').read_text().split('#print')[0]+'\nnamespace Shared\n';rows=obligations();print(len(rows),sum(e!='none' for a,b,e in rows))
 def render(rs):
  lines=[]
  for i,(a,b,e) in enumerate(rs):
   n=f'cell{i}'
   lines.append(f'theorem {n} : pick {a} {b} = {e} := by decide\n#print axioms {n}')
  return raw+'\n'.join(lines)+'\nend Shared\n'
 compile('Cells',render(rows),0)
 yes=next(t for t in rows if t[-1]!='none');no=next(t for t in rows if t[-1]=='none');a,b,e=yes
 corrupt=[(a,b,'none'),(*no[:2],e),(a,b,'some 2006'),(a,b.replace('⟨0,','⟨1,'),e),(a,b.replace(',21⟩',',18⟩'),e)]
 compile('BadCells',render(corrupt),len(corrupt))
 end=resource.getrusage(-1);print('cpu incl child',round(time.process_time()-t+end.ru_utime-prev.ru_utime+end.ru_stime-prev.ru_stime,6),'child rss',end.ru_maxrss)
