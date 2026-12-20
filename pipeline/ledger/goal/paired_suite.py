from paired import Snapshot,Instruction,Transition,Roster,Scalar,Identity,edits,scalar,UNKNOWN
from dataclasses import replace as R
from collections import Counter
import json,hashlib

# Slot phrases are surface text. Rules, links and class rosters are upstream assertions.
strings={'en':'after before filing days','de':'nach vor Antragstellung Tage','es':'después antes solicitud días','fr':'après avant dépôt jours','it':'dopo prima presentazione giorni','fi':'jälkeen ennen hakemusta päivää','pl':'po przed złożeniem dni','pt':'depois antes apresentação dias'}
C=Counter();L=Counter();N=Counter();d=hashlib.sha256();errors=[]
def test(k,l,i,a,b,w):
 for row,got,expected in [('bad',a,('review',(w,))),('clean',b,('compared',()))]:
  if got!=expected:errors.append((k,i,row,got,expected))
  C[k,row]+=int(got==expected);L[k,l]+=int(row=='bad');d.update(repr((k,l,i,row,got,expected)).encode())
def abstain(k,i,x):
 if x!=UNKNOWN:errors.append(('uncertain',i,k,x))
 N[k]+=int(x==UNKNOWN);d.update(repr((k,i,x)).encode())
for i in range(60):
 l=list(strings)[i%8];aft,bef,obj,unit=strings[l].split();g=str(101+i);w='work/'+g;f='proof/'+g;A='pre/'+g;B='post/'+g;s='src/'+g
 m=1+i%12;z=2025+i//12;start=f'{z}-{m:02}-15';until=f'{z+2}-{m:02}-15';date=f'{z+1}-{m:02}-15'
 u='a'+g;v='a'+str(102+i);k='s'+g;listing='l'+g;x=u+'a';old=(aft,obj,g);new=(bef,obj,g);a=(u,v) if i%2==0 else (v,u)
 def snap(work,e,t,end,*slots):return Snapshot(work,e,l,'scope',t,end,f,tuple(slots))
 p=snap(w,A,start,date,(u,old),(v,new),(listing,a));q=snap(w,B,date,until,(u,new),(v,new),(listing,a))
 ix=Instruction(s,date,w,A,l,'scope',u,'replace',(aft,),(bef,),f)
 ok=Transition(p,q,(ix,),f,f)
 # Decoy: operand at a different key; wrong case, wrong whole token, missing at end.
 bad=(bef,) if i%3==0 else (aft.upper(),) if i%3==1 else (aft[:1],)
 o=R(ix,old=bad,new=(obj,));no=R(ok,instructions=(o,))
 test('operand',l,i,edits(no),edits(ok),('MISSING_OPERAND',A,u,s))
 ix1=R(ix,old=old,new=new);ix2=R(ix1,source=s+'2',key=v,old=new,new=(obj,))
 good=R(ok,instructions=(ix1,ix2),printed=R(q,slots=((u,new),(v,(obj,)),(listing,a))))
 pair=(ix1,R(ix2,key=u,old=old));conf=R(good,instructions=pair[::-1] if i%2 else pair)
 test('writes',l,i,edits(conf),edits(good),('COMPETING_WRITES',A,u,(s,s+'2')))
 # All positive list faults are perfectly printed. The instruction forgot the mandatory class list.
 ins=R(ix,mode='insert',key=x,old=(),new=(aft,));mod=R(ix,source=s+'3',key=listing,old=a,new=(u,x,v))
 rs=Roster(w,A,B,listing,x,(u,x,v),f)
 forget=R(ok,instructions=(ins,),printed=R(q,slots=p.slots+((x,(aft,)),)))
 update=R(ok,instructions=(ins,mod),printed=R(q,slots=p.slots[:2]+((listing,(u,x,v)),(x,(aft,)))))
 test('list',l,i,edits(forget,rs),edits(update,rs),('OMITTED_INSERTION',B,listing,x))
 # Single bad key: missing slot, extra slot, substituted token, retained old edition, change to punctuation.
 change=[q.slots[1:],q.slots+((k,old),),((u,(obj,)),)+q.slots[1:],p.slots,((u,new+('.',)),)+q.slots[1:]][i%5]
 print_error=R(ok,printed=R(q,slots=change))
 test('edition',l,i,edits(print_error),edits(ok),('EDITION_MISMATCH',B,k if i%5==1 else u))
 # Same language; identical legally required integer on same basis, explicit target work, slot and expression.
 def term(work,e,key,n):return Scalar(snap(work,e,date,until,(key,(str(n),unit))),key,'filing',unit,f)
 left=term(w,B,k,i+2);right=term(w+'-2',B+'-2',v,i+3)
 ident=Identity(left,right,date,(w+'-2',B+'-2',v),f)
 test('scalar',l,i,scalar(ident),scalar(R(ident,right=term(w+'-2',B+'-2',v,i+2))),('SCALAR_DISAGREEMENT',B,k,B+'-2',v,i+2,i+3))
 for field,badval in [('binding',''),('area','else'),('base',B),('work',w+'?'),('effective',until),('lang','other'),('key',k)]:
  abstain('instruction_'+field,i,edits(R(no,instructions=(R(o,**{field:badval}),))))
 abstain('multiple',i,edits(R(ok,prior=R(p,slots=((u,old+old),)+p.slots[1:]))))
 abstain('duplicate',i,edits(R(no,prior=R(p,slots=p.slots+(p.slots[0],)))))
 abstain('order?',i,edits(R(conf,independent='')))
 abstain('scope?',i,edits(R(forget,faithful=''),rs))
 abstain('not_covered',i,edits(forget,R(rs,class_keys=a)))
 abstain('exception',i,edits(forget,R(rs,exhaustive='')))
 abstain('interval',i,edits(R(print_error,printed=R(q,start=start))))
 abstain('calendar',i,edits(R(print_error,prior=R(p,start='2023-02-29'))))
 abstain('edition',i,edits(R(print_error,printed=R(q,expression=A))))
 abstain('incomplete',i,edits(R(print_error,prior=R(p,complete=''))))
 abstain('definition',i,scalar(R(ident,binding='')))
 abstain('unit',i,scalar(R(ident,left=R(left,unit='other'))))
 abstain('basis',i,scalar(R(ident,right=R(right,basis='other'))))
 abstain('outside',i,scalar(R(ident,day=until)))
 abstain('target',i,scalar(R(ident,target=(w+'-2',B,k))))
assert len(L)==40
print(json.dumps(dict(scores={k:{t:C[k,t] for t in ('bad','clean')} for k in sorted(set(k for k,t in C))},unknown=N,language_distribution={l:L['list',l] for l in strings},digest=d.hexdigest(),failures=len(errors),examples=errors[:2]),indent=1))
assert not errors
