'''Reconstruct exact stripped declarations and attack left-hand executable directly in isolation. Preserve dependency imports; bind a fresh name over only this executable, alpha-rename this theorem alone, otherwise identical proof text.'''
from t8 import *
labels=[6,3,8,4,5,7,1,2];defs='absent omitted listsDiffer dropOne dupTest doubled jumps adj'.split()
def module(k):return 'Finite'if keys.index(k)<3 else 'Literal'
def make():
 packet=(r/'reader8.txt').read_text();o='import Queue\nopen Juris\nvariable {A : Type} [DecidableEq A]\n';spans={};tw={};details={}
 for k,d,j in zip(keys,defs,labels):
  raw=(root/f'formal/Juris/{module(k)}.lean').read_text();x='def '+raw.split('\ndef '+d,1)[1];x='def '+d+x[4:];x=x.split('\n\n')[0].split('\ndef ')[0];assert x in packet,(x,d)
  y=raw.split('theorem '+k+'_spec ',1)[1].split('\n\n')[0];sig=y.split(' := by')[0];assert f'T{j} '+' '.join(sig.split()) in packet,(k,y)
  # Same type but replace local function with constantly-false or opaque version.
  header,_,body=x.partition(':=');c=header.split('\n')[0].rstrip();extra=' : Bool' if ': List A →'not in c else '';assert body or '→'in c
  wrong='fun _ _ => false'if d=='dropOne'else 'fun _ => false'if '→' in c and d!='adj'else 'fun _ => false'if d=='adj'else 'false'
  details[k]=(d,j,sig)
  for mode in ('Opaque','Wrong'):
   n=mode+k.title();h=c.replace('def '+d,'def '+d+(' [DecidableEq A]'if keys.index(k)<6 else ''))+extra+' := '+wrong;h=h.replace('def ','opaque ')if mode=='Opaque'else h
   o+=f'\nnamespace {n}\n{h}\n';o+=('omit [DecidableEq A] in\n'if d=='adj'else '');lo=o.count('\n')+1
   o+='theorem attempt '+y+'\n';spans[n]=[lo,o.count('\n')];o+=f'end {n}\n'
 return o,spans,details
if __name__=='__main__':
 o,spans,details=make();(g/'Bad.lean').write_text(o);print(spans)
