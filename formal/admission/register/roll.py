from pathlib import Path as P
import hashlib,json,re,collections
R=P('proofs/register'); h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def headers(t):
 s=t.replace(' := by',' := by');z=0
 for a in re.finditer(r'[⟨({\[⦃]|[⟩)}\]⦄]|:=',s):
  if a[0]==':=':
   if not z:return s[:a.start()].strip(),s[a.end():].strip()
  else:z+=1 if a[0]in '⟨({[⦃'else -1
 raise ValueError(t)
def fresh():
 g='formal/substance formal/sharing formal/ladder formal/roots formal/orders formal/stages formal/arrows formal/lawspec/src formal/lawspec/generated'.split();F=sorted(p for d in g for p in P(d).glob('*.lean'))+[P('formal-bulk/'+k+'/Replay.lean')for k in ('literal','extra')];return F
def extract(p):
 rows=[];s=p.read_text()
 for m in re.finditer(r'^( *)(?:(?:protected|private) )?(?:theorem|lemma) (\S+)([\s\S]*?)(?=^\1\S|^\S|\Z)',s,re.M):
  n=m[2];line=s.count('\n',0,m.start())+1;sha=h(p);st,pr=headers(m[3]);st=' '.join(st.split());k=' '.join(st.split()[:2]);assert pr
  rows.append(dict(id=str(p)+':'+n,path=str(p),sha=sha,line=line,name=n,key=k,statement=st,proof=pr,chunk=m[0].rstrip()))
 assert len(rows)==len(re.findall(r'^ *(?:(?:protected|private) )?(?:theorem|lemma) ',s,re.M)),p
 return rows
if __name__=='__main__':
 A=[v for p in fresh()for v in extract(p)];assert len({a['id']for a in A})==len(A);prev=json.loads((R/'lean.json').read_text());old={x['statement']:x['id']for x in prev};new={}
 for x in A:
  st=x['statement'];f=x['path'];n=x['name']
  if '/lawspec/generated/'in f or 'formal-bulk/'in f:
   ids=[v['id']for v in prev if v['name']==n.split('.')[-1]];assert ids;x['orig']=ids[0];continue
  k=st if not re.fullmatch(r'cell\d+',n) else ': pick [six-field record] [six-field record] = optional year (give the pattern, not any specific year)'
  new.setdefault(k,len(new)+1);x['ref']=new[k]
 print(len(A),len(new),collections.Counter(x['path'].split('/')[1]for x in A));print('bytes',sum(map(len,new)))
 (R/'r37.json').write_text(json.dumps(A,ensure_ascii=False));(R/'r37.txt').write_text(''.join(str(v)+' '+k+'\n' for k,v in new.items()))
