"""Without file locks: prove alternative claims, run both audit commands, corrupt live transcripts."""
from registry import *
import subprocess,copy

def build(f,text,review=False):
 src=Path(f+'.lean');src.write_text(text)
 p=subprocess.run(['lean','-j1','-DwarningAsError=true']+([] if review else ['-o',f+'.olean'])+[str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=95)
 if not review:need(p.returncode==0,p.stdout)
 else:need(p.returncode==1,p.stdout)
 return p.stdout

def adversaries(rows):
 # Chosen before making any changes: first new pair, (1), (2). Every example must really prove.
 r=rows[233];need(facts(r)==([1,2],False),'control');raw=gen.application(r).replace(v.ID(r),'clean')
 decl,proof=raw.split(' := by\n',1);ty=decl.split(' : ',1)[1];use=cmd(r).replace(v.ID(r),'clean')
 key=r['provision'];first=v.anchors(r)[0];label=r['label'];alt=first.replace(label,'other')
 decls='import BoundTheorems\nset_option maxRecDepth 8192\nset_option maxHeartbeats 3000000\nnamespace Use\n'+raw
 review='import Altered\n'+header()+use
 cases=[];error='not exact closed source result';gate='source or guards not satisfied'
 for tag,repl in [('wrongkey',(key,'different')),('digest',(r['file'],'0'*64)),('caption',(first,alt)),('offset',(first,'2115:2118:90.5:(1)')),
                  ('equivalent',('[1,2]','[1,2+0]'))]:
  decls+=raw.replace(*repl).replace('clean',tag)
  cases.append((tag,use.replace('clean',tag),error))
 for tag,form,end in [('extra','True ∧ ('+ty+')','⟨True.intro, $⟩'),('hidden','True ∧ (False → ('+ty+'))','⟨True.intro,fun _ => $⟩'),
                      ('weaker','('+ty+') ∨ True','Or.inl $'),('duplicate','('+ty+') ∧ True','⟨$, True.intro⟩')]:
  body=proof.replace('exact ⟨','exact '+end.split('$')[0]+'⟨').rstrip()+end.split('$')[1]+'\n'
  decls+=f'theorem {tag} : {form} := by\n'+body
  cases.append((tag,use.replace('clean',tag),error))
 for tag,_,_ in cases:review+=f'#assert_use Use.{tag} via Numbering.sent and Numbering.correct and Held.seq\n'
 decls+=f'theorem wrapper : {ty} := clean\ntheorem condition : False → ({ty}) := fun h => False.elim h\ntheorem arbitrary (n : Nat) : n = n := rfl\nend Use\n'
 for tag in ['wrapper','condition','arbitrary']:cases.append((tag,use.replace('clean',tag),error if tag!='wrapper' else 'missing proof dependency'))
 for tag,fake,reason in [('author',use.replace('CFR-Para','lawspec'),'unregistered issuer'),('operand',use.replace('(1)','(3)'),error),
          ('width',use.replace('2114','2100'),gate),('short',use.replace(v.J(v.anchors(r)),v.J([first])),gate),
          ('reorder',use.replace(v.J(v.anchors(r)),v.J(v.anchors(r)[::-1])),gate),('missing',use.replace('(1)','(x)'),gate),
          ('range',use.split('"seq"')[0]+'"band" "k" "h" ["1:4:r:2-2","6:9:s:3-5"]\n',gate),
          ('day',use.split('"seq"')[0]+'"week" "k" "h" ["1:23:r:Monday 0 February 2014"]\n',gate)]:
  cases.append((tag,fake,reason))
 loc={}
 for name,command,reason in cases:
  loc[review.count('\n')+1]=(name,reason);review+=command
 build('Altered',decls)
 out=build('Examine',review,True);hits=[]
 for line in out.splitlines():
  if 'error' in line or 'warning' in line:
   m=re.fullmatch('Examine[.]lean:(\\d+):\\d+: error: (.*)',line);need(m and int(m[1]) in loc,out)
   name,reason=loc[int(m[1])];need(m[2].startswith(reason),out);hits.append(name);print('Lean refusal',name,reason)
 need(len(set(hits))==len(hits)==len(loc),out);print('proved controls 1 clean, 9 accepted by dependency test; strict refused',len(hits))
def refuse(f,tag,why):
 try:f()
 except ValueError as e:
  need(str(e).startswith(why),'wrong refusal '+str(e));print('transcript refusal',tag,why)
 else:raise ValueError('accepted '+tag)

def corrupt(rows):
 out=v.call('../bound/leaf',v.LEAF,bind(rows,load()));v.checkout(rows,out)
 need(out==Path('results.tsv').read_text(),'receipt')
 for tag,chg in [('origin',{'issuer':'lawspec'}),('claim',{'answer':True}),('fake owner',{'issuer':'proof-audit'}),('copy',{'path':'/tmp/other'})]:
  other=rows[:];other[233]=dict(rows[233],**chg);refuse(lambda:bind(other,rows),tag,'registration mismatch')
 lines=out.splitlines(keepends=True);n=0
 for m in v.MOD:
  idx=next(i for i,r in enumerate(rows) if r['mode']==m);fields=lines[idx].split('\t')
  for k,bad in enumerate(['a','?','1,1,1','01' if fields[3]=='0' else '0',fields[4].replace('printed','other')]):
   part=fields[:];part[k]=bad
   changed=lines[:];changed[idx]='\t'.join(part)
   refuse(lambda:v.checkout(rows,''.join(changed)),f'{m} {k}','row:');n+=1
 for name,changed,why in [('missing',lines[1:],'completeness'),('swap',[lines[1],lines[0]]+lines[2:],'row:'),('repeat',lines[:1]+lines,'completeness'),('trailer',lines[:-1],'completeness')]:
  refuse(lambda:v.checkout(rows,''.join(changed)),name,why)
 print('registration changes refused 4; output refused',n+4)

if __name__=='__main__':
 files=list(map(Path,['Altered.lean','Altered.olean','Examine.lean']));need(not any(p.exists() or p.is_symlink() for p in files),'scratch')
 try:
  rows=load();adversaries(rows);corrupt(rows)
 finally:
  for p in files:p.unlink(missing_ok=True)
